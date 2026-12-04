import geoip2.database
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "GeoLite2-City.mmdb")

reader = geoip2.database.Reader(DB_PATH)


def get_location(ip_address: str):
    try:
        response = reader.city(ip_address)
        return {
            "country": response.country.name,
            "city": response.city.name,
        }
    except Exception:
        return {
            "country": None,
            "city": None,
        }