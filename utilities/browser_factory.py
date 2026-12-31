from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions

class BrowserFactory:
    @staticmethod
    def get_driver(browser="chrome",headless=False):
        if browser.lower() == "chrome":
            options = Options()
            if headless:
                options.add_argument("--headless=new")
            driver = webdriver.Chrome(options=options)
        elif browser.lower() == "firefox":
            options = FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            driver = webdriver.Firefox(options=options)
        elif browser.lower() == "edge":
            driver = webdriver.Edge()
        else:
            raise Exception("Unsupported Browser")
        driver.maximize_window()
        driver.implicitly_wait(10)
        return driver