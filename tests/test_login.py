import requests
import allure
from constants import BASE_URL
from utils import generate_random_email


@allure.epic("API Тесты")
@allure.feature("Логин пользователя")
class TestUserLogin:

    @allure.title("Успешный логин под существующим пользователем")
    def test_login_success(self, registered_user):
        with allure.step("Формирование payload для логина"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }

        with allure.step("Отправка POST-запроса на логин"):
            response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["accessToken"]

    @allure.title("Логин с неверным логином и паролем")
    def test_login_with_incorrect_credentials(self):
        with allure.step("Генерация случайных данных для неверного логина"):
            login_payload = {
                "email": generate_random_email(),
                "password": "wrong_password"
            }

        with allure.step("Отправка POST-запроса на логин"):
            response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)

        with allure.step("Проверка кода ответа 401 и тела ответа"):
            assert response.status_code == 401
            assert response.json()["success"] is False
            assert response.json()["message"] == "email or password are incorrect"
            