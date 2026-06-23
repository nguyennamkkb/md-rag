import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from mcp_markdown_rag.workspace.manager import WorkspaceManager

console = Console()
manager = WorkspaceManager()


@click.group(name="workspace")
def workspace_group():
    """Manage markdown workspaces."""
    pass


@workspace_group.command(name="add")
@click.argument("name")
@click.argument("path")
@click.option("--config", "-c", "config_path", help="Path to config file")
def workspace_add(name: str, path: str, config_path: str):
    """Add a new workspace with NAME watching PATH."""
    try:
        info = manager.add(name, path, config_path)
        console.print(f"[bold green]✓[/] Workspace [bold]'{name}'[/] created")
        console.print(f"   Path: {info.path}")
        console.print(f"   Created: {info.created_at}")
        manager.use(name)
        console.print(f"   Switched to workspace [bold]'{name}'[/] (active)")
    except Exception as e:
        console.print(f"[bold red]✗[/] Failed to create workspace: {e}")


@workspace_group.command(name="list")
def workspace_list():
    """List all workspaces."""
    workspaces = manager.list()
    if not workspaces:
        console.print("[yellow]No workspaces found. Create one with:[/]")
        console.print("  [bold]mcp-markdown-rag workspace add <name> <path>[/]")
        return

    active = manager.get_active()

    table = Table(title="Workspaces", box=None)
    table.add_column("Name", style="cyan")
    table.add_column("Display Name", style="white")
    table.add_column("Path", style="dim")
    table.add_column("Status", style="green", justify="center")

    for ws in workspaces:
        status = Text("ACTIVE", style="bold green") if ws.name == active else Text("")
        table.add_row(ws.name, ws.display_name, ws.path, status)

    console.print(table)


@workspace_group.command(name="use")
@click.argument("name")
def workspace_use(name: str):
    """Switch active workspace to NAME."""
    try:
        manager.use(name)
        info = manager.info(name)
        console.print(f"[bold green]✓[/] Switched to workspace [bold]'{name}'[/]")
        console.print(f"   Path: {info.path}")
    except ValueError as e:
        console.print(f"[bold red]✗[/] {e}")
    except Exception as e:
        console.print(f"[bold red]✗[/] Unexpected error: {e}")


@workspace_group.command(name="info")
@click.argument("name", required=False)
def workspace_info(name: str):
    """Show workspace details. NAME defaults to active workspace."""
    try:
        info = manager.info(name) if name else manager.info()
        panel = Panel(
            f"[bold]Name:[/] {info.name}\n"
            f"[bold]Display:[/] {info.display_name}\n"
            f"[bold]Path:[/] {info.path}\n"
            f"[bold]Mode:[/] {info.mode}\n"
            f"[bold]Created:[/] {info.created_at}",
            title="Workspace Info",
            border_style="cyan",
        )
        console.print(panel)
        active = manager.get_active()
        if info.name == active:
            console.print("[bold green]→ Active workspace[/]")
    except ValueError as e:
        console.print(f"[bold red]✗[/] {e}")
    except Exception as e:
        console.print(f"[bold red]✗[/] Unexpected error: {e}")


@workspace_group.command(name="remove")
@click.argument("name")
def workspace_remove(name: str):
    """Remove workspace NAME (keeps source files)."""
    try:
        click.confirm(f"Are you sure you want to remove workspace '{name}'?", abort=True)
        if manager.remove(name):
            console.print(f"[bold green]✓[/] Workspace [bold]'{name}'[/] removed")
        else:
            console.print(f"[yellow]Workspace '{name}' not found[/]")
    except click.Abort:
        console.print("[yellow]Cancelled[/]")
    except Exception as e:
        console.print(f"[bold red]✗[/] Failed to remove workspace: {e}")
