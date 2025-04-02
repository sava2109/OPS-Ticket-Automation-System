from aiogram.types import Message
import app.external_connections.ops_pa as ops_pa
from app.external_connections.postgres import POSTGRES, PostgresShop
from bot.request_state_machines.create_task.India import UPI, UPINEO, IMPS


# Check trx exists
async def run_state_machine(message: Message, transaction_id: str, shops: list[PostgresShop], message_full_text) -> bool:
    pg_answer = None
    shop = None
    for possible_shop in shops:
        shop_api_key = POSTGRES.get_shop_api_key(possible_shop.pg_api_key_id).pg_api_key
        pg_answer = await ops_pa.check_status(shop_api_key, transaction_id)
        if pg_answer is not None:
            shop = possible_shop
            break
    if shop is None:
        print(f"TRX DOESN'T EXISTS: id:{transaction_id}, shop:{shops}")
        await message.reply(f"{message_full_text}\n"
                            f"This transaction ID doesn't exists\n"
                            f"Try again with correct OPS transaction ID inside")
        return False

    match pg_answer.paymentMethod:
        case "UPI":
            return await UPI.run_state(message, pg_answer, shop, message_full_text)
        case "UPINEO":
            return await UPINEO.run_state(message, pg_answer, shop, message_full_text)
        case "UPIINTENT":
            return await UPI.run_state(message, pg_answer, shop, message_full_text)
        case "IMPS":
            return await IMPS.run_state(message, pg_answer, shop, message_full_text)
    return False
