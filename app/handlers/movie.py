import re
from aiogram import Router, types
from aiogram.filters import Command
from app.services.tmdb import search_movie, get_details
from app.services.omdb import get_ratings
from app.services.formatter import build_caption, top_cast, find_trailer

router = Router()

@router.message(Command("movie"))
async def cmd_movie(msg: types.Message):
    query = (msg.text or "").split(maxsplit=1)
    if len(query) < 2:
        return await msg.answer("Использование: /movie <название> [год]\nНапример: /movie Матрица 1999")
    raw = query[1].strip()
    m = re.match(r"^(.*?)\s+(\d{4})$", raw)
    title, year = (m.group(1), int(m.group(2))) if m else (raw, None)
    movie = await search_movie(title, year)
    if not movie:
        return await msg.answer("Фильм не найден.")
    details = await get_details(movie["id"])
    ratings = await get_ratings(details.get("external_ids", {}).get("imdb_id"))
    caption = build_caption(details, ratings)
    trailer = find_trailer(details)
    if trailer: caption += f"\n\n?? <a href=\"{trailer}\">Трейлер</a>"
    cast = top_cast(details)
    if cast:
        caption += "\n\n<b>В ролях:</b>\n" + "\n".join(f"• {c['name']} — {c['role']}" for c in cast)
    caption += "\n\n<i>Данные: TMDB, OMDb</i>"
    poster = details.get("poster_path")
    media = []
    if poster:
        media.append(types.InputMediaPhoto(media=f"https://image.tmdb.org/t/p/w500{poster}", caption=caption, parse_mode="HTML"))
    for c in cast:
        media.append(types.InputMediaPhoto(media=c["url"]))
    if media:
        await msg.answer_media_group(media)
    else:
        await msg.answer(caption, parse_mode="HTML")
