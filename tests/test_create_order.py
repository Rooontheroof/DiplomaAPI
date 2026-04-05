import allure
import requests
from constants import INVALID_INGREDIENT, ORDERS_URL
from helpers import get_real_ingredients


@allure.suite('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией — код 200 и success: true')
    def test_create_order_with_auth(self, registered_user):
        _, _, token = registered_user
        ingredients = get_real_ingredients()

        with allure.step('Создание заказа с авторизацией'):
            response = requests.post(
                ORDERS_URL,
                json={'ingredients': ingredients},
                headers={'Authorization': token},
                timeout=10
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа с авторизацией возвращает номер заказа')
    def test_create_order_returns_order_number(self, registered_user):
        _, _, token = registered_user
        ingredients = get_real_ingredients()

        with allure.step('Создание заказа с авторизацией'):
            response = requests.post(
                ORDERS_URL,
                json={'ingredients': ingredients},
                headers={'Authorization': token},
                timeout=10
            )

        body = response.json()
        assert 'order' in body
        assert 'number' in body['order']

    @allure.title('Создание заказа без авторизации — код 200 и success: true')
    def test_create_order_without_auth(self):
        ingredients = get_real_ingredients()

        with allure.step('Создание заказа без авторизации'):
            response = requests.post(
                ORDERS_URL,
                json={'ingredients': ingredients},
                timeout=10
            )

        assert response.status_code == 200
        assert response.json()['success'] is True

    @allure.title('Создание заказа без ингредиентов — код 400')
    def test_create_order_without_ingredients_returns_400(self, registered_user):
        _, _, token = registered_user

        with allure.step('Создание заказа без ингредиентов'):
            response = requests.post(
                ORDERS_URL,
                json={'ingredients': []},
                headers={'Authorization': token},
                timeout=10
            )

        assert response.status_code == 400

    @allure.title('Создание заказа без ингредиентов — текст ошибки')
    def test_create_order_without_ingredients_returns_error_message(self, registered_user):
        _, _, token = registered_user

        with allure.step('Создание заказа без ингредиентов'):
            response = requests.post(
                ORDERS_URL,
                json={'ingredients': []},
                headers={'Authorization': token},
                timeout=10
            )

        assert response.json()['message'] == 'Ingredient ids must be provided'

    @allure.title('Создание заказа с неверным ингредиентом — код 500')
    def test_create_order_with_invalid_ingredient_hash_returns_500(self, registered_user):
        _, _, token = registered_user

        with allure.step('Создание заказа с невалидным ингредиентом'):
            response = requests.post(
                ORDERS_URL,
                json={'ingredients': [INVALID_INGREDIENT]},
                headers={'Authorization': token},
                timeout=10
            )

        assert response.status_code == 500
