from playwright.sync_api import Page

class LoginPage:

    def __init__(self, page: Page):
        self.page = page

    def open_website(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, password):
        self.page.fill('[data-test="username"]', username)
        self.page.fill('[data-test="password"]', password)
        self.page.click('[data-test="login-button"]')
        