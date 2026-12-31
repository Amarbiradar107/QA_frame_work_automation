import pytest
from utilities.browser_factory import BrowserFactory
from utilities.config_manager import ConfigManager

@pytest.fixture
def driver(request):
    """
    Creates a browser instance before each test
    and closes it after the test completes.
    """
    environment = request.config.getoption("--env")

    config = ConfigManager(environment)
    browser = request.config.getoption("--browser")

    if browser is None:
        browser = config.browser

    driver = BrowserFactory.get_driver(browser,headless=True)

    yield driver

    driver.quit()


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to execute tests"
    )
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Execution environment"
    )


import pytest

from utilities.screenshot import ScreenshotUtility


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Capture screenshot only when test fails
    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            ScreenshotUtility.capture_screenshot(
                driver=driver,
                test_name=item.nodeid
            )

def pytest_sessionstart(session):
    print("\n========== Test Execution Started ==========\n")


def pytest_sessionfinish(session, exitstatus):
    print("\n========== Test Execution Finished ==========\n")