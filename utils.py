import hashlib
import json


def hash_large_text(text: str, algorithm: str = "sha256") -> str:
    """Hash large text efficiently using hashlib (default: sha256)."""
    h = hashlib.new(algorithm)
    chunk_size = 4096
    for i in range(0, len(text), chunk_size):
        h.update(text[i:i + chunk_size].encode("utf-8"))
    return h.hexdigest()


def serialize_to_json(data) -> str:
    """Serialize data to a JSON string."""
    return json.dumps(data, ensure_ascii=False, indent=2)
