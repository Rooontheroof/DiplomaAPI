import requests
import random
import string
import allure

from constants import DELETE_USER_URL, INGREDIENTS_URL, LOGIN_URL, REGISTER_URL

def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_user_data():
    suffix = generate_random_string(8)
    return {
        'email': f'test_{suffix}@example.com',
        'password': generate_random_string(10),
        'name': f'User_{suffix}'
    }


@allure.step('Регистрация пользователя')
def register_user(user_data):
    return requests.post(REGISTER_URL, json=user_data, timeout=10)


@allure.step('Логин пользователя')
def login_user(email, password):
    return requests.post(
        LOGIN_URL,
        json={'email': email, 'password': password},
        timeout=10
    )


@allure.step('Удаление пользователя')
def delete_user(access_token):
    return requests.delete(
        DELETE_USER_URL,
        headers={'Authorization': access_token},
        timeout=10
    )


@allure.step('Получение токена пользователя')
def get_auth_token(user_data):
    response = register_user(user_data)
    assert response.status_code == 200, 'Не удалось зарегистрировать пользователя'

    token = response.json().get('accessToken')
    assert token, 'Токен не получен'

    return token


@allure.step('Получение ингредиентов')
def get_real_ingredients():
    response = requests.get(INGREDIENTS_URL, timeout=10)
    assert response.status_code == 200, 'Не удалось получить ингредиенты'

    ingredients = response.json().get('data', [])
    assert len(ingredients) >= 2, 'Недостаточно ингредиентов'

    return [i['_id'] for i in ingredients[:2]]