from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine, get_db
import models
import schemas
from geoip_utils import get_location
from useragent_utils import get_device_info
from hash_utils import get_visitor_hash
from sqlalchemy import func
from fastapi.responses import FileResponse

app = FastAPI(
    title="Pico Analyzer",
    description="Backend API for Pico Analyzer",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://swati-developer-portfolio.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Pico Analyzer Backend is running"}


@app.post("/sites", response_model=schemas.SiteOut)
def create_site(payload: schemas.SiteCreate, db: Session = Depends(get_db)):
    site = models.Site(name=payload.name, domain=payload.domain)
    db.add(site)
    db.commit()
    db.refresh(site)
    return site


@app.post("/collect")
def collect_event(payload: schemas.EventCreate, request: Request, db: Session = Depends(get_db)):
    site = db.query(models.Site).filter(models.Site.id == payload.site_id).first()
    if not site:
        return {"error": "Invalid site_id"}

    ip_address = request.client.host
    user_agent_string = request.headers.get("user-agent", "")

    location = get_location(ip_address)
    device_info = get_device_info(user_agent_string)
    visitor_hash = get_visitor_hash(ip_address, user_agent_string)

    event = models.Event(
        site_id=payload.site_id,
        page_url=payload.page_url,
        referrer=payload.referrer,
        country=location["country"],
        city=location["city"],
        browser=device_info["browser"],
        os=device_info["os"],
        device_type=device_info["device_type"],
        visitor_hash=visitor_hash,
    )
    db.add(event)
    db.commit()
    db.refresh(event)

    return {"status": "recorded"}

@app.get("/sites/{site_id}/stats", response_model=schemas.SiteStats)
def get_site_stats(site_id: str, db: Session = Depends(get_db)):
    events = db.query(models.Event).filter(models.Event.site_id == site_id).all()

    total_visits = len(events)
    unique_visitors = len(set(e.visitor_hash for e in events))

    top_browsers = {}
    top_countries = {}
    top_devices = {}

    for e in events:
        if e.browser:
            top_browsers[e.browser] = top_browsers.get(e.browser, 0) + 1
        if e.country:
            top_countries[e.country] = top_countries.get(e.country, 0) + 1
        if e.device_type:
            top_devices[e.device_type] = top_devices.get(e.device_type, 0) + 1

    return {
        "total_visits": total_visits,
        "unique_visitors": unique_visitors,
        "top_browsers": top_browsers,
        "top_countries": top_countries,
        "top_devices": top_devices,
    }    

@app.get("/track.js")
def serve_tracking_script():
    return FileResponse("track.js", media_type="application/javascript")  