import asyncio
import logging
from aiogram import Bot, Dispatcher
from handlers.config import BOT_TOKEN
from handlers.handlers import router

async def main():
    logging.basicConfig(level=logging.INFO)
    
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    
    dp.include_router(router)
    
    # Удаляем старые апдейты, чтобы бот не отвечал на старое при запуске
    await bot.delete_webhook(drop_pending_updates=True)
    
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())