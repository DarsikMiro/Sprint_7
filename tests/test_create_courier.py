import allure
import pytest
from helpers import generate_data_new_courier, create_courier, create_courier_payload
from random_data import generate_random_string
from data import Data


@allure.suite("Тесты на создание курьера")
class TestCreateCourier:
    @allure.title("Проверка успешного создания курьера")
    @allure.description(
        "Отправляем запрос на регистрацию и проверяем статус и содержимое ответа"
    )
    def test_create_courier(self):
        payload = generate_data_new_courier()
        response = create_courier(payload)

        assert response.status_code == 201
        assert response.json()["ok"] is True

    @allure.title("Проверка ошибки при создании курьера без обязательного поля")
    @allure.description(
        "Отправляем запрос на регистрацию без логина или пароля и проверяем статус и содержимое ответа"
    )
    @pytest.mark.parametrize("payload", Data.empty_payload)
    def test_create_courier_without_login_or_password(self, payload):
        response = create_courier(payload)
        assert response.status_code == 400
        assert (
            response.json()["message"]
            == "Недостаточно данных для создания учетной записи"
        )

    @allure.title("Проверка ошибки при создании курьера с уже существующим логином")
    @allure.description(
        "Отправляем запрос на регистрацию с логином, который существует в системе, и проверяем статус и содержимое ответа"
    )
    # Ожидаемый ответ по документации "Этот логин уже используется", фактический ответ "Этот логин уже используется. Попробуйте другой."
    def test_create_duplicated_courier(self):
        precreated_courier = create_courier_payload()

        duplicate_payload = {
            "login": precreated_courier["login"],
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        }

        response = create_courier(duplicate_payload)

        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется"
