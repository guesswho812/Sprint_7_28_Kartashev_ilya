import requests
import random
import string

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"
TIMEOUT = 10

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def register_new_courier_and_return_login_password():
    login_pass = []
    
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    
    try:
        response = requests.post(f'{BASE_URL}/courier', data=payload, timeout=TIMEOUT)
        
        if response.status_code == 201:
            # Проверяем тело ответа если оно есть
            if response.text and response.text.strip():
                response_data = response.json()
                assert response_data.get("ok") == True, "Тело ответа должно содержать {'ok': true}"
            login_pass.append(login)
            login_pass.append(password)
            login_pass.append(first_name)
    except requests.exceptions.Timeout:
        print("Timeout when creating courier")
    except Exception as e:
        print(f"Error creating courier: {e}")
    
    return login_pass

def login_courier(login, password):
    payload = {
        "login": login,
        "password": password
    }
    
    try:
        response = requests.post(f'{BASE_URL}/courier/login', data=payload, timeout=TIMEOUT)
        return response
    except requests.exceptions.Timeout:
        print("Timeout when logging in courier")
        from requests.models import Response
        timeout_response = Response()
        timeout_response.status_code = 504
        return timeout_response

def delete_courier(courier_id):
    """Удаление курьера по ID"""
    try:
        response = requests.delete(f'{BASE_URL}/courier/{courier_id}', timeout=TIMEOUT)
        return response.status_code == 200
    except requests.exceptions.Timeout:
        print("Timeout when deleting courier")
        return False
    except Exception as e:
        print(f"Error deleting courier: {e}")
        return False