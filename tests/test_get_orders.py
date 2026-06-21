import requests
import allure
from constants import BASE_URL


@allure.epic("API Тесты")
@allure.feature("Получение заказов")
class TestGetOrders:

    @allure.title("Получение заказов с авторизацией")
    def test_get_orders_with_auth(self, registered_user):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Отправка GET-запроса на получение заказов"):
            headers = {"Authorization": token}
            response = requests.get(f'{BASE_URL}/api/orders', headers=headers)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert isinstance(response.json()["orders"], list)

    @allure.title("Получение заказов без авторизации")
    def test_get_orders_without_auth(self):
        with allure.step("Отправка GET-запроса на получение заказов без токена"):
            response = requests.get(f'{BASE_URL}/api/orders')

        with allure.step("Проверка кода ответа 401 и тела ответа"):
            assert response.status_code == 401
            assert response.json()["success"] is False
            assert response.json()["message"] == "You should be authorised"
            