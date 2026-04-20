# import asyncio
# from playwright.async_api import async_playwright


# import os
# from dotenv import load_dotenv

# load_dotenv()


# USERNAME = os.getenv("MD_USER")
# PASSWORD = os.getenv("MD_PASS")

# if not USERNAME or not PASSWORD:
#     raise ValueError("MD India credentials not loaded")

# async def run():
#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()

#         print(" Opening MD India portal...")
#         await page.goto("https://mdindiaonline.com/LoginPage.aspx?l=pr")

#         # Wait for page to load properly
#         await page.wait_for_load_state("networkidle")

#         # Wait for username field
#         await page.wait_for_selector("#txtUserName", timeout=60000)

#         # Enter username
#         print(" Entering username...")
#         await page.fill("#txtUserName", "xxxxxxxxx")

#         # Capture captcha
#         print(" Capturing captcha...")
#         await page.locator("#imgCaptcha").screenshot(path="captcha.png")

#         print(" Open 'captcha.png' and read it")

#         # Manual input from user
#         captcha_text = input("Enter captcha: ")

#         # Enter captcha
#         await page.fill("#txtCaptcha", captcha_text)

#         # Click login
#         await page.click("#btnLogin")

#         await page.wait_for_timeout(5000)

#         print(" Done")

#         # Keep browser open for checking
#         # await browser.close()

# asyncio.run(run())








import asyncio
from playwright.async_api import async_playwright
import os
from dotenv import load_dotenv

load_dotenv()

USERNAME = os.getenv("MD_USER")

if not USERNAME:
    raise ValueError("❌ MD_USER not found in .env")


async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        print("🔄 Opening MD India portal...")
        await page.goto("https://mdindiaonline.com/LoginPage.aspx?l=pr")

        await page.wait_for_load_state("domcontentloaded")
        await page.wait_for_timeout(5000)

        print("🔍 Locating visible input fields...")

        # 🔥 ONLY visible text inputs
        inputs = page.locator("input[type='text']")

        count = await inputs.count()
        print(f"Found {count} text inputs")

        if count < 2:
            raise Exception("❌ Could not find login fields")

        username_box = inputs.nth(0)
        captcha_box = inputs.nth(1)

        # Fill username
        print("🔐 Entering username...")
        await username_box.fill(USERNAME)

        # Capture captcha
        try:
            await page.locator("img").first.screenshot(path="captcha.png")
            print("📸 Captcha saved")
        except:
            pass

        print("👉 Enter captcha manually (15 sec)...")
        await page.wait_for_timeout(15000)

        print("🚀 Clicking Login...")

        try:
            await page.get_by_role("button", name="Login").click()
        except:
            await page.locator("button:has-text('Login')").click()

        await page.wait_for_timeout(5000)

        print("📊 Navigating to Claims Status...")

        await page.get_by_text("Claims Status", exact=False).click()
        await page.wait_for_timeout(3000)

        print("📄 Selecting Paid Claims Details...")
        await page.get_by_text("Paid Claims Details", exact=False).click()
        await page.wait_for_timeout(5000)

        print("⬇️ Exporting to Excel...")
        await page.get_by_text("Export to Excel", exact=False).click()

        await page.wait_for_timeout(5000)

        print("✅ Done. File should be downloaded.")


asyncio.run(run())