from playwright.sync_api import Page

class ProductPage:

    def __init__(self, page: Page):
        self.page = page

    def sort_low_to_high(self):
        self.page.select_option('[data-test="product-sort-container"]', "lohi")

    def add_product(self, product):
        self.page.click(f'[data-test="add-to-cart-{product}"]')

    def open_cart(self):
        self.page.click('[data-test="shopping-cart-link"]')