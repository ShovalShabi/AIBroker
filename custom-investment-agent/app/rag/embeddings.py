from abc import ABC, abstractmethod


class EmbeddingClient(ABC):
    @abstractmethod
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        raise NotImplementedError


class DummyEmbeddingClient(EmbeddingClient):
    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        for text in texts:
            length = len(text)
            checksum = float(sum(ord(c) for c in text) % 1000)
            vectors.append([float(length), checksum, checksum / (length + 1)])
        return vectors
