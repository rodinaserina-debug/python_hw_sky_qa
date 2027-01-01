from selenium.webdriver.common.by import By


class AuthorizationPage:

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        """
        Конструктор класса AuthorizationPage.
        """
        self.driver = driver

    def input_auth_shop(self, username: str, password: str):
        """
        Вводит логин, пароль и нажимает кнопку входа.
        """
        # Авторизуйтесь как пользователь standard_user.
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()
