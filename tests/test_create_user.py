import pytest
import allure

from helpers import generate_user_data, register_user, delete_user


@pytest.fixture
def created_user():
    user_data = generate_user_data()
    response = register_user(user_data)

    token = response.json().get('accessToken')

    yield user_data, response, token

    if token:
        delete_user(token)


@allure.suite('Создание пользователя')
class TestCreateUser:

    @allure.title('Создание уникального пользователя возвращает код 200 и success: true')
    def test_create_unique_user_success(self, created_user):
        user_data, response, _ = created_user

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Успешная регистрация возвращает accessToken и refreshToken')
    def test_create_user_returns_tokens(self, created_user):
        _, response, _ = created_user

        body = response.json()
        assert 'accessToken' in body
        assert 'refreshToken' in body

    @allure.title('Успешная регистрация возвращает данные пользователя')
    def test_create_user_returns_user_data(self, created_user):
        user_data, response, _ = created_user

        user = response.json().get('user', {})
        assert user.get('email') == user_data['email']
        assert user.get('name') == user_data['name']

    @allure.title('Нельзя создать пользователя который уже зарегистрирован, код 403')
    def test_create_duplicate_user_returns_403(self):
        user_data = generate_user_data()
        response = register_user(user_data)
        token = response.json().get('accessToken')

        duplicate_response = register_user(user_data)
        assert duplicate_response.status_code == 403

        if token:
            delete_user(token)

    @allure.title('При дублирующей регистрации возвращается сообщение об ошибке')
    def test_create_duplicate_user_returns_error_message(self):
        user_data = generate_user_data()
        response = register_user(user_data)
        token = response.json().get('accessToken')

        duplicate_response = register_user(user_data)
        assert duplicate_response.json().get('message') == 'User already exists'

        if token:
            delete_user(token)

    @allure.title('Создание пользователя без email, код 403')
    def test_create_user_without_email_returns_403(self):
        user_data = generate_user_data()
        del user_data['email']

        response = register_user(user_data)
        assert response.status_code == 403

    @allure.title('Создание пользователя без password, код 403')
    def test_create_user_without_password_returns_403(self):
        user_data = generate_user_data()
        del user_data['password']

        response = register_user(user_data)
        assert response.status_code == 403

    @allure.title('Создание пользователя без name, код 403')
    def test_create_user_without_name_returns_403(self):
        user_data = generate_user_data()
        del user_data['name']

        response = register_user(user_data)
        assert response.status_code == 403

    @allure.title('При отсутствии обязательного поля возвращается сообщение об ошибке')
    def test_create_user_missing_field_returns_error_message(self):
        user_data = generate_user_data()
        del user_data['email']

        response = register_user(user_data)
        assert response.json().get('message') == 'Email, password and name are required fields'