import pytest
from selenium import webdriver
from lesson_10.pages.calc_page import CalculatorPage
import allure


@pytest.fixture()
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    yield driver
    driver.quit()


@allure.title("Тестирование функциональности калькулятора")
@allure.description("Тест проверяет корректность работы калькулятора")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calc(driver):
    """
    Тест проверяет, что в окне отобразится результат
    15 через 45 секунд.
    """

    with allure.step("Открытие страницы калькулятора"):
        page = CalculatorPage(driver)

    with allure.step("Установка задержки в 45 секунд"):
        page.delay_input_field()

    with allure.step("Нажатие кнопок: 7, +, 8, =."):
        page.calc_button_click()

    with allure.step("Проверка результата"):
        assert page.get_output_result() == "15"
