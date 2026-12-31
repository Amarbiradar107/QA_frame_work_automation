
import pytest


@pytest.mark.regression
def test_saucedemo(driver):
    driver.get("https://www.saucedemo.com")
    assert "Swag Labs" in driver.title



# driver = BrowserFactory.get_driver()
#
# driver.get("https://www.saucedemo.com")
#
# driver.find_element(By.ID, "user-name").send_keys("standard_user")
#
# driver.find_element(By.ID, "password").send_keys("secret_sauce")
#
# driver.find_element(By.ID, "login-button").click()
#
# driver.quit()