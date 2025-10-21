import pytest
import requests
import allure

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

@allure.feature("Order API")
class TestOrderCreation:
    
    @allure.title("Создание заказа с разными цветами")
    @allure.description("Параметризованный тест создания заказа с разными вариантами цветов")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"], 
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors(self, color):
        with allure.step("Подготавливаем данные заказа"):
            payload = {
                "firstName": "Ilya",
                "lastName": "Ivanov",
                "address": "Moscow, Red Square 1",
                "metroStation": 5,
                "phone": "+79991112233",
                "rentTime": 3,
                "deliveryDate": "2025-10-25",
                "comment": "Test order",
                "color": color
            }
        
        with allure.step("Создаем заказ"):
            response = requests.post(f'{BASE_URL}/orders', json=payload)
            assert response.status_code == 201
            assert "track" in response.json()

    @allure.title("Получение списка заказов")
    def test_get_orders_list(self):
        with allure.step("Запрашиваем список заказов"):
            response = requests.get(f'{BASE_URL}/orders')
            assert response.status_code == 200
            assert "orders" in response.json()
            assert isinstance(response.json()["orders"], list)