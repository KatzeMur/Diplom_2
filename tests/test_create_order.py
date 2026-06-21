import requests
import allure
from constants import BASE_URL


@allure.epic("API Тесты")
@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_auth(self, registered_user, ingredient_ids):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Формирование payload с ингредиентами"):
            order_payload = {
                "ingredients": ingredient_ids
            }

        with allure.step("Отправка POST-запроса на создание заказа"):
            headers = {"Authorization": token}
            response = requests.post(f'{BASE_URL}/api/orders', json=order_payload, headers=headers)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["name"]

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, registered_user):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Формирование payload с пустым списком ингредиентов"):
            order_payload = {
                "ingredients": []
            }

        with allure.step("Отправка POST-запроса на создание заказа"):
            headers = {"Authorization": token}
            response = requests.post(f'{BASE_URL}/api/orders', json=order_payload, headers=headers)

        with allure.step("Проверка кода ответа 400 и тела ответа"):
            assert response.status_code == 400
            assert response.json()["success"] is False
            assert response.json()["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, ingredient_ids):
        with allure.step("Формирование payload с ингредиентами"):
            order_payload = {
                "ingredients": ingredient_ids
            }

        with allure.step("Отправка POST-запроса на создание заказа без токена"):
            response = requests.post(f'{BASE_URL}/api/orders', json=order_payload)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["name"]

    @allure.title("Создание заказа с невалидным хешем ингредиента")
    def test_create_order_with_invalid_hash(self, registered_user):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Формирование payload с невалидным хешем"):
            order_payload = {
                "ingredients": ["invalid_hash_123"]
            }

        with allure.step("Отправка POST-запроса на создание заказа"):
            headers = {"Authorization": token}
            response = requests.post(f'{BASE_URL}/api/orders', json=order_payload, headers=headers)

        with allure.step("Проверка кода ответа 500"):
            assert response.status_code == 500
            