import pytest
import allure

from helpers import generate_user_data, register_user, delete_user


@pytest.fixture
def registered_user():
    with allure.step('Создание пользователя'):
        user_data = generate_user_data()
        response = register_user(user_data)
        token = response.json().get('accessToken')

    yield response, user_data, token

    with allure.step('Удаление пользователя'):
        delete_user(token)


@pytest.fixture
def cleanup_user():
    tokens = []

    def register_for_cleanup(response):
        token = response.json().get('accessToken')
        if token:
            tokens.append(token)

    yield register_for_cleanup

    for token in tokens:
        delete_user(token)
