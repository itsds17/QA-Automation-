from utils.driver_setup import get_driver
from pages.login_page import LoginPage


def test_valid_login():
    driver = get_driver()
    login = LoginPage(driver)

    login.open("https://example.com/login")
    login.login("testuser", "testpassword")

    assert "dashboard" in driver.current_url
    driver.quit()
