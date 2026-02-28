from utils.driver_setup import get_driver
from pages.login_page import LoginPage


def test_invalid_login():
    driver = get_driver()
    login = LoginPage(driver)

    login.open("https://example.com/login")
    login.login("wrong", "wrong")

    assert "error" in driver.page_source
    driver.quit()
