"""CLI command for standalone search."""

from typing import Optional

import click
from rich.console import Console
from rich.table import Table

from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.retrieve.retriever import Retriever
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.workspace.manager import WorkspaceManager

console = Console()
manager = WorkspaceManager()


@click.command(name="search")
@click.argument("query")
@click.argument("workspace", required=False)
@click.option("--top-k", default=5, help="Number of results")
@click.option("--tags", multiple=True, help="Filter by tags")
@click.option("--file-pattern", help="Filter by file pattern")
def search_cmd(
    query: str, workspace: Optional[str] = None, top_k: int = 5, tags: tuple = (), file_pattern: Optional[str] = None
):
    """Search markdown documents."""
    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        return

    try:
        index_dir = manager.registry.get_index_dir(ws)

        vector_store = ChromaVectorStore(index_dir / "chroma")
        fts_store = SQLiteFTSStore(index_dir / "fts5.db")
        graph_store = GraphStore(index_dir / "graph.db")
        embedder = Embedder()

        retriever = Retriever(
            workspace=ws,
            vector_store=vector_store,
            fts_store=fts_store,
            graph_store=graph_store,
            embedder=embedder,
        )

        results = retriever.search(
            query=query,
            top_k=top_k,
            tags=list(tags) if tags else None,
            file_pattern=file_pattern,
        )

        if not results:
            console.print("[yellow]No results found[/]")
            return

        table = Table(title=f"Search Results: [bold]{query}[/]", box=None)
        table.add_column("Score", style="cyan", justify="right")
        table.add_column("File", style="white")
        table.add_column("Section", style="dim")
        table.add_column("Preview", style="green")

        for r in results:
            heading = " > ".join(r.heading_chain) if r.heading_chain else ""
            preview = r.content[:100].replace("\n", " ").strip()
            table.add_row(
                f"{r.score:.3f}",
                r.file_path.split("/")[-1],
                heading[-50:] if heading else "",
                preview,
            )

        console.print(table)

    except ValueError as e:
        console.print(f"[bold red]✗[/] {e}")
