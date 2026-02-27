import requests
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

class LocationService:
    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
    
    @classmethod
    async def get_nearby_amenities(cls, location_name: str) -> Dict[str, Any]:
        """
        Calls public OpenStreetMap API to get context about a location.
        """
        try:
            params = {
                "q": f"{location_name}, Dubai",
                "format": "json",
                "limit": 1
            }
            # Nominatim requires a User-Agent
            headers = {"User-Agent": "PropertyStellar/1.0 (contact@propertystellar.ai)"}
            
            response = requests.get(cls.NOMINATIM_URL, params=params, headers=headers, timeout=5)
            if response.status_code == 200 and response.json():
                data = response.json()[0]
                return {
                    "display_name": data.get("display_name"),
                    "lat": data.get("lat"),
                    "lon": data.get("lon"),
                    "type": data.get("type"),
                    "importance": data.get("importance", 0.5),
                    "source": "OpenStreetMap"
                }
        except Exception as e:
            logger.error(f"Error fetching OSM data: {e}")
            
        return {"source": "Local Fallback", "importance": 0.5}

location_service = LocationService()
