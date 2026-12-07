from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:

    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    OUTPUT_RESULT = (By.CLASS_NAME, "screen")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 60)
        self.buttons = [
            "//span[text()='7']",
            "//span[text()='+']",
            "//span[text()='8']",
            "//span[text()='=']",
        ]

    def delay_input_field(self):
        field_input = self.wait.until(EC.presence_of_element_located(
            self.DELAY_INPUT
        ))
        field_input.clear()
        field_input.send_keys("45")

    def calc_button_click(self):
        for button in self.buttons:
            element = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, button)
            ))
            element.click()

    def get_output_result(self):
        self.wait.until(
            EC.text_to_be_present_in_element(self.OUTPUT_RESULT, "15"))
        result = self.wait.until(
            EC.presence_of_element_located(self.OUTPUT_RESULT))
        return result.text
