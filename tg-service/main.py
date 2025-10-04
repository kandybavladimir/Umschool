import asyncio
import logging
import sys
from aiogram import Bot
from handlers import dp
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

# TOKEN = Settings.BOT_TOKEN.get_secret_value()
TOKEN = "8381923998:AAF8Hn4zdc0IYFFLpF_K7UhyJId4MoO8V-s"


async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
