import allure

from api_client import ScooterApi


@allure.epic('Sprint 7')
@allure.feature('Список заказов')
class TestGetOrders:
    @allure.title('В тело ответа возвращается список заказов')
    def test_get_orders_returns_orders_list(self):
        response = ScooterApi.get_orders()

        assert response.status_code == 200
        assert 'orders' in response.json()
        assert isinstance(response.json()['orders'], list)
