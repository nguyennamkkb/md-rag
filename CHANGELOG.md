# Changelog

## v0.1.0 (2026-06-23)

Initial release.

### Features

- **Markdown Pipeline**: Parse, chunk, extract frontmatter and links from `.md` files
- **Hybrid Search**: Vector semantic search (ChromaDB) + BM25 keyword search (SQLite FTS5) with RRF fusion
- **Knowledge Graph**: Follow markdown links and wikilinks, graph-aware context expansion
- **Multi-Workspace**: Isolated indices per project, switchable via MCP tools
- **Auto-Indexing**: File watcher with debounce for automatic re-indexing on changes
- **Cross-Encoder Reranker**: Improves top-5 accuracy by 15-20%
- **Query Expansion**: Glossary acronym expansion and synonym mapping
- **MCP Server**: FastMCP with 8 tools, 2 resources, 1 prompt
- **No-AI Mode**: Lightweight SQLite FTS5-only mode without ML dependencies
- **Vietnamese Support**: `unicode61 remove_diacritics` tokenizer, E5 multilingual embedding
- **Content-Addressable Hashing**: Skip unchanged chunks during incremental indexing

### CLI Commands

- `workspace add/list/use/info/remove`
- `index all/file/reindex/stats/watch`
- `serve` (MCP server with stdio/SSE transport)
- `search` (standalone search)
