import asyncio
from playwright.async_api import async_playwright


import os
from dotenv import load_dotenv

load_dotenv()


USERNAME = os.getenv("MD_USER")
PASSWORD = os.getenv("MD_PASS")

if not USERNAME or not PASSWORD:
    raise ValueError("MD India credentials not loaded")

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        print(" Opening MD India portal...")
        await page.goto("https://mdindiaonline.com/LoginPage.aspx?l=pr")

        # Wait for page to load properly
        await page.wait_for_load_state("networkidle")

        # Wait for username field
        await page.wait_for_selector("#txtUserName", timeout=60000)

        # Enter username
        print(" Entering username...")
        await page.fill("#txtUserName", "xxxxxxxxx")

        # Capture captcha
        print(" Capturing captcha...")
        await page.locator("#imgCaptcha").screenshot(path="captcha.png")

        print(" Open 'captcha.png' and read it")

        # Manual input from user
        captcha_text = input("Enter captcha: ")

        # Enter captcha
        await page.fill("#txtCaptcha", captcha_text)

        # Click login
        await page.click("#btnLogin")

        await page.wait_for_timeout(5000)

        print(" Done")

        # Keep browser open for checking
        # await browser.close()

asyncio.run(run())