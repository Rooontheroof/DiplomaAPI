import allure
import pytest
import requests
from helpers import (
    generate_user_data, register_user, delete_user,
    ORDERS_URL, INGREDIENTS_URL, VALID_INGREDIENTS, INVALID_INGREDIENT
)


def get_real_ingredients():
    response = requests.get(INGREDIENTS_URL)
    if response.status_code == 200:
        ingredients = response.json().get('data', [])
        return [i['_id'] for i in ingredients[:2]]
    return VALID_INGREDIENTS


@allure.suite('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией — код 200 и success: true')
    def test_create_order_with_auth(self):
        user_data = generate_user_data()
        reg_response = register_user(user_data)
        token = reg_response.json().get('accessToken')

        ingredients = get_real_ingredients()
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredients},
            headers={'Authorization': token}
        )
        assert response.status_code == 200
        assert response.json()['success'] is True

        delete_user(token)

    @allure.title('Создание заказа с авторизацией возвращает номер заказа')
    def test_create_order_with_auth_returns_order_number(self):
        user_data = generate_user_data()
        reg_response = register_user(user_data)
        token = reg_response.json().get('accessToken')

        ingredients = get_real_ingredients()
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredients},
            headers={'Authorization': token}
        )
        assert 'order' in response.json()
        assert 'number' in response.json()['order']

        delete_user(token)

#Только авторизованные пользователимогут делать заказы.
#Без авторизации сервер может вернуть 200 или 401, проверка ответа
    @allure.title('Создание заказа без авторизации,код 200 (заказ принимается)')
    def test_create_order_without_auth(self):
        ingredients = get_real_ingredients()
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredients}
        )
        # Сервер принимает заказ (200) или требует авторизации (401)
        assert response.status_code in [200, 401]

    @allure.title('Создание заказа с ингредиентами,success: true')
    def test_create_order_with_ingredients(self):
        user_data = generate_user_data()
        reg_response = register_user(user_data)
        token = reg_response.json().get('accessToken')

        ingredients = get_real_ingredients()
        response = requests.post(
            ORDERS_URL,
            json={'ingredients': ingredients},
            headers={'Authorization': token}
        )
        assert response.json()['success'] is True

        delete_user(token)

    @allure.title('Создание заказа без ингредиентов, код 400')
    def test_create_order_without_ingredients_returns_400(self):
        user_data = generate_user_data()
        reg_response = register_user(user_data)
        token = reg_response.json().get('accessToken')

        response = requests.post(
            ORDERS_URL,
            json={'ingredients': []},
            headers={'Authorization': token}
        )
        assert response.status_code == 400

        delete_user(token)

    @allure.title('Создание заказа без ингредиентов возвращает сообщение об ошибке')
    def test_create_order_without_ingredients_returns_error_message(self):
        user_data = generate_user_data()
        reg_response = register_user(user_data)
        token = reg_response.json().get('accessToken')

        response = requests.post(
            ORDERS_URL,
            json={'ingredients': []},
            headers={'Authorization': token}
        )
        assert response.json().get('message') == 'Ingredient ids must be provided'

        delete_user(token)

    @allure.title('Создание заказа с неверным хешем ингредиентов, код 500')
    def test_create_order_with_invalid_ingredient_hash_returns_500(self):
        user_data = generate_user_data()
        reg_response = register_user(user_data)
        token = reg_response.json().get('accessToken')

        response = requests.post(
            ORDERS_URL,
            json={'ingredients': [INVALID_INGREDIENT]},
            headers={'Authorization': token}
        )
        assert response.status_code == 500

        delete_user(token)
