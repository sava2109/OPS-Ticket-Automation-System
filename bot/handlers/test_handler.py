from aiogram import Router, types
from aiogram.filters import Command

import app.utils.debugger
from app.external_connections.postgres import POSTGRES

router = Router()
@router.message(Command("test"))
async def test(message: types.Message):
    app.utils.debugger.TIME_DEBUGGER.debug_time("start")
    app.utils.debugger.TIME_DEBUGGER.debug_time("finish")
@router.message(Command("ping"))
async def ping(message: types.Message):
    app.utils.debugger.TIME_DEBUGGER.debug_time("start")
    await message.answer(f'PING')
    app.utils.debugger.TIME_DEBUGGER.debug_time("finish")

@router.message(Command("gettranzifywebhookschats"))
async def test(message: types.Message):
    result = POSTGRES.get_websocket_setting("tg_chat_receiver_tranzify")
    await message.answer(str(result))
@router.message(Command("getpawebhookschats"))
async def test(message: types.Message):
    result = POSTGRES.get_websocket_setting("tg_chat_receiver_pa")
    await message.answer(str(result))
