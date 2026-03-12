from playwright.sync_api import sync_playwright
import time

questions = [
    "What is Playwright?",
    "Explain Selenium vs Playwright",
    "Write Python automation example",
    "What is API testing?"
]

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    # Open ChatGPT
    page.goto("https://chat.openai.com")

    input("Login manually then press Enter...")

    # Wait for message box
    page.wait_for_selector('textarea[placeholder="Ask anything"]')

    for q in questions:

        # Click the input box
        page.click('textarea[placeholder="Ask anything"]')

        # Type question
        page.fill('textarea[placeholder="Ask anything"]', q)

        # Send message
        page.keyboard.press("Enter")

        print("Question sent:", q)

        time.sleep(12)

    browser.close()