"""CLI command to start the MCP server."""

from typing import Optional

import click
from rich.console import Console
from rich.panel import Panel

from mcp_markdown_rag.workspace.manager import WorkspaceManager

console = Console()
manager = WorkspaceManager()


@click.group(name="serve", invoke_without_command=True)
@click.option("--workspace", "-w", default=None, help="Workspace name to serve")
@click.option("--transport", "-t", type=click.Choice(["stdio", "sse"]), default="stdio", help="MCP transport")
@click.option("--port", "-p", default=None, type=int, help="Port for SSE transport")
@click.pass_context
def serve_group(ctx, workspace, transport, port):
    """Start the MCP server for AI agent integration."""
    if ctx.invoked_subcommand is not None:
        return

    ws = workspace or manager.get_active()
    if not ws:
        console.print("[bold red]✗[/] No workspace specified and no active workspace")
        console.print("  Create one with: [bold]mcp-markdown-rag workspace add <name> <path>[/]")
        return

    try:
        info = manager.info(ws)
        console.print(
            Panel(
                f"[bold]Workspace:[/] {info.name}\n"
                f"[bold]Path:[/] {info.path}\n"
                f"[bold]Transport:[/] {transport}\n"
                f"[bold]Port:[/] {port or 'N/A (stdio)'}\n",
                title="MCP Server",
                border_style="green",
            )
        )
        console.print(f"[dim]Starting MCP server for workspace '{ws}'...[/]")
        console.print("[dim]Connect via Claude Desktop / Cursor / VS Code[/]")
        console.print()

        _run_server(ws, transport, port)
    except ValueError as e:
        console.print(f"[bold red]✗[/] {e}")
    except ImportError as e:
        console.print(f"[bold red]✗[/] Missing dependency: {e}")
        console.print("  Install with: [bold]pip install mcp[/]")


def _run_server(workspace: str, transport: str, port: Optional[int]):
    """Run the MCP server."""
    import asyncio

    from mcp_markdown_rag.server import mcp

    manager.use(workspace)

    if transport == "sse" and port:
        asyncio.run(mcp.run_sse(host="localhost", port=port))
    else:
        mcp.run(transport="stdio")
