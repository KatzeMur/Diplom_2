import uuid


def generate_random_email():
    return f"test_{uuid.uuid4()}@yandex.ru"


def generate_register_payload():
    return {
        "email": generate_random_email(),
        "password": "password",
        "name": "TestUser"
    }
