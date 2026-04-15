from playwright.sync_api import sync_playwright
import time
import os




from dotenv import load_dotenv

load_dotenv()


USERNAME = os.getenv("IHX_USER")
PASSWORD = os.getenv("IHX_PASS")

if not USERNAME or not PASSWORD:
    raise ValueError("IHX credentials not loaded from .env")


DOWNLOAD_PATH = os.path.join(os.getcwd(), "downloads")


def handle_popups(page):
    print(" Handling popups...")

    # Handle common popup buttons
    for text in ["Reject", "Close", "No Thanks", "Cancel", "Got it", "Disconnect"]:
        try:
            page.locator(f"text={text}").first.click(timeout=3000)
            print(f"Popup handled: {text}")
        except:
            pass

    # Handle Ant Design modal
    try:
        if page.locator(".ant-modal-wrap").is_visible():
            print(" Modal detected, closing...")
            page.locator(".ant-modal-close").click(timeout=3000)
            time.sleep(1)
    except:
        pass

    # Force remove blocking overlays
    page.evaluate("""
        document.querySelectorAll('.ant-modal-wrap').forEach(e => e.remove());
        document.querySelectorAll('.ant-modal-mask').forEach(e => e.remove());
    """)


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        print(" Opening IHX portal...")
        page.goto("https://provider.ihx.in/", timeout=60000)

        handle_popups(page)

        print(" Logging in...")

        # Fill credentials
        page.fill('input[type="text"]', USERNAME)
        page.fill('input[type="password"]', PASSWORD)

        # Extra safety
        page.keyboard.press("Escape")
        time.sleep(1)

        # Click login (robust)
        login_btn = page.locator('button[type="submit"]')
        login_btn.wait_for(state="visible", timeout=10000)

        try:
            login_btn.click(timeout=5000)
        except:
            print(" Force clicking login...")
            login_btn.click(force=True)

        # Wait for dashboard
        page.wait_for_load_state("networkidle")
        time.sleep(5)

        print(" Login successful")

        # Click Reconciliation
        try:
            page.locator("text=Reconciliation").click(timeout=15000)
        except:
            print(" Reconciliation not found")
            browser.close()
            return

        print(" Waiting for data to load...")

        #  FIXED WAIT (NO MORE table issue)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(8000)

        print(" Data assumed loaded")

        # Ensure focus
        page.mouse.click(500, 500)
        time.sleep(1)

        keyboard = page.keyboard

        print("⌨ Performing keystrokes...")

        # Wake up focus
        keyboard.press("Tab")
        time.sleep(1)

        # 1 5 Tabs → Ctrl + Enter
        for _ in range(5):
            keyboard.press("Tab")
            time.sleep(0.4)
        keyboard.press("Control+Enter")
        time.sleep(1)

        # 2 2 Tabs → Enter
        for _ in range(2):
            keyboard.press("Tab")
            time.sleep(0.4)
        keyboard.press("Enter")
        time.sleep(1)

        # 3 9 Tabs → Alt + Shift + F10
        for _ in range(9):
            keyboard.press("Tab")
            time.sleep(0.4)
        keyboard.press("Alt+Shift+F10")
        time.sleep(1)

        # 4 2 Tabs → Enter + Enter
        for _ in range(2):
            keyboard.press("Tab")
            time.sleep(0.4)
        keyboard.press("Enter")
        time.sleep(0.5)
        keyboard.press("Enter")
        time.sleep(1)

        # ---------------------------
        # Download Handling
        # ---------------------------
        print("⬇ Waiting for download...")

        os.makedirs(DOWNLOAD_PATH, exist_ok=True)

        with page.expect_download() as download_info:
            # 5 4 Tabs → Enter
            for _ in range(4):
                keyboard.press("Tab")
                time.sleep(0.4)
            keyboard.press("Enter")

        download = download_info.value
        file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
        download.save_as(file_path)

        print(f" Download saved: {file_path}")

        time.sleep(5)
        browser.close()


run()