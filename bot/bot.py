from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
import os

from bot.handlers.setup_handler import router as setup_router
from bot.handlers.test_handler import router as test_router
from bot.handlers.transaction_handler import router as transaction_router

load_dotenv()
bot = Bot(token=os.getenv("TG_TOKEN"))
dp = Dispatcher()


async def run_bot():
    dp.include_routers(setup_router,
                       test_router,
                       transaction_router)
    print("polling")
    await dp.start_polling(bot)
