import os
import requests
from schemas import PlacesResult, Place
from dotenv import load_dotenv

load_dotenv()


def search_places(city: str, query: str = "cafe") -> PlacesResult:
    api_key = os.getenv("FOURSQUARE_API_KEY")
    if not api_key:
        raise ValueError("FOURSQUARE_API_KEY not set")

    url = "https://api.foursquare.com/v3/places/search"
    headers = {
        "Accept": "application/json",
        "Authorization": api_key,
    }
    params = {
        "near": city,
        "query": query,
        "limit": 5,
    }

    resp = requests.get(url, headers=headers, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    places = []
    for item in data.get("results", []):
        places.append(
            Place(
                name=item.get("name"),
                category=item.get("categories", [{}])[0].get("name") if item.get("categories") else None,
                address=item.get("location", {}).get("formatted_address"),
                rating=None,
            )
        )

    return PlacesResult(city=city, places=places)
