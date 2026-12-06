from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.goods = [
            "//div[text()='Sauce Labs Backpack']",
            "//div[text()='Sauce Labs Bolt T-Shirt']",
            "//div[text()='Sauce Labs Onesie']"
        ]

    def check_cart(self):
        self.wait.until(EC.visibility_of_element_located(By.XPATH, self.goods))

    # Нажмите Checkout.
    def press_checkout(self):
        checkout_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "checkout")))
        checkout_button.click()
