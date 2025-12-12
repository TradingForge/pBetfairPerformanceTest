import json
import time

import requests
from requests import Session, Response

def create_session(api_key: str, username: str, password: str) -> Session or None:
    result = Session()
    result.headers['X-Application'] = api_key
    result.headers['content-type'] = 'application/json'
    result.headers['accept'] = 'application/json'
    result.headers['Connection'] = 'keep-alive'

    def login_session() -> Response:
        return result.post('https://identitysso.betfair.com/api/login', data={
            'username': username,
            'password': password
        }, headers={
            'content-type': 'application/x-www-form-urlencoded'
        })
    try:
        login = login_session()
        if not login.ok or not login.json()['status'] == 'SUCCESS':
            result.close()
            return None
        result.headers['X-Authentication'] = login.json()['token']
    except Exception as e:
        print(e)
        result.close()
        return None
    return result


def keep_alive_session(session: Session) -> bool:
    try:
        keep_alive = session.get('https://identitysso.betfair.com/api/keepAlive')
        if not keep_alive.ok or not keep_alive.json()['status'] == 'SUCCESS':
            return False
        return True
    except Exception as e:
        print(e)
        return False


def prepare_request(session: Session) -> None:
    session.post('https://api.betfair.com/exchange/betting/json-rpc/v1', json={
        "jsonrpc": "2.0",
        "method": "SportsAPING/v1.0/placeOrders",
        "params": {
            "marketId": "invalid"
        }
    })


API_URL = 'https://api.betfair.com/exchange/betting/json-rpc/v1'


def send_order(session: Session, parameters):
    time_begin = time.perf_counter()
    response = session.post(API_URL, json=
    {
        "jsonrpc": "2.0",
        "method": "SportsAPING/v1.0/placeOrders",
        "params": parameters
    })
    time_end = time.perf_counter()
    print(f'Elapsed: {int((time_end - time_begin) * 1000 + 0.1)}ms')
    print(response.text)




# send a real order
#  { MarketId = "1.220954948", SelectionId = "47999" };
order = {
    'marketId': '1.220954948',
    'instructions': [
        {
            'selectionId': '47999',
            'handicap': '0',
            'side': 'BACK',
            'orderType': 'LIMIT',
            'limitOrder': {'size': '1.0', 'price': '2.1'}
        }
    ]
}

async_order = {
    'marketId': '1.220954948',
    'async': 'True',
    'instructions': [
        {
            'selectionId': '47999',
            'handicap': '0',
            'side': 'BACK',
            'orderType': 'LIMIT',
            'limitOrder': {'size': '1.0', 'price': '2.1'}
        }
    ]
}

s = create_session('vPNcomt9ZMAxsVqw', 'm.tradingforge@gmail.com', 'KLUHd7d%jhg!!')
print('Sending an order with prepare...')
prepare_request(s)
send_order(s, async_order)
send_order(s, order)
send_order(s, async_order)
send_order(s, order)
send_order(s, async_order)
