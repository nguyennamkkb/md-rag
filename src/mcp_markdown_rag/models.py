from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ContentType(str, Enum):
    PROSE = "prose"
    CODE = "code"
    TABLE = "table"
    CALLOUT = "callout"
    MIXED = "mixed"
    LIST = "list"


class LinkType(str, Enum):
    RELATIVE = "relative"
    ABSOLUTE = "absolute"
    WIKILINK = "wikilink"
    EXTERNAL = "external"
    UNRESOLVED = "unresolved"


class Frontmatter(BaseModel):
    title: Optional[str] = None
    tags: list[str] = Field(default_factory=list)
    date: Optional[str] = None
    extra: dict = Field(default_factory=dict)


class ExtractedLink(BaseModel):
    source_file: str
    source_chunk_id: Optional[str] = None
    target_file: str
    target_chunk_id: Optional[str] = None
    link_type: LinkType
    anchor: Optional[str] = None
    display_text: str = ""
    context: str = ""


class Chunk(BaseModel):
    id: str
    workspace: str = ""
    file_path: str
    file_name: str
    heading_chain: list[str] = Field(default_factory=list)
    heading_level: int = 0
    content: str = ""
    content_preview: str = ""
    content_hash: str = ""
    frontmatter: Frontmatter = Field(default_factory=Frontmatter)
    content_type: ContentType = ContentType.PROSE
    code_languages: list[str] = Field(default_factory=list)
    char_count: int = 0
    token_count: int = 0
    chunk_index: int = 0
    total_chunks: int = 0
    links: list[ExtractedLink] = Field(default_factory=list)
    linked_files: list[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class Document(BaseModel):
    file_path: str
    file_name: str
    frontmatter: Frontmatter = Field(default_factory=Frontmatter)
    content: str = ""
    raw_markdown: str = ""
    sections: list = Field(default_factory=list)
    chunks: list[Chunk] = Field(default_factory=list)
    links: list[ExtractedLink] = Field(default_factory=list)
    last_modified: datetime = Field(default_factory=datetime.now)


class WorkspaceInfo(BaseModel):
    name: str
    display_name: str
    path: str
    file_count: int = 0
    chunk_count: int = 0
    last_indexed: Optional[datetime] = None
    mode: str = "hybrid"
    created_at: datetime = Field(default_factory=datetime.now)


class IndexStatus(BaseModel):
    file: str
    chunks_added: int = 0
    chunks_removed: int = 0
    links_added: int = 0
    success: bool = True
    error: Optional[str] = None


class SearchResult(BaseModel):
    chunk_id: str
    score: float = 0.0
    file_path: str = ""
    heading_chain: list[str] = Field(default_factory=list)
    content: str = ""
    content_preview: str = ""
    telemetry: Optional[dict] = None
