from aiogram import Router, types
from aiogram.filters import Command

import os

import utils.debugger
from app.external_connections.postgres import POSTGRES

router = Router()
@router.message(Command("test"))
async def test(message: types.Message):
    utils.debugger.TIME_DEBUGGER.debug_time("start")
    utils.debugger.TIME_DEBUGGER.debug_time("finish")
@router.message(Command("ping"))
async def ping(message: types.Message):
    utils.debugger.TIME_DEBUGGER.debug_time("start")
    await message.answer(f'PING')
    utils.debugger.TIME_DEBUGGER.debug_time("finish")
