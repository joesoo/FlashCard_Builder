from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from .connection import engine
from .models import Base


class ChunkCreate(BaseModel):
    chunk_index: int = Field(ge=0)
    heading_path: str = ""
    content: str = Field(min_length=1)
    token_count: int = Field(default=0, ge=0)
    embedding: list[float] | None = None


class ChunkRead(ChunkCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    document_id: int
    created_at: datetime


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1)
    source_path: str = Field(min_length=1)
    content_hash: str = Field(min_length=1)
    chunks: list[ChunkCreate] = Field(default_factory=list)


class DocumentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    source_path: str
    content_hash: str
    created_at: datetime
    updated_at: datetime
    chunks: list[ChunkRead] = Field(default_factory=list)


def init_db() -> None:
    Base.metadata.create_all(engine)
