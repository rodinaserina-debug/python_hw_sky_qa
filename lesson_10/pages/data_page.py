from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DataPage:
    def __init__(self, driver):
        """
        Конструктор класса DataPage.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.date = {
            "first-name": "Марина",
            "last-name": "Соколова",
            "postal-code": "420065"
        }

    def input_data(self):
        """
        Заполняет форму данными (имя, фамилия, почтовый индекс)
        и нажимает на кнопку Continue.
        """
        for name, value in self.date.items():
            field = self.wait.until(
                EC.presence_of_element_located((By.ID, name)))
            field.clear()
            field.send_keys(value)

        continue_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, "continue")))
        continue_button.click()

    def get_total_cost(self) -> str:
        """
        Возвращает итоговую стоимость заказа (Total).
        """
        total = self.wait.until(EC.visibility_of_element_located(
            (By.CLASS_NAME, "summary_total_label")
        ))
        return total.text
