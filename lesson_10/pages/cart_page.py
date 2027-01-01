from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    def __init__(self, driver):
        """
        Конструктор класса CartPage.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def press_checkout(self):
        """
        Нажимает кнопку Checkout.
        """
        checkout_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "checkout")))
        checkout_button.click()
