from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DataPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.date = {
            "first-name": "Марина",
            "last-name": "Соколова",
            "postal-code": "420065"
        }

    # Заполните форму своими данными:
    # имя,
    # фамилия,
    # почтовый индекс.
    def input_data(self):
        for name, value in self.date.items():
            field = self.wait.until(
                EC.presence_of_element_located((By.ID, name)))
            field.clear()
            field.send_keys(value)

        # Нажмите кнопку Continue.
        continue_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue")))
        continue_button.click()

    # Прочитайте со страницы итоговую стоимость(Total).
    def get_total_cost(self):
        total = self.wait.until(EC.visibility_of_element_located(
            (By.CLASS_NAME, "summary_total_label")
        ))
        return total.text
