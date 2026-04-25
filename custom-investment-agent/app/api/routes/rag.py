from fastapi import APIRouter

from app.rag.embeddings import DummyEmbeddingClient
from app.rag.ingest import QdrantStore, RAGIngestService
from app.rag.retriever import RAGRetriever
from app.rag.schemas import IngestRequest, QueryRequest

router = APIRouter()
store = QdrantStore()
embedder = DummyEmbeddingClient()


@router.post("/ingest")
def ingest(req: IngestRequest) -> dict:
    service = RAGIngestService(embedder=embedder, store=store)
    count = service.ingest_paths(req.paths, req.chunk_size, req.chunk_overlap)
    return {"ingested_chunks": count}


@router.post("/query")
def query(req: QueryRequest) -> dict:
    retriever = RAGRetriever(embedder=embedder, store=store)
    chunks = retriever.query(req.question, req.top_k)
    return {"chunks": [c.model_dump() for c in chunks]}
