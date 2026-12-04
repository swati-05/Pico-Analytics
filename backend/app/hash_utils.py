import hashlib
from datetime import date


def get_visitor_hash(ip_address: str, user_agent: str) -> str:
    today = date.today().isoformat()
    raw = f"{ip_address}-{user_agent}-{today}"
    return hashlib.sha256(raw.encode()).hexdigest()