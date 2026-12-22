from app.config import settings

def build_caption(movie: dict, ratings: list[dict]) -> str:
    title = movie.get("title") or movie.get("original_title")
    year = (movie.get("release_date") or "")[:4]
    runtime = movie.get("runtime")
    genres = ", ".join(g["name"] for g in movie.get("genres", []))
    lines = [f"<b>{title}</b> ({year})", f"? {runtime} мин Ј ?? {genres}"]
    if ratings:
        lines.append("?? " + " Ј ".join(f"{r['Source']}: {r['Value']}" for r in ratings))
    director = next((c["name"] for c in movie.get("credits", {}).get("crew", []) if c.get("job") == "Director"), None)
    if director: lines.append(f"?? –ежиссЄр: {director}")
    overview = movie.get("overview")
    if overview: lines.append(f"\n<i>{overview[:300]}{'Е' if len(overview) > 300 else ''}</i>")
    return "\n".join(lines)

def top_cast(movie: dict, n: int = 5) -> list[dict]:
    out = []
    for c in movie.get("credits", {}).get("cast", [])[:n]:
        p = c.get("profile_path")
        if not p: continue
        out.append({"url": f"{settings.tmdb_image_base}/w185{p}", "name": c["name"], "role": c.get("character") or ""})
    return out

def find_trailer(movie: dict) -> str | None:
    for v in movie.get("videos", {}).get("results", []):
        if v.get("site") == "YouTube" and v.get("type") == "Trailer" and v.get("iso_639_1") in ("ru", "en"):
            return f"https://youtu.be/{v['key']}"
    return None
