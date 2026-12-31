from pages.inventory_page import InventoryPage

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.config_reader import ConfigReader
from utilities.config_manager import ConfigManager

class LoginPage(BasePage):

    config = ConfigManager()

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    url = config.base_url
    def open(self):
        self.driver.get(self.url)

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

        return InventoryPage(self.driver)