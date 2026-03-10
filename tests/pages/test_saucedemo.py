from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.checkout_page import CheckoutPage


def test_saucedemo():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        login = LoginPage(page)
        product = ProductPage(page)
        checkout = CheckoutPage(page)

        login.open_website()
        login.login("standard_user", "secret_sauce") 

        page.wait_for_timeout(3000)

        product.sort_low_to_high()
        product.add_product("sauce-labs-backpack")
        product.open_cart()

        page.wait_for_timeout(3000)

        checkout.checkout()
        checkout.fill_details("Ram", "Kumar", "600001")
        page.wait_for_timeout(3000)
        checkout.finish_order()

        browser.close()