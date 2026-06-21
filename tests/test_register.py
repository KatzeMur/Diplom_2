import requests
import allure
from constants import BASE_URL
from utils import generate_random_email


@allure.epic("API Тесты")
@allure.feature("Регистрация пользователя")
class TestUserRegistration:

    @allure.title("Создание уникального пользователя")
    def test_register_new_user(self, user_payload):
        with allure.step("Отправка POST-запроса на регистрацию"):
            response = requests.post(f'{BASE_URL}/api/auth/register', data=user_payload)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == user_payload["email"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_register_existing_user(self, registered_user):
        with allure.step("Повторная отправка POST-запроса на регистрацию с теми же данными"):
            response = requests.post(f'{BASE_URL}/api/auth/register', data=registered_user)

        with allure.step("Проверка кода ответа 403 и тела ответа"):
            assert response.status_code == 403
            assert response.json()["success"] is False
            assert response.json()["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля")
    def test_register_without_required_field(self):
        with allure.step("Генерация уникального email"):
            email = generate_random_email()

        with allure.step("Формирование payload без поля password"):
            payload = {
                "email": email,
                "name": "ТестовТестин"
            }

        with allure.step("Отправка POST-запроса на регистрацию"):
            response = requests.post(f'{BASE_URL}/api/auth/register', data=payload)

        with allure.step("Проверка кода ответа 403 и тела ответа"):
            assert response.status_code == 403
            assert response.json()["success"] is False
            assert response.json()["message"] == "Email, password and name are required fields"
            