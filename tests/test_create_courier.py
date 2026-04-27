import allure
import pytest

from api_client import ScooterApi
from data import Messages
from helpers import copy_without_field


@allure.epic('Sprint 7')
@allure.feature('Создание курьера')
class TestCreateCourier:
    @allure.title('Курьера можно создать')
    def test_create_courier_success(self, courier_payload):
        response = ScooterApi.create_courier(courier_payload)
        courier_id = ScooterApi.login_courier({
            'login': courier_payload['login'],
            'password': courier_payload['password']
        }).json()['id']

        assert response.status_code == 201
        assert response.json() == {'ok': True}

        ScooterApi.delete_courier(courier_id)

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_two_same_couriers_returns_error(self, created_courier):
        payload, _ = created_courier
        response = ScooterApi.create_courier(payload)

        assert response.status_code == 409
        assert response.json()['message'] == Messages.LOGIN_ALREADY_EXISTS

    @allure.title('Для создания курьера нужны все обязательные поля')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_create_courier_without_required_field_returns_error(self, courier_payload, field):
        payload = copy_without_field(courier_payload, field)
        response = ScooterApi.create_courier(payload)

        assert response.status_code == 400
        assert response.json()['message'] == Messages.NOT_ENOUGH_DATA_FOR_CREATE

    @allure.title('Нельзя создать курьера с логином, который уже есть')
    def test_create_courier_with_existing_login_returns_error(self, created_courier):
        payload, _ = created_courier
        same_login_payload = {
            'login': payload['login'],
            'password': 'new_password',
            'firstName': 'new_name'
        }
        response = ScooterApi.create_courier(same_login_payload)

        assert response.status_code == 409
        assert response.json()['message'] == Messages.LOGIN_ALREADY_EXISTS
