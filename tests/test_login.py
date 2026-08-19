from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_valid_login():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    time.sleep(2)

    assert "inventory.html" in driver.current_url

    driver.quit()


def test_wrong_password_shows_error():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)

    login_page.load()
    login_page.login("standard_user", "wrong_password_123")

    time.sleep(2)

    assert "epic sadface" in login_page.get_error_text().lower() or login_page.get_error_text() != ""

    driver.quit()


def test_empty_username_shows_error():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)

    login_page.load()
    login_page.login("", "secret_sauce")

    time.sleep(2)

    assert login_page.get_error_text() != ""

    driver.quit()


def test_locked_out_user_shows_error():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)

    login_page.load()
    login_page.login("locked_out_user", "secret_sauce")

    time.sleep(2)

    assert "locked out" in login_page.get_error_text().lower()

    driver.quit()


@pytest.mark.parametrize("username", ["standard_user", "performance_glitch_user"])
def test_multiple_valid_users_can_login(username):
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)

    login_page.load()
    login_page.login(username, "secret_sauce")

    time.sleep(3)

    assert "inventory.html" in driver.current_url

    driver.quit()


def test_logout_returns_to_login_page():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    time.sleep(2)

    inventory_page.logout()

    time.sleep(2)

    assert driver.current_url == "https://www.saucedemo.com/"

    driver.quit()