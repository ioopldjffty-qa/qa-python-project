# conftest.py
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import random
import string
from typing import Dict, Generator
import os


@pytest.fixture
def driver() -> Generator:
    """
    Фикстура создаёт и закрывает веб-драйвер.
    Используем локальный ChromeDriver или автоматическое скачивание.
    """
    options = Options()

    # Если хочешь headless режим (без открытия окна), раскомментируй:
    # options.add_argument('--headless')
    # options.add_argument('--no-sandbox')
    # options.add_argument('--disable-dev-shm-usage')

    # Ищем chromedriver в системной PATH или в текущей директории
    chromedriver_path = os.environ.get('CHROMEDRIVER_PATH')

    if chromedriver_path:
        service = Service(chromedriver_path)
    else:
        # Пробуем использовать системный chromedriver
        service = Service()

    browser = webdriver.Chrome(service=service, options=options)
    browser.maximize_window()

    yield browser

    browser.quit()


@pytest.fixture
def generate_user_data():
    """
    Фикстура генерирует уникальные данные пользователя.
    Возвращает функцию, которая создаёт email и пароль.
    """
    def _generate() -> Dict[str, str]:
        random_string = ''.join(
            random.choices(string.ascii_lowercase + string.digits, k=8)
        )
        email = f"test_{random_string}@example.com"

        password = ''.join(
            random.choices(string.ascii_letters + string.digits, k=10)
        )

        return {
            'email': email,
            'password': password
        }

    return _generate


@pytest.fixture
def registered_user(driver, generate_user_data):
    """
    Фикстура регистрирует нового пользователя и возвращает его данные.
    Это удобно для тестов, где нужна авторизация.
    """
    user_data = generate_user_data()

    # Переходим на страницу регистрации
    driver.get('https://stellarburgers.education-services.ru/register')

    # Заполняем форму
    driver.find_element(
        "xpath", "//label[text()='Имя']/following-sibling::input"
    ).send_keys("Тестовый Пользователь")

    driver.find_element(
        "xpath", "//label[text()='Email']/following-sibling::input"
    ).send_keys(user_data['email'])

    driver.find_element(
        "xpath", "//label[text()='Пароль']/following-sibling::input"
    ).send_keys(user_data['password'])

    driver.find_element(
        "xpath", "//button[text()='Зарегистрироваться']"
    ).click()

    return user_data
