import asyncio
import logging
import sys

from keyboards.keyboard_MainMenu import router as keyboard_MainMenu
from keyboards.keyboard_Schedule import router as keyboard_Schedule
from handlers.some import dp as some

from maxapi import Bot, Dispatcher
from maxapi.types import BotStarted
from core.config import config


async def main():
    bot = Bot(config.BOT_TOKEN)
    dp = Dispatcher()

    @dp.bot_started()
    async def bot_started(event: BotStarted):
        
        if (event.user.is_bot):
            return
        
        await event.bot.send_message(  # type: ignore
            chat_id=event.chat_id,
            text=f'Добрый день, {event.user.first_name} {event.user.last_name}!\n \nЯ официальный бот Академии ФСИН России. \nСоздан сотрудниками информационно-технического отдела. \n\nДля начала работы нажмите /start'
        )

    dp.include_routers(keyboard_MainMenu, keyboard_Schedule, some)
    # dp.include_routers(keyboard_Schedule)

    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        if config.APP_MODE == "dev":
            logging.basicConfig(
                level=logging.INFO,
                stream=sys.stdout,
                format="%(asctime)s %(levelname)s %(name)s: %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
        else:
            logging.basicConfig(level=logging.ERROR, stream=sys.stdout)
        print("Bot started...")
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot stopped.")
