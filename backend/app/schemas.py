import uuid
from datetime import datetime
from pydantic import BaseModel


class SiteCreate(BaseModel):
    name: str
    domain: str | None = None


class SiteOut(BaseModel):
    id: uuid.UUID
    name: str
    domain: str | None
    created_at: datetime

    class Config:
        from_attributes = True

class EventCreate(BaseModel):
    site_id: uuid.UUID
    page_url: str | None = None
    referrer: str | None = None

class SiteStats(BaseModel):
    total_visits: int
    unique_visitors: int
    top_browsers: dict[str, int]
    top_countries: dict[str, int]
    top_devices: dict[str, int]