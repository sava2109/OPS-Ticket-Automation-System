from enum import Enum

import httpx
import json

class PG_TRX_STATUS(Enum):
    COMPLETED = "COMPLETED"
    DECLINED = "DECLINED"
    CHARGEBACK = "CHARGEBACK"
    CANCELLED = "CANCELLED"
    CHECKOUT = "CHECKOUT"
    PENDING = "PENDING"
    AWAITING_WEBHOOK = "AWAITING_WEBHOOK"
    AWAITING_REDIRECT = "AWAITING_REDIRECT"
class PG_PAYMENT_TYPE(Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAWAL = "WITHDRAWAL"
    REFUND = "REFUND"
    CHARGEBACK = "CHARGEBACK"

class PGAnswer:
    def __init__(self, trx_id:str=None,
                 state:str=None, paymentType:str=None, paymentMethod:str=None,
                 terminal:str=None):
        self.trx_id = trx_id
        self.state = state
        self.paymentType = paymentType
        self.paymentMethod = paymentMethod
        self.terminal = terminal


async def check_status(shop_api_key: str, trx_id: str) -> PGAnswer | None:
    if shop_api_key is None:
        return None

    url = f"https://app.inops.net/api/v1/payments/{trx_id}"
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {shop_api_key}'
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            data = response.json()

        status = int(data.get('status', 0))

        if status == 200 and 'result' in data:
            result = data['result']
            return PGAnswer(
                trx_id=result.get('id'),
                state=result.get('state'),
                paymentType=result.get('paymentType'),
                paymentMethod=result.get('paymentMethod', None),
                terminal=result.get('terminalName') or None
            )
        else:
            return None

    except Exception as e:
        print(f"[check_status] Error: {e}")
        return None

async def set_dev_status(trx_id: str, status: str) -> str:
    url = f"https://callbacks-demo.tranzify.app/handler/manual"
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer zZMgnWeNJbS54g9T0Q7rk8hqzJ',
        'api-key': 'zZMgnWeNJbS54g9T0Q7rk8hqzJ'
    }

    match status:
        case "Complete":
            status_id = 6
        case "Canceled":
            status_id = 9
        case _:
            return f"{trx_id}: Wrong status"

    payload = {
        "type": "change_status",
        "ref": trx_id,
        "status_id": status_id
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=headers, json=payload)
            data = response.json()

            if data['success']:
                return f"{trx_id}: Success"
            else:
                return f"{trx_id}: {data['error']}"

    except Exception as e:
        print(f"[check_status] Error: {e}")
        return None
async def set_sandbox_status(trx_id: str, status: str) -> str:
    url = f"https://callbacks-demo.tranzify.app/handler/manual"
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer zZMgnWeNJbS54g9T0Q7rk8hqzJ',
        'api-key': 'zZMgnWeNJbS54g9T0Q7rk8hqzJ'
    }

    match status:
        case "Complete":
            status_id = 6
        case "Canceled":
            status_id = 9
        case _:
            return f"{trx_id}: Wrong status"

    payload = {
        "type": "change_status",
        "ref": trx_id,
        "status_id": status_id
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=headers, json=payload)
            data = response.json()

            if data['success']:
                return f"{trx_id}: Success"
            else:
                return f"{trx_id}: {data['error']}"

    except Exception as e:
        print(f"[check_status] Error: {e}")
        return None