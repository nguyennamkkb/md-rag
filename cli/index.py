import signal
import time
from pathlib import Path
from typing import Optional

import click
from rich.console import Console
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn
from rich.table import Table

from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.ingest.indexer import Indexer
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.watch.watcher import MarkdownWatcher
from mcp_markdown_rag.workspace.manager import WorkspaceManager

console = Console()
manager = WorkspaceManager()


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
    )


@click.group(name="index", invoke_without_command=True)
@click.pass_context
def index_group(ctx):
    """Index markdown files in a workspace."""
    if ctx.invoked_subcommand is None:
        ctx.invoke(index_all)


@index_group.command(name="all")
@click.argument("workspace", required=False)
def index_all(workspace: Optional[str] = None):
    """Index all markdown files in WORKSPACE (or active workspace)."""
    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        return

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        transient=False,
    ) as progress:
        task = progress.add_task(f"Indexing [cyan]{ws}[/]...", total=None)

        start = time.time()
        indexer = _build_indexer(ws)

        statuses, total_added, total_removed = indexer.index_all()
        elapsed = time.time() - start

        progress.update(task, completed=True)

    errors = [s for s in statuses if not s.success]
    console.print(f"\n[bold green]✓[/] Indexed [bold]{ws}[/]")
    console.print(f"   Files: {len(statuses)}")
    console.print(f"   Chunks added: {total_added}")
    console.print(f"   Chunks removed: {total_removed}")
    console.print(f"   Time: {elapsed:.2f}s")

    if errors:
        console.print(f"\n[bold red]Errors:[/] {len(errors)}")
        for e in errors[:5]:
            console.print(f"   [red]✗[/] {e.file}: {e.error}")


@index_group.command(name="file")
@click.argument("path")
@click.argument("workspace", required=False)
def index_file_cmd(path: str, workspace: Optional[str] = None):
    """Index a specific markdown FILE in WORKSPACE."""
    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        return

    file_path = Path(path)
    if not file_path.exists():
        console.print(f"[bold red]✗[/] File not found: {path}")
        return

    start = time.time()
    indexer = _build_indexer(ws)
    status = indexer.index_file(file_path)
    elapsed = time.time() - start

    if status.success:
        console.print(f"[bold green]✓[/] Indexed [bold]{file_path.name}[/]")
        console.print(f"   Chunks added: {status.chunks_added}")
        console.print(f"   Time: {elapsed:.3f}s")
    else:
        console.print(f"[bold red]✗[/] Failed: {status.error}")


@index_group.command(name="reindex")
@click.argument("workspace", required=False)
def reindex_cmd(workspace: Optional[str] = None):
    """Clear and re-index all files in WORKSPACE."""
    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        return

    click.confirm(f"Re-index will clear all data for '{ws}'. Continue?", abort=True)

    start = time.time()
    indexer = _build_indexer(ws)
    statuses, total_added, total_removed = indexer.reindex()
    elapsed = time.time() - start

    console.print(f"[bold green]✓[/] Re-indexed [bold]{ws}[/]")
    console.print(f"   Files: {len(statuses)}")
    console.print(f"   Chunks: {total_added}")
    console.print(f"   Time: {elapsed:.2f}s")


@index_group.command(name="stats")
@click.argument("workspace", required=False)
def stats_cmd(workspace: Optional[str] = None):
    """Show indexing statistics for WORKSPACE."""
    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        return

    indexer = _build_indexer(ws)

    table = Table(title=f"Index Stats: [bold]{ws}[/]", box=None)
    table.add_column("Store", style="cyan")
    table.add_column("Count", style="white", justify="right")

    table.add_row("Vector Store (ChromaDB)", str(indexer.vector_store.count()))
    table.add_row("Keyword Store (FTS5)", str(indexer.fts_store.count()))
    table.add_row("Link Graph", str(indexer.graph_store.count()))

    console.print(table)


@index_group.command(name="watch")
@click.argument("workspace", required=False)
def watch_cmd(workspace: Optional[str] = None):
    """Watch workspace for file changes and auto-index."""
    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        return

    ws_info = manager.info(ws)
    watch_dir = Path(ws_info.path)
    indexer = _build_indexer(ws)

    console.print(f"[bold green]Watching[/] [bold]{watch_dir}[/] for changes...")
    console.print("[dim]Press Ctrl+C to stop[/]")

    watcher = MarkdownWatcher(watch_dir, indexer)
    watcher.start()

    def handle_signal(sig, frame):
        console.print("\n[yellow]Stopping watcher...[/]")
        watcher.stop()
        console.print("[green]Done[/]")

    signal.signal(signal.SIGINT, handle_signal)
    signal.signal(signal.SIGTERM, handle_signal)

    try:
        while watcher.is_running:
            time.sleep(0.5)
    except KeyboardInterrupt:
        watcher.stop()
