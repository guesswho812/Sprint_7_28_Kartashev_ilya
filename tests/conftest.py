import pytest
import requests
from helpers.courier_helper import register_new_courier_and_return_login_password

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

@pytest.fixture
def create_courier():
    """Фикстура для создания курьера перед тестом"""
    courier_data = register_new_courier_and_return_login_password()
    return courier_data

@pytest.fixture
def login_courier(create_courier):
    """Фикстура для авторизации курьера"""
    login = create_courier[0]
    password = create_courier[1]
    
    payload = {
        "login": login,
        "password": password
    }
    
    response = requests.post(f'{BASE_URL}/courier/login', data=payload)
    return response.json()["id"]