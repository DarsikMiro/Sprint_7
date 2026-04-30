from random_data import generate_random_string


class Urls:
    BASE_URL = "https://qa-scooter.education-services.ru/api/v1"


class Data:
    # Для тестов создания курьера
    empty_payload = [
        {
            "password": generate_random_string(10),
            "firstName": generate_random_string(10),
        },
        {"login": generate_random_string(10), "firstName": generate_random_string(10)},
    ]

    # Для тестов логина курьера
    empty_login_payload = [
        {"password": generate_random_string(10)},
        {"login": generate_random_string(10)},
    ]

    # Для тестов создания заказа
    order_data = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2020-06-06",
        "comment": "Saske, come back to Konoha",
    }

    order_colors = [["GREY"], ["BLACK"], ["GREY", "BLACK"], []]
