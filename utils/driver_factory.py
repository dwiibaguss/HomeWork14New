
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import (
    BROWSER,
    HEADLESS,
    IMPLICIT_WAIT,
    PAGE_LOAD_TIMEOUT
)


def create_driver():

    browser = BROWSER.lower()

    if browser == "chrome":

        options = Options()

        # Browser configuration
        if HEADLESS:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1440,900")
        else:
            options.add_argument("--start-maximized")

        # Create Chrome WebDriver
        driver = webdriver.Chrome(
            options=options
        )

    else:

        raise ValueError(
            f"Browser '{browser}' is not supported"
        )

    # Global browser configuration
    driver.implicitly_wait(IMPLICIT_WAIT)

    driver.set_page_load_timeout(
        PAGE_LOAD_TIMEOUT
    )

    return driver
