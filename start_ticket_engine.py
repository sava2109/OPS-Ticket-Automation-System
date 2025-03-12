import asyncio
from bot.bot import bot
from ticket_engine.ticket_engine import run_trx_state_machine

if __name__ == "__main__":
    asyncio.run(run_trx_state_machine())
