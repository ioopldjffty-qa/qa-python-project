import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class TestLogin:
    """
    Тесты для страницы входа в личный кабинет
    """

    def test_login_success(self, driver, registered_user):
        """
        Проверяем успешный вход с валидными данными
        """
        # 1. Переходим на страницу входа
        driver.get('https://stellarburgers.education-services.ru/login')
        print("✓ Открыта страница входа")

        # 2. Заполняем поле Email
        email_input = driver.find_element(
            By.XPATH, "//label[text()='Email']/following-sibling::input"
        )
        email_input.send_keys(registered_user['email'])
        print(f"✓ Введён email: {registered_user['email']}")

        # 3. Заполняем поле Пароль
        password_input = driver.find_element(
            By.XPATH, "//label[text()='Пароль']/following-sibling::input"
        )
        password_input.send_keys(registered_user['password'])
        print("✓ Введён пароль")

        # 4. Нажимаем кнопку "Войти"
        login_button = driver.find_element(
            By.XPATH, "//button[text()='Войти']"
        )
        login_button.click()
        print("✓ Нажата кнопка 'Войти'")

        # 5. Проверяем, что URL изменился (перешли с /login)
        WebDriverWait(driver, 10).until(
            EC.url_changes('https://stellarburgers.education-services.ru/login')
        )
        print(f"✓ URL после входа: {driver.current_url}")

        # 6. Проверяем, что видим кнопку "Оформить заказ" (это главная страница)
        order_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
            )
        )
        assert order_button.is_displayed(), "Кнопка 'Оформить заказ' не отображается"
        print("✓ Кнопка 'Оформить заказ' найдена")

        # 7. Проверяем, что видим ссылку "Личный кабинет"
        personal_account = driver.find_element(
            By.XPATH, "//a[contains(@href, '/account')]"
        )
        assert personal_account.is_displayed(), "Ссылка на личный кабинет не найдена"
        print("✓ Ссылка на личный кабинет найдена")

        print("\n🎉 Тест успешного входа пройден!")

    def test_login_wrong_password(self, driver, registered_user):
        """
        Проверяем вход с неправильным паролем
        """
        # 1. Переходим на страницу входа
        driver.get('https://stellarburgers.education-services.ru/login')
        print("✓ Открыта страница входа")

        # 2. Вводим правильный email
        email_input = driver.find_element(
            By.XPATH, "//label[text()='Email']/following-sibling::input"
        )
        email_input.send_keys(registered_user['email'])
        print(f"✓ Введён email: {registered_user['email']}")

        # 3. Вводим неправильный пароль
        password_input = driver.find_element(
            By.XPATH, "//label[text()='Пароль']/following-sibling::input"
        )
        password_input.send_keys("wrong_password_123")
        print("✓ Введён неправильный пароль")

        # 4. Нажимаем кнопку "Войти"
        login_button = driver.find_element(
            By.XPATH, "//button[text()='Войти']"
        )
        login_button.click()
        print("✓ Нажата кнопка 'Войти'")

        # 5. Ждём некоторое время, чтобы страница обработала запрос
        time.sleep(2)

        # 6. Проверяем, что мы остались на странице входа (URL не изменился)
        assert '/login' in driver.current_url, "Должны остаться на странице входа"
        print(f"✓ Остались на странице входа: {driver.current_url}")

        # 7. Проверяем, что кнопка "Оформить заказ" НЕ появилась (вход не произошёл)
        order_buttons = driver.find_elements(
            By.XPATH, "//button[contains(text(), 'Оформить заказ')]"
        )
        assert len(order_buttons) == 0, "Вход с неверным паролем не должен быть успешным"
        print("✓ Кнопка 'Оформить заказ' не отображается — вход отклонён")

        # 8. Дополнительно: можно попробовать найти сообщение об ошибке (необязательно)
        try:
            error_element = driver.find_element(
                By.XPATH, "//*[contains(text(), 'Некорректный') or contains(text(), 'неверный')]"
            )
            if error_element.is_displayed():
                print(f"✓ Найдено сообщение об ошибке: {error_element.text}")
        except:
            print("⚠️ Сообщение об ошибке не найдено, но вход не удался")

        print("\n🎉 Тест с неправильным паролем пройден!")

    def test_login_from_registration_page(self, driver, registered_user):
        """
        Проверяем переход на страницу входа со страницы регистрации
        """
        # 1. Переходим на страницу регистрации
        driver.get('https://stellarburgers.education-services.ru/register')
        print("✓ Открыта страница регистрации")

        # 2. Ищем ссылку "Войти" на странице регистрации
        login_link = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(text(), 'Войти')]")
            )
        )
        login_link.click()
        print("✓ Нажата ссылка 'Войти'")

        # 3. Ждём загрузки страницы входа
        WebDriverWait(driver, 10).until(
            EC.url_contains('/login')
        )
        print(f"✓ URL после перехода: {driver.current_url}")

        # 4. Проверяем, что форма входа загрузилась
        login_button = driver.find_element(
            By.XPATH, "//button[text()='Войти']"
        )
        assert login_button.is_displayed(), "Кнопка 'Войти' не найдена на странице входа"
        print("✓ Кнопка 'Войти' найдена на странице входа")

        # 5. Заполняем форму и входим
        email_input = driver.find_element(
            By.XPATH, "//label[text()='Email']/following-sibling::input"
        )
        email_input.send_keys(registered_user['email'])
        print(f"✓ Введён email: {registered_user['email']}")

        password_input = driver.find_element(
            By.XPATH, "//label[text()='Пароль']/following-sibling::input"
        )
        password_input.send_keys(registered_user['password'])
        print("✓ Введён пароль")

        driver.find_element(
            By.XPATH, "//button[text()='Войти']"
        ).click()
        print("✓ Нажата кнопка 'Войти'")

        # 6. Проверяем, что URL изменился
        WebDriverWait(driver, 10).until(
            EC.url_changes('https://stellarburgers.education-services.ru/login')
        )
        print(f"✓ URL после входа: {driver.current_url}")

        # 7. Проверяем, что вошли успешно
        order_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[contains(text(), 'Оформить заказ')]")
            )
        )
        assert order_button.is_displayed(), "Не удалось войти после перехода со страницы регистрации"
        print("✓ Успешно вошли на главную страницу")

        print("\n🎉 Тест перехода со страницы регистрации пройден!")
