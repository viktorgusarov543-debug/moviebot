import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from app.config import settings
from app.handlers.movie import router as movie_router

async def main():
    bot = Bot(token=settings.bot_token, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()
    dp.include_router(movie_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
