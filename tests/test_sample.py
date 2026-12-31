import pytest


@pytest.mark.parametrize(
    "site",
    [
        "https://www.google.com",
        "https://www.wikipedia.org"
    ]
)
def test_sites(driver, site):
    driver.get(site)
    assert driver.title != ""