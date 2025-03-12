import asyncio
from ticket_engine import auto_request_state, manual_request_state
from app.external_connections.postgres import POSTGRES
from bot.bot import bot

polling_timeout = 60
active_session = True

async def run_trx_state_machine(timeout: int = 60):
    polling_timeout = timeout
    active_session = True

    try:
        while active_session:
            await update()
            await asyncio.sleep(polling_timeout)
    except Exception as e:
        print(f"[trx_state_machine] Polling stopped with error: {e}")
    finally:
        await emit_shutdown()


async def stop_trx_state_machine():
    global active_session
    active_session = False


async def emit_shutdown():
    # Здесь можно добавить очистку ресурсов, логирование и т.д.
    print("[trx_state_machine] Shutdown emitted")


async def update():
    active_tickets = POSTGRES.get_all_tickets(closed=False)
    if not active_tickets:
        return

    tasks = []

    for ticket in active_tickets:
        if not ticket.manual:
            tasks.append(auto_request_state.check_trx(ticket_data=ticket, bot=bot))
        else:
            tasks.append(manual_request_state.check_trx(ticket_data=ticket, bot=bot))

    await asyncio.gather(*tasks)
