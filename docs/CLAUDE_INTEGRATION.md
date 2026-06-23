# Claude Desktop Integration

## Setup

1. **Install the package:**

```bash
pip install mcp-markdown-rag
# or
uvx mcp-markdown-rag
```

2. **Create a workspace:**

```bash
mcp-markdown-rag workspace add my-project ./docs
mcp-markdown-rag index all
```

3. **Configure Claude Desktop:**

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": [
        "mcp-markdown-rag",
        "serve",
        "--workspace", "my-project"
      ]
    }
  }
}
```

4. **Restart Claude Desktop.**

## Usage

Once connected, Claude can answer questions about your documentation:

```
User: "What are the MVP features in my project?"
Claude: [uses search_markdown tool to find relevant docs]
```

### Available Tools

| Tool | Description |
|------|-------------|
| `search_markdown` | Hybrid search across indexed docs |
| `get_markdown_file` | Get full file content |
| `get_markdown_section` | Get a specific section by heading |
| `list_markdown_files` | List all indexed files |
| `get_project_summary` | Auto-generated project overview |
| `reindex` | Force re-index specific file or all |
| `workspace_list` | List all workspaces |
| `workspace_use` | Switch active workspace |
| `workspace_info` | Show workspace details |

## Multi-Project Setup

For multiple projects, add multiple server entries:

```json
{
  "mcpServers": {
    "markdown-rag-project-a": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "project-a"]
    },
    "markdown-rag-project-b": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "project-b"]
    }
  }
}
```

## Troubleshooting

**"Workspace not found"**: Create a workspace first with `mcp-markdown-rag workspace add`.

**"No index found"**: Run `mcp-markdown-rag index all` before connecting.

**Connection refused**: Ensure the server is running (`mcp-markdown-rag serve`) before starting Claude Desktop.
