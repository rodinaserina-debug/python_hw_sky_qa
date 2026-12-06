import pytest
from selenium import webdriver
from lesson_07.pages.calc_page import CalculatorPage


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    yield driver
    driver.quit()


def test_calc(driver):
    page = CalculatorPage(driver)
    page.delay_input_field()
    page.calc_button_click()
    page.get_output_result()

    assert page.get_output_result() == "15"
