from pathlib import Path

from app.rag.embeddings import EmbeddingClient


def chunk_text(text: str, chunk_size: int = 400, chunk_overlap: int = 50) -> list[str]:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be > 0")
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        if end == len(text):
            break
        start = end - chunk_overlap
    return chunks


class QdrantStore:
    def __init__(self):
        self.items: list[dict] = []

    def upsert(self, points: list[dict]) -> None:
        self.items.extend(points)


class RAGIngestService:
    def __init__(self, embedder: EmbeddingClient, store: QdrantStore):
        self.embedder = embedder
        self.store = store

    def ingest_paths(self, paths: list[str], chunk_size: int = 400, chunk_overlap: int = 50) -> int:
        payloads: list[tuple[str, str]] = []
        for path in paths:
            p = Path(path)
            text = p.read_text(encoding="utf-8")
            for i, chunk in enumerate(chunk_text(text, chunk_size, chunk_overlap)):
                payloads.append((f"{p.stem}-{i}", chunk))

        vectors = self.embedder.embed_texts([chunk for _, chunk in payloads])
        points = [
            {"id": pid, "vector": vec, "payload": {"text": chunk}}
            for (pid, chunk), vec in zip(payloads, vectors, strict=False)
        ]
        self.store.upsert(points)
        return len(points)
