import pytest

from api_client import ScooterApi
from data import OrderData
from helpers import generate_courier_payload


@pytest.fixture
def courier_payload():
    return generate_courier_payload()


@pytest.fixture
def created_courier():
    payload = generate_courier_payload()
    create_response = ScooterApi.create_courier(payload)
    assert create_response.status_code == 201

    login_response = ScooterApi.login_courier({
        'login': payload['login'],
        'password': payload['password']
    })
    assert login_response.status_code == 200
    courier_id = login_response.json()['id']

    yield payload, courier_id

    ScooterApi.delete_courier(courier_id)


@pytest.fixture
def created_order_track():
    payload = OrderData.DEFAULT_ORDER.copy()
    response = ScooterApi.create_order(payload)
    assert response.status_code == 201
    return response.json()['track']


@pytest.fixture
def created_order_id(created_order_track):
    response = ScooterApi.get_order_by_track(created_order_track)
    assert response.status_code == 200
    return response.json()['order']['id']
