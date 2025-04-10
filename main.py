import asyncio
import uvicorn

from bot.bot import run_bot, bot
from webhook.webhook import create_app
from ticket_engine.ticket_engine import run_trx_state_machine

async def start_all():
    # FastAPI сервер
    app = create_app()
    api_task = asyncio.create_task(
        uvicorn.Server(
            uvicorn.Config(app, host="0.0.0.0", port=3000)
        ).serve()
    )

    # Telegram-бот
    bot_task = asyncio.create_task(run_bot())

    # Процесс с машиной состояний
    ticket_engine_task = asyncio.create_task(run_trx_state_machine())

    await asyncio.gather(api_task,
                         bot_task,
                         ticket_engine_task
                         )

if __name__ == "__main__":
    asyncio.run(start_all())
