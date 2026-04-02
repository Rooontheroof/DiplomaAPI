import pytest
import allure

from helpers import generate_user_data, register_user, delete_user


@pytest.fixture
def auth_user():
    with allure.step('Создание пользователя'):
        user_data = generate_user_data()
        response = register_user(user_data)

        assert response.status_code == 200, 'Не удалось создать пользователя'

        token = response.json().get('accessToken')
        assert token, 'Токен не получен'

    yield token

    with allure.step('Удаление пользователя'):
        delete_user(token)