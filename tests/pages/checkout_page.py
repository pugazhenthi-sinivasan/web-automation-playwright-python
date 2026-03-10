from playwright.sync_api import Page

class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page

    def checkout(self):
        self.page.click('[data-test="checkout"]')

    def fill_details(self, first, last, postal):
        self.page.fill('[data-test="firstName"]', first)
        self.page.fill('[data-test="lastName"]', last)
        self.page.fill('[data-test="postalCode"]', postal)
        self.page.click('[data-test="continue"]')

    def finish_order(self):
        self.page.click('[data-test="finish"]')