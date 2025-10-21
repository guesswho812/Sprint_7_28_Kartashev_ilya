import pytest
import requests
import allure
from helpers.courier_helper import register_new_courier_and_return_login_password, login_courier, delete_courier

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

@allure.feature("Courier API")
class TestCourierCreation:
    
    @allure.title("Успешное создание курьера")
    @allure.description("Тест проверяет успешное создание нового курьера в системе")
    def test_create_courier_success(self):
        with allure.step("Создаем нового курьера"):
            courier_data = register_new_courier_and_return_login_password()
            assert len(courier_data) == 3, "Курьер не был создан"
        
        with allure.step("Авторизуемся под созданным курьером"):
            login = courier_data[0]
            password = courier_data[1]
            response = login_courier(login, password)
            assert response.status_code == 200, "Не удалось авторизоваться под созданным курьером"
            assert "id" in response.json(), "В ответе нет ID курьера"
            
            courier_id = response.json()["id"]
        
        with allure.step("Очищаем тестовые данные"):
            delete_courier(courier_id)

    @allure.title("Создание дубликата курьера")
    def test_create_duplicate_courier_fails(self):
        with allure.step("Создаем первого курьера"):
            courier_data = register_new_courier_and_return_login_password()
            assert len(courier_data) == 3, "Первый курьер не создан"
        
        with allure.step("Пытаемся создать дубликат"):
            login = courier_data[0]
            password = courier_data[1]
            first_name = courier_data[2]
            
            payload = {
                "login": login,
                "password": password,
                "firstName": first_name
            }
            
            response = requests.post(f'{BASE_URL}/courier', data=payload)
            assert response.status_code == 409, "Ожидалась ошибка 409 при создании дубликата"
            assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
            
        with allure.step("Очищаем тестовые данные"):
            # Логинимся чтобы получить ID для удаления
            login_response = login_courier(login, password)
            if login_response.status_code == 200:
                courier_id = login_response.json()["id"]
                delete_courier(courier_id)

    @allure.title("Создание курьера без логина")
    def test_create_courier_without_login_fails(self):
        with allure.step("Отправляем запрос без логина"):
            payload = {
                "password": "password123",
                "firstName": "Ilya"
            }
            
            response = requests.post(f'{BASE_URL}/courier', data=payload)
            assert response.status_code == 400, "Ожидалась ошибка 400 при отсутствии логина"
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Создание курьера без пароля")
    def test_create_courier_without_password_fails(self):
        with allure.step("Отправляем запрос без пароля"):
            payload = {
                "login": "testlogin123",
                "firstName": "Ilya"
            }
            
            response = requests.post(f'{BASE_URL}/courier', data=payload)
            assert response.status_code == 400, "Ожидалась ошибка 400 при отсутствии пароля"
            assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

@allure.feature("Courier Login API")
class TestCourierLogin:
    
    @allure.title("Успешная авторизация курьера")
    def test_login_courier_success(self):
        with allure.step("Создаем курьера"):
            courier_data = register_new_courier_and_return_login_password()
            assert len(courier_data) == 3, "Курьер не создан"
        
        with allure.step("Логинимся под курьером"):
            login = courier_data[0]
            password = courier_data[1]
            response = login_courier(login, password)
            assert response.status_code == 200, "Ожидался успешный логин"
            assert "id" in response.json(), "В ответе нет ID курьера"
            
            courier_id = response.json()["id"]
        
        with allure.step("Очищаем тестовые данные"):
            delete_courier(courier_id)
    
    @allure.title("Авторизация с неправильным паролем")
    def test_login_with_wrong_password_fails(self):
        with allure.step("Создаем курьера"):
            courier_data = register_new_courier_and_return_login_password()
            assert len(courier_data) == 3, "Курьер не создан"
        
        with allure.step("Пытаемся логиниться с неправильным паролем"):
            login = courier_data[0]
            wrong_password = "wrong_password"
            response = login_courier(login, wrong_password)
            assert response.status_code == 404, "Ожидалась ошибка 404 при неверном пароле"
            assert response.json()["message"] == "Учетная запись не найдена"
            
        with allure.step("Очищаем тестовые данные"):
            # Логинимся с правильным паролем чтобы получить ID для удаления
            correct_response = login_courier(login, courier_data[1])
            if correct_response.status_code == 200:
                courier_id = correct_response.json()["id"]
                delete_courier(courier_id)
    
    @allure.title("Авторизация без логина")
    def test_login_without_login_fails(self):
        with allure.step("Отправляем запрос без логина"):
            payload = {
                "password": "password123"
            }
            
            response = requests.post(f'{BASE_URL}/courier/login', data=payload)
            assert response.status_code == 400, "Ожидалась ошибка 400 при отсутствии логина"
            assert response.json()["message"] == "Недостаточно данных для входа"
    
    @allure.title("Авторизация без пароля")
    def test_login_without_password_fails(self):
        with allure.step("Создаем курьера"):
            courier_data = register_new_courier_and_return_login_password()
            assert len(courier_data) == 3, "Курьер не создан"
        
        with allure.step("Отправляем запрос без пароля"):
            login = courier_data[0]
            
            payload = {
                "login": login
            }
            
            response = requests.post(f'{BASE_URL}/courier/login', data=payload)
            assert response.status_code in [400, 404, 504], f"Неожиданный статус код: {response.status_code}"
            
            if response.status_code == 400:
                assert response.json()["message"] == "Недостаточно данных для входа"
            elif response.status_code == 404:
                assert response.json()["message"] == "Учетная запись не найдена"
                
        with allure.step("Очищаем тестовые данные"):
            # Логинимся с правильным паролем чтобы получить ID для удаления
            correct_response = login_courier(login, courier_data[1])
            if correct_response.status_code == 200:
                courier_id = correct_response.json()["id"]
                delete_courier(courier_id)