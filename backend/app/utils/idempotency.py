import hashlib

def generate_idempotency_key(data: dict) -> str:
    """Generate a unique key based on data content."""
    # Sort keys to ensure consistent ordering
    serialized = str(sorted(data.items()))
    return hashlib.sha256(serialized.encode('utf-8')).hexdigest()
