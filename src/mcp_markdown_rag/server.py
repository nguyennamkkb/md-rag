"""FastMCP server exposing markdown RAG tools, resources, and prompts."""

from contextlib import asynccontextmanager
from pathlib import Path
from typing import Optional

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.utilities.logging import get_logger

from mcp_markdown_rag.ingest.chunker import MarkdownChunker
from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.ingest.indexer import Indexer
from mcp_markdown_rag.retrieve.retriever import Retriever
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.workspace.manager import WorkspaceManager

logger = get_logger(__name__)

manager = WorkspaceManager()


def _build_retriever(ws_name: str) -> Retriever:
    index_dir = manager.registry.get_index_dir(ws_name)

    vector_store = ChromaVectorStore(index_dir / "chroma")
    fts_store = SQLiteFTSStore(index_dir / "fts5.db")
    graph_store = GraphStore(index_dir / "graph.db")
    embedder = Embedder()

    return Retriever(
        workspace=ws_name,
        vector_store=vector_store,
        fts_store=fts_store,
        graph_store=graph_store,
        embedder=embedder,
    )


def _build_indexer(ws_name: str) -> Indexer:
    ws_info = manager.info(ws_name)
    ws_path = Path(ws_info.path)
    index_dir = manager.registry.get_index_dir(ws_name)

    vector_store = ChromaVectorStore(index_dir / "chroma")
    fts_store = SQLiteFTSStore(index_dir / "fts5.db")
    graph_store = GraphStore(index_dir / "graph.db")
    embedder = Embedder()

    return Indexer(
        workspace_name=ws_name,
        workspace_path=ws_path,
        vector_store=vector_store,
        fts_store=fts_store,
        graph_store=graph_store,
        embedder=embedder,
        index_dir=index_dir,
    )


@asynccontextmanager
async def lifespan(server: FastMCP):
    logger.info("MCP-Markdown-RAG server starting...")
    manager = WorkspaceManager()
    active = manager.get_active()
    if active:
        logger.info(f"Active workspace: {active}")
    yield
    logger.info("MCP-Markdown-RAG server stopped")


mcp = FastMCP("markdown-rag", lifespan=lifespan)


# ==================== Workspace Tools ====================


@mcp.tool(
    name="workspace_list",
    description="List all available markdown workspaces with their paths and stats.",
)
async def workspace_list() -> list[dict]:
    workspaces = manager.list()
    return [
        {
            "name": ws.name,
            "display_name": ws.display_name,
            "path": ws.path,
            "file_count": ws.file_count,
            "chunk_count": ws.chunk_count,
        }
        for ws in workspaces
    ]


@mcp.tool(
    name="workspace_use",
    description="Switch the active workspace for subsequent operations.",
)
async def workspace_use(name: str) -> str:
    manager.use(name)
    return f"Switched to workspace '{name}'"


@mcp.tool(
    name="workspace_info",
    description="Show details for a workspace (or active workspace if not specified).",
)
async def workspace_info(name: Optional[str] = None) -> dict:
    info = manager.info(name) if name else manager.info()
    return {
        "name": info.name,
        "display_name": info.display_name,
        "path": info.path,
        "file_count": info.file_count,
        "chunk_count": info.chunk_count,
        "mode": info.mode,
    }


# ==================== Search Tools ====================


@mcp.tool(
    name="search_markdown",
    description="Hybrid search across indexed markdown files. Returns relevant chunks with scores.",
    annotations={"readOnlyHint": True, "idempotentHint": True},
)
async def search_markdown(
    query: str,
    top_k: int = 5,
    tags: Optional[list[str]] = None,
    file_pattern: Optional[str] = None,
    expand_graph: bool = True,
    expand_hops: int = 1,
    workspace: Optional[str] = None,
) -> list[dict]:
    ws = workspace or manager.get_active()
    if not ws:
        raise ValueError("No workspace specified and no active workspace")

    retriever = _build_retriever(ws)
    results = retriever.search(
        query=query,
        top_k=top_k,
        tags=tags,
        file_pattern=file_pattern,
        expand_graph=expand_graph,
        expand_hops=expand_hops,
    )

    return [
        {
            "chunk_id": r.chunk_id,
            "score": round(r.score, 4),
            "file_path": r.file_path,
            "file_name": r.file_path.split("/")[-1],
            "heading": " > ".join(r.heading_chain) if r.heading_chain else "",
            "content": r.content,
            "content_preview": r.content[:300] if r.content else "",
        }
        for r in results
    ]


@mcp.tool(
    name="get_markdown_file",
    description="Get the full content of a markdown file from the workspace.",
    annotations={"readOnlyHint": True, "idempotentHint": True},
)
async def get_markdown_file(path: str, workspace: Optional[str] = None) -> str:
    ws = workspace or manager.get_active()
    if not ws:
        raise ValueError("No workspace specified")
    ws_info = manager.info(ws)
    full_path = Path(ws_info.path) / path
    if not full_path.exists():
        raise FileNotFoundError(f"File not found: {full_path}")
    return full_path.read_text(encoding="utf-8")


