import aiohttp
from app.config import settings

async def get_ratings(imdb_id: str) -> list[dict]:
    if not imdb_id: return []
    params = {"apikey": settings.omdb_api_key, "i": imdb_id}
    async with aiohttp.ClientSession() as s:
        async with s.get("https://www.omdbapi.com/", params=params) as r:
            data = await r.json()
    return data.get("Ratings", [])
