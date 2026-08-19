from selenium import webdriver
import time

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_full_purchase_flow():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.add_backpack_to_cart()
    assert inventory_page.get_cart_count() == "1"

    inventory_page.go_to_cart()
    time.sleep(2)

    checkout_page.go_to_checkout()
    time.sleep(2)

    checkout_page.fill_info("Shreya", "Test", "10115")
    checkout_page.continue_to_overview()
    time.sleep(2)

    checkout_page.finish_order()
    time.sleep(2)

    assert "Thank you" in checkout_page.get_confirmation_text()

    driver.quit()


def test_add_multiple_items_to_cart():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.add_backpack_to_cart()
    driver.find_element(*inventory_page.ADD_BIKE_LIGHT).click()
    driver.find_element(*inventory_page.ADD_TSHIRT).click()

    assert inventory_page.get_cart_count() == "3"

    driver.quit()


def test_checkout_requires_first_name():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    time.sleep(2)

    checkout_page.go_to_checkout()
    time.sleep(2)

    checkout_page.fill_info("", "Test", "10115")
    checkout_page.continue_to_overview()
    time.sleep(2)

    assert "first name is required" in checkout_page.get_error_text().lower()

    driver.quit()


def test_checkout_requires_last_name():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    time.sleep(2)

    checkout_page.go_to_checkout()
    time.sleep(2)

    checkout_page.fill_info("Shreya", "", "10115")
    checkout_page.continue_to_overview()
    time.sleep(2)

    assert "last name is required" in checkout_page.get_error_text().lower()

    driver.quit()


def test_checkout_requires_zip_code():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.add_backpack_to_cart()
    inventory_page.go_to_cart()
    time.sleep(2)

    checkout_page.go_to_checkout()
    time.sleep(2)

    checkout_page.fill_info("Shreya", "Test", "")
    checkout_page.continue_to_overview()
    time.sleep(2)

    assert "postal code is required" in checkout_page.get_error_text().lower()

    driver.quit()