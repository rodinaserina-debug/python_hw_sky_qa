import pytest
from selenium import webdriver
from lesson_07.pages.auth_page import AuthorizationPage
from lesson_07.pages.main_page import MainShopPage
from lesson_07.pages.cart_page import CartPage
from lesson_07.pages.data_page import DataPage


@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


def test_shop(driver):
    page = AuthorizationPage(driver)
    page.input_auth_shop("standard_user", "secret_sauce")
    add = MainShopPage(driver)
    add.add_goods_cart()
    add.go_to_cart()
    checkout = CartPage(driver)
    checkout.press_checkout()
    data = DataPage(driver)
    data.input_data()
    data.get_total_cost()

    # Проверьте, что итоговая сумма равна $58.29.
    assert data.get_total_cost() == "Total: $58.29"
