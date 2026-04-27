import allure

from api_client import ScooterApi
from data import Messages


@allure.epic('Sprint 7')
@allure.feature('Принять заказ')
class TestAcceptOrder:
    @allure.title('Успешный запрос принятия заказа возвращает ok true')
    def test_accept_order_success_returns_ok_true(self, created_courier, created_order_id):
        _, courier_id = created_courier
        response = ScooterApi.accept_order(created_order_id, courier_id)

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Если не передать id курьера, запрос вернёт ошибку')
    def test_accept_order_without_courier_id_returns_error(self, created_order_id):
        response = ScooterApi.accept_order(created_order_id)

        assert response.status_code == 400
        assert response.json()['message'] == Messages.NOT_ENOUGH_DATA_FOR_SEARCH

    @allure.title('Если передать неверный id курьера, запрос вернёт ошибку')
    def test_accept_order_with_invalid_courier_id_returns_error(self, created_order_id):
        response = ScooterApi.accept_order(created_order_id, 999999999)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.COURIER_ID_NOT_FOUND

    @allure.title('Если не передать id заказа, запрос вернёт ошибку')
    def test_accept_order_without_order_id_returns_error(self, created_courier):
        _, courier_id = created_courier
        response = ScooterApi.accept_order_without_order_id(courier_id)

        assert response.status_code == 404

    @allure.title('Если передать неверный id заказа, запрос вернёт ошибку')
    def test_accept_order_with_invalid_order_id_returns_error(self, created_courier):
        _, courier_id = created_courier
        response = ScooterApi.accept_order(999999999, courier_id)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ORDER_NOT_FOUND
