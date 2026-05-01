import allure
from data import Data
from api import OrderApi


@allure.suite("Тесты получения списка заказов")
class TestListOfOrders:
    @allure.title("Успешное получение списка заказов")
    @allure.description(
        "Отправляем запрос на получение списка заказов и проверяем ответ"
    )
    def test_get_orders_list(self):
        payload = Data.order_data
        OrderApi.create_order(payload)

        response = OrderApi.get_orders_list()

        assert response.status_code == 200
        assert "orders" in response.json()
