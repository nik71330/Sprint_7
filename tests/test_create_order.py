import allure
import pytest

from api_client import ScooterApi
from data import OrderData


@allure.epic('Sprint 7')
@allure.feature('Создание заказа')
class TestCreateOrder:
    @allure.title('Заказ можно создать с разными вариантами цвета')
    @pytest.mark.parametrize('color', [['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
    def test_create_order_with_different_color_options_returns_track(self, color):
        payload = OrderData.DEFAULT_ORDER.copy()
        if color:
            payload['color'] = color

        response = ScooterApi.create_order(payload)

        assert response.status_code == 201
        assert 'track' in response.json()
        assert isinstance(response.json()['track'], int)
