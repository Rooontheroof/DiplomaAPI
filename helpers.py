import requests
import random
import string

BASE_URL = 'https://stellarburgers.education-services.ru'

REGISTER_URL = f'{BASE_URL}/api/auth/register'
LOGIN_URL = f'{BASE_URL}/api/auth/login'
DELETE_USER_URL = f'{BASE_URL}/api/auth/user'
ORDERS_URL = f'{BASE_URL}/api/orders'
INGREDIENTS_URL = f'{BASE_URL}/api/ingredients'

VALID_INGREDIENTS = [
    '60d3b41abdacab0026a733c6',
    '609646e4dc916e00276b2870'
]

INVALID_INGREDIENT = 'invalidhash000000000000000'


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_user_data():
    suffix = generate_random_string(8)
    return {
        'email': f'test_{suffix}@example.com',
        'password': generate_random_string(10),
        'name': f'User_{suffix}'
    }


def register_user(user_data):
    return requests.post(REGISTER_URL, json=user_data)


def login_user(email, password):
    return requests.post(LOGIN_URL, json={'email': email, 'password': password})


def delete_user(access_token):
    requests.delete(DELETE_USER_URL, headers={'Authorization': access_token})


def get_auth_token(user_data):
    response = register_user(user_data)
    if response.status_code == 200:
        return response.json().get('accessToken')
    return None
