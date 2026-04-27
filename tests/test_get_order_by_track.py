import allure

from api_client import ScooterApi
from data import Messages


@allure.epic('Sprint 7')
@allure.feature('Получить заказ по его номеру')
class TestGetOrderByTrack:
    @allure.title('Успешный запрос возвращает объект с заказом')
    def test_get_order_by_track_success_returns_order_object(self, created_order_track):
        response = ScooterApi.get_order_by_track(created_order_track)

        assert response.status_code == 200
        assert 'order' in response.json()
        assert isinstance(response.json()['order'], dict)

    @allure.title('Запрос без номера заказа возвращает ошибку')
    def test_get_order_without_track_returns_error(self):
        response = ScooterApi.get_order_by_track()

        assert response.status_code == 400
        assert response.json()['message'] == Messages.NOT_ENOUGH_DATA_FOR_SEARCH

    @allure.title('Запрос с несуществующим заказом возвращает ошибку')
    def test_get_order_with_nonexistent_track_returns_error(self):
        response = ScooterApi.get_order_by_track(999999999)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.ORDER_BY_TRACK_NOT_FOUND
