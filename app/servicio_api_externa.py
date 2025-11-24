# aplicacion/api_externa_service.py
import os
import requests
from dotenv import load_dotenv

load_dotenv()

class ApiExternaService:
    def __init__(self):
        self.base_url = os.getenv("API_BASE_URL")
        self.default_lat = float(os.getenv("API_DEFAULT_LAT", "-33.45"))
        self.default_lon = float(os.getenv("API_DEFAULT_LON", "-70.66"))

    def obtener_info_clima(self, lat=None, lon=None):
        if lat is None:
            lat = self.default_lat
        if lon is None:
            lon = self.default_lon

        params = {
            "latitude": lat,
            "longitude": lon,
            "current_weather": "true",
        }

        try:
            response = requests.get(self.base_url, params=params, timeout=5)
            response.raise_for_status()
            data = response.json()

            # Procesamos solo lo que nos interese
            current = data.get("current_weather", {})
            return {
                "temperatura": current.get("temperature"),
                "vel_viento": current.get("windspeed"),
                "hora": current.get("time"),
                "latitud": lat,
                "longitud": lon,
            }
        except requests.RequestException as e:
            print(f"[ERROR] Error al consumir API externa: {e}")
            return None
