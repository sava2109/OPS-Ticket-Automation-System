import decimal
from enum import Enum

import requests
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

async def create_trx(paymentMethod:str, amount:decimal):
    shop_api_key = "6BZqhfhEVnq67IqjigRt2Kvs8qAu4BH9"
    url = f"https://app.inops.net/api/v1/payments"
    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {shop_api_key}'
    }

    payload = {
        "paymentType": "DEPOSIT",
        "paymentMethod": "UPI",
        "amount": 500.00,
        "currency": "INR",
        "description": "Funding the account number 12345",
        "customer": {
            "referenceId": "VIP_customer_12345",
            "firstName": "Yuji",
            "lastName": "Mihn",
            "email": "provider@email.com",
            "phone": "788 2615374",
        },
        "returnUrl": "https://example.com",
        "webhookUrl": "https://webhook.site/b1772428-b470-4e85-8c08-81b3bb7ef85a"
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            data = response.json()

        status = int(data.get('status', 0))

        if status == 200 and 'result' in data:
            result = data['result']
            return result
        else:
            return "None"

    except Exception as e:
        print(f"[check_status] Error: {e}")
        return None