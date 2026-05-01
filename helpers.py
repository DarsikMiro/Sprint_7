import allure
import random
import string
from api import UserApi


@allure.step("Генерируем полный набор данных для тестового курьера")
def generate_data_new_courier():
    payload = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }
    return payload


@allure.step(
    "Отправляем запрос на регистрацию курьера и возвращаем его данные в переменную payload"
)
def create_courier_payload():
    payload = generate_data_new_courier()
    UserApi.create_courier(payload)
    return payload


@allure.step("Генерируем случайную строку заданной длины")
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = "".join(random.choice(letters) for i in range(length))
    return random_string


@allure.step("Удаляем данные о курьере")
def delete_courier(payload):
    courier_id = UserApi.login_courier(payload).json().get("id")
    UserApi.delete_courier(courier_id)
