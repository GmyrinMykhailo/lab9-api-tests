from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# Настройка браузера
def setup_browser():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver


# Тест 1: Валидный логин
def test_valid_login():
    driver = setup_browser()
    print("\n Тест 1: Проверка валидного входа")

    driver.get("https://practicetestautomation.com/practice-test-login/")
    print(" Открыта страница логина")

    # Находим элементы
    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    submit_btn = driver.find_element(By.ID, "submit")

    # Вводим правильные данные
    username.send_keys("student")
    password.send_keys("Password123")
    submit_btn.click()
    print(" Попытка входа с валидными данными...")

    time.sleep(2)

    # Проверяем наличие элемента "Log out"
    logout_button = driver.find_element(By.XPATH, "//a[text()='Log out']")
    assert logout_button.is_displayed(), " Элемент 'Log out' не найден — вход не выполнен"
    print(" Успешный вход выполнен. Кнопка 'Log out' найдена!")

    driver.quit()
    print(" Браузер закрыт без ошибок.")


# Тест 2: Невалидный логин 
def test_invalid_login():
    driver = setup_browser()
    print("\n Тест 2: Проверка невалидного входа")

    driver.get("https://practicetestautomation.com/practice-test-login/")
    print(" Открыта страница логина")

    # Находим элементы
    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    submit_btn = driver.find_element(By.ID, "submit")

    # Вводим неправильные данные
    username.send_keys("wrong_user")
    password.send_keys("wrong_pass")
    submit_btn.click()
    print(" Попытка входа с неверными данными...")

    time.sleep(2)

    # Проверяем наличие сообщения об ошибке
    error_msg = driver.find_element(By.ID, "error")
    assert "Your username is invalid!" in error_msg.text, " Ожидаемое сообщение об ошибке не найдено!"
    print(" Сообщение об ошибке отображается корректно:", error_msg.text)

    driver.quit()
    print(" Браузер закрыт без ошибок.")


#  Запуск тестов 
if __name__ == "__main__":
    test_valid_login()
    test_invalid_login()
