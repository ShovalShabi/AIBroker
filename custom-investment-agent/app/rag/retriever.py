from app.rag.embeddings import EmbeddingClient
from app.rag.ingest import QdrantStore
from app.rag.schemas import RetrievedChunk


class RAGRetriever:
    def __init__(self, embedder: EmbeddingClient, store: QdrantStore):
        self.embedder = embedder
        self.store = store

    def query(self, question: str, top_k: int = 5) -> list[RetrievedChunk]:
        if not self.store.items:
            return []
        qv = self.embedder.embed_texts([question])[0]

        def score(vec: list[float]) -> float:
            return sum(a * b for a, b in zip(qv, vec, strict=False))

        ranked = sorted(self.store.items, key=lambda x: score(x["vector"]), reverse=True)[:top_k]
        return [
            RetrievedChunk(id=item["id"], score=score(item["vector"]), text=item["payload"]["text"], source="local")
            for item in ranked
        ]
