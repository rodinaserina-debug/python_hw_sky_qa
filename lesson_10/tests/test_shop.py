import pytest
from selenium import webdriver
from lesson_10.pages.auth_page import AuthorizationPage
from lesson_10.pages.main_page import MainShopPage
from lesson_10.pages.cart_page import CartPage
from lesson_10.pages.data_page import DataPage
import allure


@pytest.fixture()
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


@allure.title("Тестирование функциональности интернет-магазина")
@allure.description("Тест проверяет корректность работы интернет-магазина")
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop(driver):
    """
    Тест проверяет работу интернет-магазина.
    """
    with allure.step("Открытие страницы авторизации интернет-магазина"):
        page = AuthorizationPage(driver)

    with allure.step("Ввод логина, пароля и нажатия кнопки входа"):
        page.input_auth_shop("standard_user", "secret_sauce")

    with allure.step("Открытие страницы с товаром"):
        add = MainShopPage(driver)

    with allure.step("Добавление товаров в корзину"):
        add.add_goods_cart()

    with allure.step("Нажатие кнопки для перехода в корзину"):
        add.go_to_cart()

    with allure.step("Открытие страницы корзины"):
        checkout = CartPage(driver)

    with allure.step("Нажатие кнопки Checkout"):
        checkout.press_checkout()

    with allure.step("Открытие страницы с полями для заполнения данных"):
        data = DataPage(driver)

    with allure.step("Заполнение полей данными и нажатие на кнопку Continue"):
        data.input_data()

    with allure.step("Получение на странице итоговой стоимости (Total)"):
        data.get_total_cost()

    with allure.step("Проверка итоговой суммы"):
        # Проверьте, что итоговая сумма равна $58.29.
        assert data.get_total_cost() == "Total: $58.29"
