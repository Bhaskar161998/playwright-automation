# from playwright.sync_api import sync_playwright
# import os

# DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

# USERNAME = "50000151"
# PASSWORD = "Kh@12345"


# def handle_popups(page):
#     try:
#         print("🧹 Handling popups...")

#         try:
#             page.locator("text=Close").click(timeout=5000)
#         except:
#             pass

#         try:
#             page.locator("text=Continue as Existing").click(timeout=5000)
#         except:
#             pass

#     except:
#         print("⚠️ Popup handling skipped")


# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context(accept_downloads=True)
#     page = context.new_page()

#     print("🔄 Opening Religare portal...")

#     # ✅ REPLACE WITH REAL URL
#     page.goto("https://healthconnect.careinsurance.com", timeout=60000)

#     page.wait_for_load_state("networkidle")

#     # LOGIN
#     print("🔐 Entering credentials...")
#     page.fill("input[type='text']", USERNAME)
#     page.fill("input[type='password']", PASSWORD)

#     print("➡️ Clicking Login...")
#     try:
#         page.locator("button:has-text('Login')").click()
#     except:
#         page.locator("text=Login").click(force=True)

#     # POPUPS
#     page.wait_for_timeout(5000)
#     handle_popups(page)

#     # NAVIGATION
#     print("📂 Payment Status...")
#     page.locator("text=Payment Status").click()

#     page.wait_for_timeout(2000)

#     print("➡️ Selecting Paid...")
#     try:
#         page.locator("text=Paid").click()
#     except:
#         page.locator("select").select_option(label="Paid")

#     # DOWNLOAD
#     print("⬇️ Exporting Excel...")
#     with page.expect_download() as download_info:
#         page.locator("text=Export").click()

#     download = download_info.value
#     file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
#     download.save_as(file_path)

#     print(f"✅ File downloaded to: {file_path}")

#     browser.close()











from playwright.sync_api import sync_playwright
import os


from dotenv import load_dotenv

load_dotenv()
# =========================
# CONFIG
# =========================
DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")
USERNAME = os.getenv("RELIGARE_USER")
PASSWORD = os.getenv("RELIGARE_PASS")


if not USERNAME or not PASSWORD:
    raise ValueError("Religare credentials not loaded")

RELIGARE_URL = "https://healthconnect.careinsurance.com/Providers/ProviderHome"


# =========================
# POPUP + OVERLAY FIX
# =========================
def handle_popup(page):
    print(" Handling popup + overlay...")

    try:
        # Wait for popup
        page.wait_for_selector(".modal", timeout=5000)

        # Try clicking Close
        try:
            page.locator(".modal button:has-text('Close')").click(timeout=3000)
            print("✅ Clicked Close button")
        except:
            print("⚠️ Close button click failed")

        # 🔥 FORCE REMOVE overlay (CRITICAL FIX)
        page.evaluate("""
            document.querySelectorAll('.modal, .modal-backdrop')
                .forEach(el => el.remove());
        """)

        print("✅ Overlay removed completely")

    except:
        print("⚠️ No popup found")


# =========================
# MAIN SCRIPT
# =========================
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()

    print("🔄 Opening Religare portal...")
    page.goto(RELIGARE_URL, timeout=60000)
    page.wait_for_load_state("networkidle")

    # =========================
    # LOGIN
    # =========================
    print("🔐 Entering credentials...")

    page.locator("input[type='text']").first.fill(USERNAME)

    password_field = page.locator("input[type='password']").first
    password_field.fill(PASSWORD)

    print("➡️ Submitting login...")
    password_field.press("Enter")

    # =========================
    # HANDLE POPUP
    # =========================
    page.wait_for_timeout(5000)
    handle_popup(page)

    # =========================
    # NAVIGATION
    # =========================
    print("📂 Navigating to Payment Status...")

    try:
        page.locator("text=Payment Status").click(timeout=5000)
    except:
        print("⚠️ Payment Status may already be open")

    page.wait_for_timeout(3000)

    # =========================
    # SELECT PAID
    # =========================
    print("➡️ Selecting Paid...")

    try:
        page.locator("text=Paid").click(timeout=5000)
    except:
        try:
            page.locator("select").select_option(label="Paid")
        except:
            print("⚠️ Paid filter not found")

    page.wait_for_timeout(3000)

    # =========================
    # DOWNLOAD EXCEL
    # =========================
    print("⬇️ Downloading Excel...")

    # 🔥 ENSURE NO OVERLAY BEFORE CLICK
    handle_popup(page)

    with page.expect_download() as download_info:

        export_btn = page.locator("#btnGenerateRE")

        export_btn.wait_for(timeout=10000)

        try:
            export_btn.click()
        except:
            export_btn.click(force=True)

    download = download_info.value

    file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
    download.save_as(file_path)

    print(f"✅ File downloaded to: {file_path}")

    browser.close()