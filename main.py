import asyncio
import sys
from datetime import datetime
from os import getenv
from pathlib import Path
from zoneinfo import ZoneInfo

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from loguru import logger

load_dotenv()

from handlers import admin, curator, start


def setup_logging():
    log_dir = Path('logs')
    log_dir.mkdir(exist_ok=True)

    log_level = getenv('LOG_LEVEL', 'INFO').upper()

    logger.remove()

    log_format = (
        '<green>{extra[moscow_time]}</green> | '
        '<level>{level}</level> | '
        '<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - '
        '<level>{message}</level>'
    )

    logger.add(
        log_dir / 'bot.log',
        level=log_level,
        format=log_format,
        rotation='10 MB',
        retention='7 days',
        compression='zip',
        encoding='utf-8',
        enqueue=True,
    )

    logger.add(
        sys.stdout,
        level=log_level,
        format=log_format,
        enqueue=True,
    )

    logger.configure(
        patcher=lambda record: record['extra'].update(
            moscow_time=datetime.now(
                ZoneInfo('Europe/Moscow')).strftime('%Y-%m-%d %H:%M:%S')
        )
    )

    return logger


TOKEN = getenv('TOKEN')

dp = Dispatcher()
dp.include_routers(start.router, admin.router, curator.router)

# dp.callback_query.middleware(DatabaseMiddleware(session_pool))
# dp.message.middleware(DatabaseMiddleware(session_pool))


async def main() -> None:
    logger = setup_logging()
    logger.info('Запуск Telegram бота...')

    bot = Bot(token=TOKEN)

    try:
        # await init_db()
        logger.info('База данных инициализирована')
        logger.info('Бот запущен и готов к работе')
        await dp.start_polling(bot)
    except Exception as e:
        logger.exception(f'Ошибка при запуске бота: {e}')
    finally:
        await bot.session.close()
        logger.info('Сессия бота закрыта')


if __name__ == '__main__':
    asyncio.run(main())
