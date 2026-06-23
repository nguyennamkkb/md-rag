# Cursor / VS Code Integration

## Cursor Setup

1. **Install the package:**

```bash
pip install mcp-markdown-rag
```

2. **Create a workspace and index:**

```bash
mcp-markdown-rag workspace add my-project ./docs
mcp-markdown-rag index all
```

3. **Configure Cursor:**

Create `.cursor/mcp.json` in your project root:

```json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "my-project"]
    }
  }
}
```

## VS Code (Cline / Continue)

Create `.vscode/mcp.json`:

```json
{
  "servers": {
    "markdown-rag": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "my-project"]
    }
  }
}
```

## Usage Examples

### In Cursor Chat

```
@markdown-rag search_markdown "architecture decisions"
@markdown-rag get_markdown_file "docs/ADR-001.md"
```

### In VS Code with Cline

Ask questions like:

- "What does the PRD say about target users?"
- "Find all FR requirements related to authentication"
- "Show me the wireframe for the check-in screen"
- "What are the key architectural decisions?"
