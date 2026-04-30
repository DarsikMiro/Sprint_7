import allure
import pytest
from helpers import create_order
from data import Data


@allure.suite("Тесты создания заказа")
class TestCreateOrder:
    @allure.title("Успешное создание заказа")
    @allure.description("Отправляем запрос на создание заказа и проверяем ответ")
    @pytest.mark.parametrize("color", Data.order_colors)
    def test_create_order(self, color):
        payload = Data.order_data
        payload["color"] = color

        response = create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
