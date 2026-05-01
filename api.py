import requests
import allure
import url


class UserApi:
    @staticmethod
    @allure.step(
        "Отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response"
    )
    def create_courier(payload):
        response = requests.post(f"{url.BASE_URL}/courier", json=payload)
        return response

    @staticmethod
    @allure.step(
        "Отправляем запрос на авторизацию курьера и сохраняем ответ в переменную response"
    )
    def login_courier(payload):
        response = requests.post(f"{url.BASE_URL}/courier/login", json=payload)
        return response

    @staticmethod
    @allure.step("Отправляем запрос на удаление курьера")
    def delete_courier(courier_id):
        response = requests.delete(f"{url.BASE_URL}/courier/{courier_id}")
        return response


class OrderApi:
    @staticmethod
    @allure.step(
        "Отправляем запрос на создание заказа и сохраняем ответ в переменную response"
    )
    def create_order(payload):
        response = requests.post(f"{url.BASE_URL}/orders", json=payload)
        return response

    @staticmethod
    @allure.step(
        "Отправляем запрос на получение списка заказов и сохраняем ответ в переменную response"
    )
    def get_orders_list():
        response = requests.get(f"{url.BASE_URL}/orders")
        return response
