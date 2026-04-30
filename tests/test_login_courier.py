import allure
import pytest
from helpers import create_courier_payload, login_courier
from data import Data
from random_data import generate_random_string


@allure.suite("Тесты логина курьера")
class TestLoginCourier:
    @allure.title("Успешная авторизация курьера")
    @allure.description(
        "Создаем курьера и отправляем запрос на авторизацию, проверяем, что логин успешен"
    )
    def test_courier_login(self):
        payload = create_courier_payload()
        login_payload = {"login": payload["login"], "password": payload["password"]}

        response = login_courier(login_payload)

        assert response.status_code == 200
        assert "id" in response.json()

    @allure.title("Проверка ошибки при авторизации без обязательного поля")
    @allure.description("Отправляем запрос на авторизацию без обязательного поля")
    @pytest.mark.parametrize("empty_payload", Data.empty_login_payload)
    # Тест "авторизация без пароля" падает с 504 ошибкой
    def test_courier_login_without_login_or_password(self, empty_payload):
        response = login_courier(empty_payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Проверка ошибки при авторизации с неверными учетными данными")
    @allure.description(
        "Отправляем запрос на авторизацию с неверным логином или паролем"
    )
    @pytest.mark.parametrize("invalid_field", ["login", "password"])
    def test_courier_login_invalid_credentials(self, invalid_field):
        payload = create_courier_payload()
        login_payload = {"login": payload["login"], "password": payload["password"]}
        login_payload[invalid_field] = generate_random_string(10)

        response = login_courier(login_payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"