@mcp.tool(
    name="get_markdown_section",
    description="Get a specific section from a markdown file by heading text.",
    annotations={"readOnlyHint": True, "idempotentHint": True},
)
async def get_markdown_section(path: str, heading: str, workspace: Optional[str] = None) -> str:
    ws = workspace or manager.get_active()
    if not ws:
        raise ValueError("No workspace specified")

    from mcp_markdown_rag.ingest.parser import MarkdownParser

    ws_info = manager.info(ws)
    full_path = Path(ws_info.path) / path
    if not full_path.exists():
        raise FileNotFoundError(f"File not found: {full_path}")

    content = full_path.read_text(encoding="utf-8")
    doc = MarkdownParser().parse(content, str(full_path))
    chunker = MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)
    chunks = chunker.chunk(doc)

    h_lower = heading.lower()
    for c in chunks:
        chain_lower = " > ".join(c.heading_chain).lower()
        if h_lower in chain_lower:
            return c.content

    raise ValueError(f"Heading '{heading}' not found in {path}")


@mcp.tool(
    name="list_markdown_files",
    description="List all indexed markdown files in a workspace.",
    annotations={"readOnlyHint": True, "idempotentHint": True},
)
async def list_markdown_files(workspace: Optional[str] = None) -> list[str]:
    ws = workspace or manager.get_active()
    if not ws:
        raise ValueError("No workspace specified")
    ws_info = manager.info(ws)
    ws_path = Path(ws_info.path)
    return sorted(str(p.relative_to(ws_path)) for p in ws_path.rglob("*.md"))


@mcp.tool(
    name="get_project_summary",
    description="Generate a summary of the project from indexed markdown files.",
    annotations={"readOnlyHint": True, "idempotentHint": True},
)
async def get_project_summary(workspace: Optional[str] = None) -> str:
    ws = workspace or manager.get_active()
    if not ws:
        raise ValueError("No workspace specified")

    ws_info = manager.info(ws)
    ws_path = Path(ws_info.path)
    md_files = list(ws_path.rglob("*.md"))

    lines = [
        f"# Project: {ws}",
        "",
        f"- Documentation path: {ws_path}",
        f"- Markdown files: {len(md_files)}",
        "",
        "## Files",
    ]
    for f in sorted(md_files):
        rel = f.relative_to(ws_path)
        size = len(f.read_text(encoding="utf-8").split("\n"))
        lines.append(f"- {rel} ({size} lines)")

    return "\n".join(lines)


@mcp.tool(
    name="reindex",
    description="Re-index all markdown files or a specific file in the workspace.",
)
async def reindex(workspace: Optional[str] = None, path: Optional[str] = None) -> str:
    ws = workspace or manager.get_active()
    if not ws:
        raise ValueError("No workspace specified")

    indexer = _build_indexer(ws)

    if path:
        ws_info = manager.info(ws)
        full_path = Path(ws_info.path) / path
        if not full_path.exists():
            raise FileNotFoundError(f"File not found: {full_path}")
        status = indexer.index_file(full_path)
        return f"Re-indexed {path}: {status.chunks_added} chunks added, {status.chunks_removed} removed"
    else:
        statuses, added, removed = indexer.reindex()
        return f"Re-indexed all files: {added} chunks, {removed} removed, {len(statuses)} files"


# ==================== Resources ====================


@mcp.resource("markdown://{workspace}/{path}")
async def markdown_file(workspace: str, path: str) -> str:
    ws_info = manager.info(workspace)
    full_path = Path(ws_info.path) / path
    if not full_path.exists():
        raise FileNotFoundError(f"File not found: {full_path}")
    return full_path.read_text(encoding="utf-8")


@mcp.resource("markdown-index://{workspace}/summary")
async def markdown_index_summary(workspace: str) -> str:
    retriever = _build_retriever(workspace)
    v_count = retriever.vector_store.count()
    f_count = retriever.fts_store.count()
    g_count = retriever.graph_store.count()

    return (
        f"Workspace: {workspace}\n"
        f"Vector store: {v_count} chunks\n"
        f"Keyword store: {f_count} chunks\n"
        f"Graph store: {g_count} links\n"
    )


# ==================== Prompts ====================


@mcp.prompt()
async def project_context(workspace: Optional[str] = None) -> str:
    ws = workspace or manager.get_active()
    if not ws:
        return "No workspace configured."

    summary = await get_project_summary(ws)
    return (
        f"You have access to markdown documentation for project '{ws}'. "
        f"Use the search_markdown tool to find relevant information before answering questions.\n\n"
        f"{summary}"
    )
