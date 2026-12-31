import pytest


@pytest.mark.smoke
def test_open_google(driver):

    # driver = BrowserFactory.get_driver(browser="edge")

    driver.get("https://www.google.com")

    print(driver.title)

    driver.quit()

@pytest.mark.regression
def test_search(driver):
    pass

@pytest.mark.sanity
def test_logout(driver):
    pass