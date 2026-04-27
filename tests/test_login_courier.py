import allure
import pytest

from api_client import ScooterApi
from data import Messages
from helpers import copy_without_field, generate_random_string


@allure.epic('Sprint 7')
@allure.feature('Логин курьера')
class TestLoginCourier:
    @allure.title('Курьер может авторизоваться')
    def test_login_courier_success_returns_id(self, created_courier):
        payload, _ = created_courier
        response = ScooterApi.login_courier({
            'login': payload['login'],
            'password': payload['password']
        })

        assert response.status_code == 200
        assert 'id' in response.json()
        assert isinstance(response.json()['id'], int)

    @allure.title('Для авторизации нужно передать все обязательные поля')
    @pytest.mark.parametrize('field', ['login', 'password'])
    def test_login_without_required_field_returns_error(self, created_courier, field):
        payload, _ = created_courier
        login_payload = {'login': payload['login'], 'password': payload['password']}
        response = ScooterApi.login_courier(copy_without_field(login_payload, field))

        assert response.status_code == 400
        assert response.json()['message'] == Messages.NOT_ENOUGH_DATA_FOR_LOGIN

    @allure.title('Если неправильно указать логин, система вернёт ошибку')
    def test_login_with_wrong_login_returns_error(self, created_courier):
        payload, _ = created_courier
        response = ScooterApi.login_courier({
            'login': generate_random_string(),
            'password': payload['password']
        })

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCOUNT_NOT_FOUND

    @allure.title('Если неправильно указать пароль, система вернёт ошибку')
    def test_login_with_wrong_password_returns_error(self, created_courier):
        payload, _ = created_courier
        response = ScooterApi.login_courier({
            'login': payload['login'],
            'password': generate_random_string()
        })

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCOUNT_NOT_FOUND

    @allure.title('Если авторизоваться под несуществующим пользователем, запрос вернёт ошибку')
    def test_login_nonexistent_courier_returns_error(self):
        response = ScooterApi.login_courier({
            'login': generate_random_string(),
            'password': generate_random_string()
        })

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ACCOUNT_NOT_FOUND
