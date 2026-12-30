from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainShopPage:

    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")

    # Добавьте в корзину товары:
    # Sauce Labs Backpack.
    # Sauce Labs Bolt T - Shirt.
    # Sauce Labs Onesie.
    def __init__(self, driver):
        """
        Конструктор класса MainShopPage.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.goods = [
            "add-to-cart-sauce-labs-backpack",
            "add-to-cart-sauce-labs-bolt-t-shirt",
            "add-to-cart-sauce-labs-onesie"
        ]

    def add_goods_cart(self):
        """
        Добавляет товары в корзину нажатием на кнопки.
        """
        for good in self.goods:
            self.wait.until(EC.element_to_be_clickable((By.ID, good))).click()

    def go_to_cart(self):
        """
        Нажимает на кнопку перехода в корзину.
        """
        cart = self.wait.until(
            EC.element_to_be_clickable(self.CART_BUTTON))
        cart.click()
