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
