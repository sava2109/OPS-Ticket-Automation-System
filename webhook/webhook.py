from fastapi import FastAPI, Request
import json
import os
from dotenv import load_dotenv
from bot.bot import bot

load_dotenv()

def create_app():
    app = FastAPI()
    @app.post("/webhook/tranzify")
    async def webhook_handler(request: Request):
        data = await request.json()
        print(data)
        await bot.send_message(
            chat_id=os.getenv("SUPERADMIN_TG_ID"),
            text=json.dumps(data, indent=2)
        )
        return {"status": "ok"}

    return app
