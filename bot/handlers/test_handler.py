from aiogram import Router, types
from aiogram.filters import Command

import app.utils.debugger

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
