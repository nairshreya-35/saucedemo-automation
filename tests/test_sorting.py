from selenium import webdriver
import time

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_sort_price_low_to_high():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.sort_by("lohi")
    time.sleep(2)

    prices = inventory_page.get_all_prices()
    assert prices == sorted(prices)

    driver.quit()


def test_sort_name_z_to_a():
    driver = webdriver.Firefox()
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.load()
    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)

    inventory_page.sort_by("za")
    time.sleep(2)

    names = inventory_page.get_all_names()
    assert names == sorted(names, reverse=True)

    driver.quit()