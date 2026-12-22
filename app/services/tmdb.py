import aiohttp
from app.config import settings
TMDB = "https://api.themoviedb.org/3"

async def search_movie(title: str, year: int | None = None) -> dict | None:
    params = {"api_key": settings.tmdb_api_key, "query": title, "language": settings.tmdb_lang}
    if year: params["year"] = year
    async with aiohttp.ClientSession() as s:
        async with s.get(f"{TMDB}/search/movie", params=params) as r:
            data = await r.json()
    results = data.get("results", [])
    return results[0] if results else None

async def get_details(movie_id: int) -> dict:
    params = {"api_key": settings.tmdb_api_key, "language": settings.tmdb_lang,
              "append_to_response": "credits,videos,external_ids"}
    async with aiohttp.ClientSession() as s:
        async with s.get(f"{TMDB}/movie/{movie_id}", params=params) as r:
            return await r.json()
