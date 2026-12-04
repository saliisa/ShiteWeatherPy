from fastapi import FastAPI
import openmeteo_requests
import requests_cache
from retry_requests import retry

app = FastAPI()

cities = {
    "oulu": (65.0121, 25.4651),
    "helsinki": (60.1699, 24.9384),
    "tampere": (61.4978, 23.7610)
}

cache_session = requests_cache.CachedSession('.cache', expire_after=3600) #Stores responses for an hour
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session=retry_session) #open meteo client

@app.get("/weather/{city}")
def get_weather(city: str):
    city = city.lower()

    if city not in cities:
        return {"error": "City not found"}

    lat, lon = cities[city]

    responses = openmeteo.weather_api(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "current": ["temperature_2m", "relative_humidity_2m"]
        }
    )

    response = responses[0]
    current = response.Current()

    return {
        "city": city.title(),
        "temperature": current.Variables(0).Value(),
        "humidity": current.Variables(1).Value()
    }