import random
import string

def generate_random_string(length=10):
    """Создаёт случайную строку из латинских букв."""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def generate_courier_data():
    """Создаёт уникальные данные нового курьера."""
    return {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }