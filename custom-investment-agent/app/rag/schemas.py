from pydantic import BaseModel


class IngestRequest(BaseModel):
    paths: list[str]
    chunk_size: int = 400
    chunk_overlap: int = 50


class QueryRequest(BaseModel):
    question: str
    top_k: int = 5


class RetrievedChunk(BaseModel):
    id: str
    score: float
    text: str
    source: str
