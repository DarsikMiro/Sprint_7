import requests
import allure
from random_data import generate_random_string
from data import Urls


@allure.step("Генерируем полный набор данных для тестового курьера")
def generate_data_new_courier():
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }
    return payload


@allure.step(
    "Отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response"
)
def create_courier(payload):
    response = requests.post(f"{Urls.BASE_URL}/courier", json=payload)
    return response


@allure.step(
    "Отправляем запрос на регистрацию курьера и возвращаем его данные в переменную payload"
)
def create_courier_payload():
    payload = generate_data_new_courier()
    create_courier(payload)
    return payload


@allure.step(
    "Отправляем запрос на авторизацию курьера и сохраняем ответ в переменную response"
)
def login_courier(payload):
    response = requests.post(f"{Urls.BASE_URL}/courier/login", json=payload)
    return response


@allure.step(
    "Отправляем запрос на создание заказа и сохраняем ответ в переменную response"
)
def create_order(payload):
    response = requests.post(f"{Urls.BASE_URL}/orders", json=payload)
    return response


@allure.step(
    "Отправляем запрос на получение списка заказов и сохраняем ответ в переменную response"
)
def get_orders_list():
    response = requests.get(f"{Urls.BASE_URL}/orders")
    return response
