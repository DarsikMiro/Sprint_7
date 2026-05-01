import allure
import pytest
from data import Data
from api import OrderApi


@allure.suite("Тесты создания заказа")
class TestCreateOrder:
    @allure.title("Успешное создание заказа")
    @allure.description("Отправляем запрос на создание заказа и проверяем ответ")
    @pytest.mark.parametrize("color", Data.order_colors)
    def test_create_order(self, color):
        payload = Data.order_data
        payload["color"] = color

        response = OrderApi.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()
