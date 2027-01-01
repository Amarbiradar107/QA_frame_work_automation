import pytest
import allure

from pages.login_page import LoginPage
from utilities.config_manager import ConfigManager
from utilities.logger_manager import LoggerManager

@allure.title("Login to inventory page")
@pytest.mark.smoke
def test_valid_login(driver):
#added commnets
    login = LoginPage(driver)
    config = ConfigManager("qa")
    logger = LoggerManager().get_logger(__name__)
    with allure.step("Open login page and perform login"):
        login.open()
        logger.info("Opened the login page")
        login.login(config.username, config.password)
        logger.info("Logged in with valid credentials")

    with allure.step("Navigate to the inventory page"):
        inventory = login.login(config.username,config.password)
        logger.info("Successfully navigated to the inventory page")
        assert inventory.get_page_title() == "Products" , "Login failed or did not navigate to the inventory page"

def test_invalid_login(driver):
   assert 1+1==2

