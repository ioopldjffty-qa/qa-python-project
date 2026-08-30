# test_registration.py
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class TestRegistration:
    """Тесты для страницы регистрации"""

    def test_registration_success(self, driver, generate_user_data):
        """
        Тест: Успешная регистрация нового пользователя.
        Проверяем, что после регистрации происходит переход на страницу входа.
        """
        user_data = generate_user_data()

        # Переходим на страницу регистрации
        driver.get('https://stellarburgers.education-services.ru/register')

        # Заполняем форму регистрации
        driver.find_element(
            By.XPATH, "//label[text()='Имя']/following-sibling::input"
        ).send_keys("Тестовый Пользователь")

        driver.find_element(
            By.XPATH, "//label[text()='Email']/following-sibling::input"
        ).send_keys(user_data['email'])

        driver.find_element(
            By.XPATH, "//label[text()='Пароль']/following-sibling::input"
        ).send_keys(user_data['password'])

        # Нажимаем кнопку "Зарегистрироваться"
        driver.find_element(
            By.XPATH, "//button[text()='Зарегистрироваться']"
        ).click()

        # Ждём перехода на страницу входа (появление заголовка "Вход")
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[text()='Вход']")
            )
        )

        # Проверяем, что мы на странице входа
        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'

    def test_registration_short_password(self, driver):
        """
        Тест: Регистрация с паролем короче 6 символов.
        Ожидаем ошибку "Некорректный пароль".
        """
        # Переходим на страницу регистрации
        driver.get('https://stellarburgers.education-services.ru/register')

        # Заполняем форму с коротким паролем
        driver.find_element(
            By.XPATH, "//label[text()='Имя']/following-sibling::input"
        ).send_keys("Тестовый Пользователь")

        driver.find_element(
            By.XPATH, "//label[text()='Email']/following-sibling::input"
        ).send_keys("test_short@example.com")

        driver.find_element(
            By.XPATH, "//label[text()='Пароль']/following-sibling::input"
        ).send_keys("123")

        # Нажимаем кнопку "Зарегистрироваться"
        driver.find_element(
            By.XPATH, "//button[text()='Зарегистрироваться']"
        ).click()

        # Ждём появления ошибки
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")
            )
        )

        # Проверяем, что ошибка видна
        error_element = driver.find_element(
            By.XPATH, "//p[contains(text(),'Некорректный пароль')]"
        )
        assert error_element.is_displayed()

    def test_login_from_registration(self, driver):
        """
        Тест: Переход на страницу входа через ссылку "Войти" на странице регистрации.
        """
        driver.get('https://stellarburgers.education-services.ru/register')

        # Кликаем на ссылку "Войти"
        driver.find_element(
            By.XPATH, "//a[text()='Войти']"
        ).click()

        # Ждём страницу входа
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h2[text()='Вход']")
            )
        )

        assert driver.current_url == 'https://stellarburgers.education-services.ru/login'
