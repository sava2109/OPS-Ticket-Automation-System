from aiogram import Router, types
from aiogram.filters import Command

import app.utils.debugger
from app.external_connections.postgres import POSTGRES
import app.external_connections.tranzify as TRANZIFY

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

@router.message(Command("getpawebhookschats"))
async def test(message: types.Message):
    result = POSTGRES.get_websocket_setting("tg_chat_receiver_pa")
    await message.answer(str(result))

@router.message(Command("setdevstatus"))
async def setdevstatus(message: types.Message):
    # Получаем текст после команды и убираем лишние пробелы
    lines = message.text.strip().split('\n')[1:]  # Пропускаем саму команду

    items = []
    for line in lines:
        split_part = line.strip().split(maxsplit=1)
        if len(split_part) == 2:
            variable, status = split_part
            items.append([variable, status])
        else:
            await message.reply(f"❌ Error in line: `{line}`\nFormat: `status identifier`")
            return

    if items:
        responses = []
        for item in items:
            response = await TRANZIFY.set_dev_status(item[0], item[1])
            responses.append(response)
        print(responses)
        await message.reply("\n".join(responses))
    else:
        await message.reply("⚠ Enter data in format:\n`/setdevstatus`\n`trxid1 status1`\n`trxid2 status2`")
@router.message(Command("setsandboxstatus"))
async def setsandboxstatus(message: types.Message):
    # Получаем текст после команды и убираем лишние пробелы
    lines = message.text.strip().split('\n')[1:]  # Пропускаем саму команду

    items = []
    for line in lines:
        split_part = line.strip().split(maxsplit=1)
        if len(split_part) == 2:
            variable, status = split_part
            items.append([variable, status])
        else:
            await message.reply(f"❌ Error in line: `{line}`\nFormat: `status identifier`")
            return

    if items:
        responses = []
        for item in items:
            response = await TRANZIFY.set_sandbox_status(item[0], item[1])
            responses.append(response)
        print(responses)
        await message.reply("\n".join(responses))
    else:
        await message.reply("⚠ Enter data in format:\n`/setdevstatus`\n`trxid1 status1`\n`trxid2 status2`")
