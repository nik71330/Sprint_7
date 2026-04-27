import allure

from api_client import ScooterApi
from data import Messages


@allure.epic('Sprint 7')
@allure.feature('Удаление курьера')
class TestDeleteCourier:
    @allure.title('Успешный запрос удаления курьера возвращает ok true')
    def test_delete_courier_success_returns_ok_true(self, created_courier):
        _, courier_id = created_courier
        response = ScooterApi.delete_courier(courier_id)

        assert response.status_code == 200
        assert response.json() == {'ok': True}

    @allure.title('Повторное удаление курьера возвращает ошибку')
    def test_delete_already_deleted_courier_returns_error(self, created_courier):
        _, courier_id = created_courier
        ScooterApi.delete_courier(courier_id)
        response = ScooterApi.delete_courier(courier_id)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.COURIER_NOT_FOUND

    @allure.title('Если отправить запрос удаления без id, вернётся ошибка')
    def test_delete_courier_without_id_returns_error(self):
        response = ScooterApi.delete_courier_without_id()

        assert response.status_code == 404

    @allure.title('Если отправить запрос удаления с несуществующим id, вернётся ошибка')
    def test_delete_nonexistent_courier_returns_error(self):
        response = ScooterApi.delete_courier(999999999)

        assert response.status_code == 404
        assert response.json()['message'] == Messages.COURIER_NOT_FOUND
