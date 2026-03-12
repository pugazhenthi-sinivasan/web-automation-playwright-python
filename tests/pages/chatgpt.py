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

    page.goto("https://chat.openai.com")

    input("Login manually then press Enter...")

    page.wait_for_selector('textarea[placeholder="Ask anything"]')

    for q in questions:

        page.click('textarea[placeholder="Ask anything"]')

        page.fill('textarea[placeholder="Ask anything"]', q)

        page.keyboard.press("Enter")

        print("Question sent:", q)

        time.sleep(12)

    browser.close()

# from playwright.sync_api import sync_playwright
# import time

# questions = [
#     "What is Playwright?",
#     "Explain Selenium vs Playwright",
#     "What is API testing?"
# ]

# with sync_playwright() as p:

#     browser = p.chromium.launch(headless=False)
#     page = browser.new_page()

#     # Open ChatGPT
#     page.goto("https://chat.openai.com")

#     input("Login manually then press Enter...")

#     # Wait for chat box
#     page.wait_for_selector("textarea")

#     for q in questions:

#         print("\nQuestion:", q)

#         # Type question
#         page.fill("textarea", q)
#         page.keyboard.press("Enter")

#         # Wait for response to generate
#         page.wait_for_timeout(10000)

#         # Get latest answer
#         answers = page.locator("div.markdown").all_inner_texts()

#         if answers:
#             print("Answer:", answers[-1])

#         print("-" * 50)

#     browser.close()