# Configuration Reference

## File Locations

Config is loaded in order (later overrides earlier):

1. Built-in defaults
2. `~/.mcp-markdown-rag/config.yaml` (global)
3. Workspace `config.yaml` (per-project)
4. CLI flags
5. Environment variables (`MCP_MD_RAG_*`)

## Global Config

```yaml
# ~/.mcp-markdown-rag/config.yaml
mode: hybrid                 # hybrid | bm25_only | vector_only

chunking:
  max_tokens: 800            # Max tokens per chunk
  min_tokens: 10             # Min tokens to keep a chunk
  overlap_tokens: 80         # Token overlap between adjacent chunks
  split_on:
    - "##"                   # Primary split level (H2)
    - "###"                  # Secondary split level (H3)
  preserve:
    code_blocks: true        # Don't split inside code fences
    tables: true             # Don't split inside tables
    callouts: true           # Keep callouts with parent section

embedding:
  model: intfloat/multilingual-e5-small  # or all-MiniLM-L6-v2
  device: auto               # auto | cpu | mps | cuda
  batch_size: 32

retrieval:
  hybrid:
    vector_weight: 0.6       # Weight for vector scores in RRF
    bm25_weight: 0.4         # Weight for BM25 scores in RRF
    rrf_k: 60                # RRF constant
    vector_top_k: 20         # Candidates from vector search
    bm25_top_k: 20           # Candidates from BM25 search
  reranker:
    enabled: true
    model: cross-encoder/ms-marco-MiniLM-L-6-v2
    top_n: 5
  graph:
    enabled: true
    max_hops: 1              # Link graph traversal depth
    decay: 0.5               # Score decay per hop

glossary:
  FR: Functional Requirement
  UC: Use Case
  WF: Wireframe
  ADR: Architecture Decision Record

synonyms:
  mood: [emotion, feeling, cảm xúc]
  check-in: [mood entry, log]
```

## Workspace Config

```yaml
# ~/.mcp-markdown-rag/workspaces/<name>/config.yaml
workspace:
  name: my-project
  display_name: My Project Docs

watch:
  paths:
    - ~/projects/my-project/docs
  patterns:
    - "*.md"
  ignore:
    - node_modules
    - .git

mode: hybrid
```

## Environment Variables

| Variable | Overrides |
|----------|-----------|
| `MCP_MD_RAG_CONFIG` | Path to config file |
| `MCP_MD_RAG_MODE` | Search mode (hybrid/bm25_only/vector_only) |
| `MCP_MD_RAG_EMBEDDING_MODEL` | Embedding model name |
| `MCP_MD_RAG_EMBEDDING_DEVICE` | Device for embedding |
