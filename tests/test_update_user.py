import requests
import allure
from constants import BASE_URL
from utils import generate_random_email


@allure.epic("API Тесты")
@allure.feature("Изменение данных пользователя")
class TestUpdateUser:

    @allure.title("Изменение имени пользователя с авторизацией")
    def test_update_user_name_with_auth(self, registered_user):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Формирование payload для обновления имени"):
            update_payload = {
                "name": "UpdatedName"
            }

        with allure.step("Отправка PATCH-запроса на обновление"):
            headers = {"Authorization": token}
            response = requests.patch(f'{BASE_URL}/api/auth/user', data=update_payload, headers=headers)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["name"] == "UpdatedName"

    @allure.title("Изменение email пользователя с авторизацией")
    def test_update_user_email_with_auth(self, registered_user):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Генерация нового email"):
            new_email = generate_random_email()

        with allure.step("Формирование payload для обновления email"):
            update_payload = {
                "email": new_email
            }

        with allure.step("Отправка PATCH-запроса на обновление"):
            headers = {"Authorization": token}
            response = requests.patch(f'{BASE_URL}/api/auth/user', data=update_payload, headers=headers)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == new_email

    @allure.title("Изменение пароля пользователя с авторизацией")
    def test_update_user_password_with_auth(self, registered_user):
        with allure.step("Логин и получение токена"):
            login_payload = {
                "email": registered_user["email"],
                "password": registered_user["password"]
            }
            login_response = requests.post(f'{BASE_URL}/api/auth/login', data=login_payload)
            token = login_response.json().get("accessToken")

        with allure.step("Формирование payload для обновления пароля"):
            update_payload = {
                "password": "newpassword123"
            }

        with allure.step("Отправка PATCH-запроса на обновление"):
            headers = {"Authorization": token}
            response = requests.patch(f'{BASE_URL}/api/auth/user', data=update_payload, headers=headers)

        with allure.step("Проверка кода ответа 200 и тела ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True

    @allure.title("Изменение данных пользователя без авторизации")
    def test_update_user_without_auth(self):
        with allure.step("Формирование payload для обновления"):
            update_payload = {
                "name": "UpdatedName"
            }

        with allure.step("Отправка PATCH-запроса на обновление без токена"):
            response = requests.patch(f'{BASE_URL}/api/auth/user', data=update_payload)

        with allure.step("Проверка кода ответа 401 и тела ответа"):
            assert response.status_code == 401
            assert response.json()["success"] is False
            assert response.json()["message"] == "You should be authorised"
            