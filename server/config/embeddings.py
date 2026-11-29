from collections.abc import Sequence
from math import sqrt


EMBEDDING_MODEL = "models/gemini-embedding-001"
EMBEDDING_DIMENSION = 768


def normalize_embedding(embedding: Sequence[float]) -> list[float]:
    norm = sqrt(sum(value * value for value in embedding))
    if norm == 0:
        raise ValueError("Cannot normalize an empty or zero-valued embedding.")
    return [value / norm for value in embedding]
