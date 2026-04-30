import allure
from helpers import create_order, get_orders_list
from data import Data


@allure.suite("Тесты получения списка заказов")
class TestListOfOrders:
    @allure.title("Успешное получение списка заказов")
    @allure.description(
        "Отправляем запрос на получение списка заказов и проверяем ответ"
    )
    def test_get_orders_list(self):
        payload = Data.order_data
        create_order(payload)

        response = get_orders_list()

        assert response.status_code == 200
        assert "orders" in response.json()
