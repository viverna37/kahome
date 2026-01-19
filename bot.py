import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage

from config import load_config
from database.db import db
from middlewares.database import DatabaseMiddleware

logging.basicConfig(
    level=logging.WARNING,  # Общий уровень логирования (для всех логгеров)
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

# Устанавливаем уровень логирования для aiogram в INFO (или DEBUG)
logging.getLogger("aiogram").setLevel(logging.INFO)


async def main():
    config = load_config()
    bot = Bot(token=config.tg_bot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    await db.init(config.db.url)
    print(config.db.url)
    await db.create_tables()
    dp["config"] = config
    dp["dp"] = dp

    # import StartHandler
    from handlers.start_handlers import router as start_handlers

    # Import AdminHandlers
    from handlers.admin_handlers.admin_utm import router as admin_utm_handlers
    from handlers.admin_handlers.admin_mailing_router import router as admin_mailing_router
    from handlers.admin_handlers.peoples_handlers import router as peoples_router

    # Import UserHandlers
    from handlers.user_handlers.about import router as about_handlers
    from handlers.user_handlers.rules import router as rules_handlers
    # from handlers.user_handlers.catalog import router as catalogs_handlers
    from handlers.user_handlers.how_to_book import router as how_to_book_handlers

    dp.include_router(start_handlers)

    dp.include_router(about_handlers)
    dp.include_router(rules_handlers)
    # dp.include_router(catalogs_handlers)
    dp.include_router(how_to_book_handlers)

    dp.include_router(admin_utm_handlers)
    dp.include_router(admin_mailing_router)
    dp.include_router(peoples_router)

    dp.update.middleware(DatabaseMiddleware())

    try:
        await bot.delete_webhook()
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Ошибка при запуске бота: {e}")
        await bot.close()


if __name__ == "__main__":
    asyncio.run(main())
