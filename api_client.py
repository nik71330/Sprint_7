import requests

from constants import (
    BASE_URL,
    CREATE_COURIER,
    LOGIN_COURIER,
    DELETE_COURIER,
    ORDERS,
    ACCEPT_ORDER,
    GET_ORDER_BY_TRACK,
)


class ScooterApi:
    @staticmethod
    def create_courier(payload):
        return requests.post(f'{BASE_URL}{CREATE_COURIER}', data=payload)

    @staticmethod
    def login_courier(payload):
        return requests.post(f'{BASE_URL}{LOGIN_COURIER}', data=payload)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f'{BASE_URL}{DELETE_COURIER.format(courier_id=courier_id)}')

    @staticmethod
    def delete_courier_without_id():
        return requests.delete(f'{BASE_URL}/api/v1/courier')

    @staticmethod
    def create_order(payload):
        return requests.post(f'{BASE_URL}{ORDERS}', json=payload)

    @staticmethod
    def get_orders():
        return requests.get(f'{BASE_URL}{ORDERS}')

    @staticmethod
    def accept_order(order_id, courier_id=None):
        params = {}
        if courier_id is not None:
            params['courierId'] = courier_id
        return requests.put(f'{BASE_URL}{ACCEPT_ORDER.format(order_id=order_id)}', params=params)

    @staticmethod
    def accept_order_without_order_id(courier_id):
        return requests.put(f'{BASE_URL}/api/v1/orders/accept', params={'courierId': courier_id})

    @staticmethod
    def get_order_by_track(track=None):
        params = {}
        if track is not None:
            params['t'] = track
        return requests.get(f'{BASE_URL}{GET_ORDER_BY_TRACK}', params=params)
