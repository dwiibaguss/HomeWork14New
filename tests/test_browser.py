
from config.settings import BASE_URL
from selenium.webdriver.support.ui import WebDriverWait


def test_open_qa_practice(browser):

    # Open website
    browser.get(BASE_URL)

    # Wait until website is loaded
    WebDriverWait(browser, 10).until(
        lambda driver: driver.execute_script(
            "return document.readyState"
        ) == "complete"
    )

    # Get actual URL
    actual_url = browser.current_url

    # Get actual page title
    actual_title = browser.title

    # Print browser information
    print("URL:", actual_url)
    print("TITLE:", actual_title)

    # Assertion
    assert "qa-practice.com" in actual_url
    assert actual_title.strip() != ""
