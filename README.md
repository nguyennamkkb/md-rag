# MCP-Markdown-RAG

> Professional RAG system for Markdown documents, integrated via MCP (Model Context Protocol) for AI agents.

[![PyPI version](https://img.shields.io/pypi/v/mcp-markdown-rag)](https://pypi.org/project/mcp-markdown-rag/)
[![Python 3.10+](https://img.shields.io/pypi/pyversions/mcp-markdown-rag)](https://pypi.org/project/mcp-markdown-rag/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Features

- **Hybrid Search** — Vector (semantic) + BM25 (keyword) with RRF fusion
- **Multi-Workspace** — Each project is an isolated workspace with its own index
- **Knowledge Graph** — Follow markdown links for context expansion
- **Auto-Indexing** — Watch directory for file changes, auto-reindex
- **Cross-Encoder Reranking** — Improves top result accuracy by 15-20%
- **No-AI Mode** — Lightweight full-text search without ML models
- **Vietnamese Support** — Tokenizer handles diacritics, E5 multilingual model
- **MCP Server** — Connect from Claude Desktop / Cursor / VS Code

## Quick Start

```bash
# Install
pip install mcp-markdown-rag

# Create a workspace from your markdown files
mcp-markdown-rag workspace add my-docs ./path/to/docs

# Index all files
mcp-markdown-rag index all

# Search
mcp-markdown-rag search "your query"

# Start MCP server (for AI agents)
mcp-markdown-rag serve --workspace my-docs
```

## CLI Usage

### Workspace Management

```bash
# Create workspace
mcp-markdown-rag workspace add project-name ./docs

# List workspaces
mcp-markdown-rag workspace list

# Switch active workspace
mcp-markdown-rag workspace use project-name

# Show workspace info
mcp-markdown-rag workspace info

# Remove workspace (keeps source files)
mcp-markdown-rag workspace remove project-name
```

### Indexing

```bash
# Index all files in active workspace
mcp-markdown-rag index all

# Index specific workspace
mcp-markdown-rag index all project-name

# Index specific file
mcp-markdown-rag index file ./docs/PRD.md

# Force re-index (clear and rebuild)
mcp-markdown-rag index reindex

# Show index statistics
mcp-markdown-rag index stats

# Watch directory for auto-indexing
mcp-markdown-rag index watch
```

### Search

```bash
# Basic search in active workspace
mcp-markdown-rag search "your query"

# Search in specific workspace
mcp-markdown-rag search "query" project-name

# Adjust result count
mcp-markdown-rag search "query" --top-k 10

# Filter by tags or file pattern
mcp-markdown-rag search "query" --tags security
mcp-markdown-rag search "query" --file-pattern "**/ADR/*.md"
```

## Integration

### Claude Desktop

```json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "my-docs"]
    }
  }
}
```

### Cursor / VS Code

```json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "my-docs"]
    }
  }
}
```

## Architecture

```
Markdown Files → Parser → Chunker → Embedder → Vector Store (ChromaDB)
                                      → Keyword Store (SQLite FTS5)
                                      → Graph Store (SQLite)
                                              ↓
User Query → Query Expander → Hybrid Search → Graph Expand → Reranker → Results
                                              ↓
                                        MCP Server (FastMCP)
                                              ↓
                                    Claude Desktop / Cursor / VS Code
```

## Configuration

Create `~/.mcp-markdown-rag/config.yaml`:

```yaml
mode: hybrid  # hybrid | bm25_only | vector_only
chunking:
  max_tokens: 800
  min_tokens: 50
  overlap_tokens: 80
embedding:
  model: intfloat/multilingual-e5-small
  device: auto  # auto | cpu | mps | cuda
```

See [docs/CONFIGURATION.md](docs/CONFIGURATION.md) for full reference.

## Performance

| Operation | 7 files (36K words) | 100 files (est.) |
|-----------|---------------------|-------------------|
| Index | ~10s | ~2min |
| Search (p50) | <100ms | <200ms |
| Search (p95) | <500ms | <1s |

## License

MIT
