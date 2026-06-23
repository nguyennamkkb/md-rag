import click
from rich.console import Console

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="mcp-markdown-rag")
def cli():
    """MCP-Markdown-RAG: Professional RAG for Markdown docs via MCP."""
    pass


def register_commands():
    from cli.index import index_group
    from cli.search import search_cmd
    from cli.serve import serve_group
    from cli.workspace import workspace_group

    cli.add_command(workspace_group)
    cli.add_command(index_group)
    cli.add_command(serve_group)
    cli.add_command(search_cmd)


register_commands()


def main():
    cli()


if __name__ == "__main__":
    main()
