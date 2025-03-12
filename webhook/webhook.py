from fastapi import FastAPI, Request
import json
import os
from dotenv import load_dotenv
from bot.bot import bot

from app.external_connections.postgres import POSTGRES

load_dotenv()

def create_app():
    app = FastAPI()
    @app.post("/webhook/tranzify")
    async def webhook_handler(request: Request):
        data = await request.json()
        result = POSTGRES.get_websocket_setting("tg_chat_receiver_tranzify")
        for value in result:
            await bot.send_message(
                chat_id=value,
                text=f"Tranzify callback:\n\n{json.dumps(data, indent=2)}"
            )
        return {"status": "ok"}

    @app.post("/webhook/pa")
    async def webhook_handler(request: Request):
        data = await request.json()
        result = POSTGRES.get_websocket_setting("tg_chat_receiver_pa")
        for value in result:
            await bot.send_message(
                chat_id=value,
                text=f"PayAdmit callback:\n\n{json.dumps(data, indent=2)}"
            )
        return {"status": "ok"}

    return app
