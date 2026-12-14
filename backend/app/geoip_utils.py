import geoip2.database
import requests
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "GeoLite2-City.mmdb")
reader = geoip2.database.Reader(DB_PATH)


def get_location(ip_address: str):
    # Try local MaxMind database first (fast, no external dependency)
    try:
        response = reader.city(ip_address)
        if response.city.name:
            return {
                "country": response.country.name,
                "city": response.city.name,
            }
    except Exception:
        pass

    # Fallback: free online API, only used when local lookup has no city
    try:
        res = requests.get(f"https://ipapi.co/{ip_address}/json/", timeout=2)
        data = res.json()
        if data.get("city"):
            return {
                "country": data.get("country_name"),
                "city": data.get("city"),
            }
    except Exception:
        pass

    return {"country": None, "city": None}