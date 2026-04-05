import allure
import requests

from constants import LOGIN_URL
from helpers import (
    login_user, delete_user
)


@allure.suite('Логин пользователя')
class TestLoginUser:

    @allure.title('Вход под существующим пользователем,код 200 и success: true')
    def test_login_existing_user_success(self, registered_user):
        reg_response, user_data, token = registered_user

        response = login_user(user_data['email'], user_data['password'])
        assert response.status_code == 200
        assert response.json()['success'] is True

        delete_user(token)

    @allure.title('Успешный логин возвращает accessToken и refreshToken')
    def test_login_returns_tokens(self, registered_user):
        reg_response, user_data, token = registered_user

        response = login_user(user_data['email'], user_data['password'])
        body = response.json()
        assert 'accessToken' in body
        assert 'refreshToken' in body

        delete_user(token)

    @allure.title('Успешный логин возвращает данные пользователя')
    def test_login_returns_user_data(self, registered_user):
        reg_response, user_data, token = registered_user

        response = login_user(user_data['email'], user_data['password'])
        user = response.json().get('user', {})
        assert user.get('email') == user_data['email']
        assert user.get('name') == user_data['name']

        delete_user(token)

    @allure.title('Вход с неверным паролем,код 401')
    def test_login_wrong_password_returns_401(self, registered_user):
        reg_response, user_data, token = registered_user

        response = login_user(user_data['email'], 'wrongpassword')
        assert response.status_code == 401

        delete_user(token)

    @allure.title('Вход с неверным email, код 401')
    def test_login_wrong_email_returns_401(self):
        response = login_user('nonexistent@example.com', 'somepassword')
        assert response.status_code == 401

    @allure.title('При неверных данных возвращается сообщение об ошибке')
    def test_login_wrong_credentials_returns_error_message(self):
        response = login_user('nonexistent@example.com', 'somepassword')
        assert response.json().get('message') == 'email or password are incorrect'

    @allure.title('Вход без email, код 401')
    def test_login_without_email_returns_401(self):
        response = requests.post(LOGIN_URL, json={'password': 'somepassword'})
        assert response.status_code == 401

    @allure.title('Вход без password, код 401')
    def test_login_without_password_returns_401(self):
        response = requests.post(LOGIN_URL, json={'email': 'some@example.com'})
        assert response.status_code == 401
