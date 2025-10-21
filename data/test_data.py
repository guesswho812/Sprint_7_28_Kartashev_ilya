# Тестовые данные для заказов
ORDER_DATA = {
    "base_order": {
        "firstName": "Ilya",
        "lastName": "Ivanov", 
        "address": "Moscow, Red Square 1",
        "metroStation": 5,
        "phone": "+79991112233",
        "rentTime": 3,
        "deliveryDate": "2025-10-25",
        "comment": "Test order"
    },
    "colors": {
        "black": ["BLACK"],
        "grey": ["GREY"],
        "both": ["BLACK", "GREY"],
        "none": []
    }
}

# Тестовые данные для курьеров
COURIER_DATA = {
    "valid": {
        "login": "test_login_123",
        "password": "test_password_123", 
        "firstName": "Test_Courier"
    },
    "invalid": {
        "without_login": {
            "password": "password123",
            "firstName": "Ilya"
        },
        "without_password": {
            "login": "testlogin123", 
            "firstName": "Ilya"
        }
    }
}