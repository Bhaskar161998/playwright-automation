# from playwright.sync_api import sync_playwright
# import time

# URL = "https://provider.ihx.in/"

# USERNAME = "accounts@kokilabenhospitals.com"
# PASSWORD = "Kokila@231465"


# # =========================
# # ⚡ COOKIE HANDLER
# # =========================
# def close_cookie_fast(page):
#     print("⚡ Closing cookie...")

#     try:
#         page.locator("button[aria-label='close'], .close, text=×").click(timeout=2000)
#         print("✅ Cookie closed")
#         return
#     except:
#         pass

#     try:
#         page.locator("text=Accept").click(timeout=2000)
#         print("✅ Cookie accepted")
#         return
#     except:
#         pass

#     try:
#         page.locator("text=Reject").click(timeout=2000)
#         print("✅ Cookie rejected")
#         return
#     except:
#         pass

#     page.evaluate("""
#         document.querySelectorAll('[class*=cookie], [id*=cookie]')
#             .forEach(el => el.remove());
#     """)
#     print("✅ Cookie force removed")


# # =========================
# # 🔐 LOGIN (FIXED)
# # =========================
# def login(page):
#     print("🔐 Logging in...")

#     page.wait_for_selector("input[placeholder='Username']", timeout=10000)
#     page.fill("input[placeholder='Username']", USERNAME)

#     page.wait_for_selector("input[placeholder='Password']", timeout=10000)
#     page.fill("input[placeholder='Password']", PASSWORD)

#     # 🔥 REMOVE BLOCKING MODAL (MAIN FIX)
#     try:
#         page.wait_for_selector(".ant-modal-wrap", timeout=3000)
#         page.evaluate("""
#             document.querySelectorAll('.ant-modal-wrap, .ant-modal-mask')
#                 .forEach(el => el.remove());
#         """)
#         print("✅ Modal removed")
#     except:
#         print("⚡ No modal found")

#     page.wait_for_timeout(1000)

#     # 🔥 CLICK LOGIN SAFELY
#     login_btn = page.locator("button.login-btn")

#     try:
#         login_btn.click(timeout=5000)
#         print("✅ Login clicked (normal)")
#     except:
#         login_btn.click(force=True)
#         print("⚡ Login clicked (force)")

#     # 🔥 WAIT FOR DASHBOARD (CRITICAL)
#     try:
#         page.wait_for_selector("text=Total Claims", timeout=20000)
#         print("✅ Dashboard loaded")
#     except:
#         print("❌ Login failed")
#         page.screenshot(path="login_error.png")
#         raise Exception("Login failed")


# # =========================
# # 📂 OPEN RECONCILIATION
# # =========================
# def open_reconciliation(page, context):
#     print("📂 Opening Reconciliation...")

#     page.wait_for_selector("role=tab[name='Reconciliation']", timeout=15000)

#     try:
#         with context.expect_page(timeout=5000) as new_page_info:
#             page.get_by_role("tab", name="Reconciliation").click()

#         recon_page = new_page_info.value
#         recon_page.wait_for_load_state()
#         print("✅ Opened in new tab")

#     except:
#         page.get_by_role("tab", name="Reconciliation").click()
#         recon_page = page
#         print("⚠️ Opened in same tab")

#     recon_page.wait_for_timeout(2000)
#     return recon_page


# # =========================
# # 📤 EXPORT FLOW (UNCHANGED)
# # =========================
# def export_data(recon_page):
#     print("➡️ Clicking More Options (...)")

#     try:
#         recon_page.locator("text=...").click(timeout=5000)
#     except:
#         recon_page.mouse.click(1200, 200)

#     recon_page.wait_for_timeout(1000)

#     print("➡️ Clicking Export...")
#     recon_page.locator("text=Export").click()
#     recon_page.wait_for_timeout(2000)

#     print("⌨️ Performing keyboard steps...")

#     recon_page.mouse.click(500, 300)

#     for _ in range(5):
#         recon_page.keyboard.press("Tab")
#     recon_page.keyboard.press("Enter")

#     for _ in range(2):
#         recon_page.keyboard.press("Tab")
#     recon_page.keyboard.press("Enter")

#     for _ in range(9):
#         recon_page.keyboard.press("Tab")

#     recon_page.keyboard.press("Alt+Shift+F10")

#     for _ in range(2):
#         recon_page.keyboard.press("Tab")
#     recon_page.keyboard.press("Enter")
#     recon_page.keyboard.press("Enter")

#     for _ in range(4):
#         recon_page.keyboard.press("Tab")
#     recon_page.keyboard.press("Enter")

#     print("✅ Export completed")


# # =========================
# # 🧠 MAIN SCRIPT
# # =========================
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()

#     print("🔄 Opening IHX portal...")
#     page.goto(URL, timeout=60000)

#     page.wait_for_load_state("domcontentloaded")

#     # Close cookie
#     close_cookie_fast(page)

#     # Login
#     login(page)

#     # Open reconciliation
#     recon_page = open_reconciliation(page, context)

#     # Export
#     export_data(recon_page)

#     time.sleep(10)
#     browser.close()






























# from playwright.sync_api import sync_playwright
# import time

# URL = "https://provider.ihx.in/"
# RECON_URL = "https://provider.ihx.in/reconciliation/recon-tat-report"

# USERNAME = "accounts@kokilabenhospitals.com"
# PASSWORD = "Kokila@231465"


# # =========================
# # ⚡ COOKIE HANDLER
# # =========================
# def close_cookie_fast(page):
#     try:
#         page.locator("button[aria-label='close'], .close, text=×").click(timeout=2000)
#         return
#     except:
#         pass

#     try:
#         page.locator("text=Accept").click(timeout=2000)
#         return
#     except:
#         pass

#     try:
#         page.locator("text=Reject").click(timeout=2000)
#         return
#     except:
#         pass

#     page.evaluate("""
#         document.querySelectorAll('[class*=cookie], [id*=cookie], .modal, .overlay')
#             .forEach(el => el.remove());
#     """)


# # =========================
# # 🔐 LOGIN
# # =========================
# def login(page):
#     print("🔐 Logging in...")

#     page.fill("input[placeholder='Username']", USERNAME)
#     page.fill("input[placeholder='Password']", PASSWORD)

#     # Remove blocking modal
#     try:
#         page.wait_for_selector(".ant-modal-wrap", timeout=3000)
#         page.evaluate("""
#             document.querySelectorAll('.ant-modal-wrap, .ant-modal-mask')
#                 .forEach(el => el.remove());
#         """)
#         print("✅ Modal removed")
#     except:
#         pass

#     page.wait_for_timeout(500)

#     btn = page.locator("button.login-btn")

#     try:
#         btn.click(timeout=5000)
#     except:
#         btn.click(force=True)

#     print("✅ Login clicked")

#     page.wait_for_load_state("networkidle")
#     page.wait_for_timeout(3000)

#     print("✅ Dashboard loaded")


# # =========================
# # 📂 OPEN RECONCILIATION (DIRECT URL FIX)
# # =========================
# def open_reconciliation(page):
#     print("📂 Opening Reconciliation report...")

#     page.goto(RECON_URL, timeout=60000)
#     page.wait_for_load_state("networkidle")

#     close_cookie_fast(page)

#     try:
#         page.wait_for_selector("text=Filter By Payor", timeout=30000)
#         print("✅ Reconciliation page loaded")
#     except:
#         print("⚠️ Page load fallback wait")
#         page.wait_for_timeout(5000)

#     return page


# # =========================
# # ⌨️ EXACT KEYBOARD FUNCTION
# # =========================
# def perform_export_keyboard_steps(page):
#     print("⌨️ Running exact keyboard sequence...")

#     # 🔥 IMPORTANT: focus inside grid
#     page.mouse.click(900, 500)
#     page.wait_for_timeout(800)

#     def press(key, delay=250):
#         page.keyboard.press(key)
#         page.wait_for_timeout(delay)

#     # 1️⃣ 5 Tabs → Ctrl + Enter
#     for _ in range(5):
#         press("Tab")

#     page.keyboard.down("Control")
#     page.keyboard.press("Enter")
#     page.keyboard.up("Control")
#     page.wait_for_timeout(500)

#     # 2️⃣ 2 Tabs → Enter
#     for _ in range(2):
#         press("Tab")
#     press("Enter")

#     # 3️⃣ 9 Tabs → Alt + Shift + F10
#     for _ in range(9):
#         press("Tab")

#     page.keyboard.down("Alt")
#     page.keyboard.down("Shift")
#     page.keyboard.press("F10")
#     page.keyboard.up("Shift")
#     page.keyboard.up("Alt")
#     page.wait_for_timeout(700)

#     # 4️⃣ 2 Tabs → Enter → Enter
#     for _ in range(2):
#         press("Tab")
#     press("Enter")
#     press("Enter")

#     # 5️⃣ 4 Tabs → Enter
#     for _ in range(4):
#         press("Tab")
#     press("Enter")

#     print("✅ Keyboard sequence completed")


# # =========================
# # 🧠 MAIN
# # =========================
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()

#     print("🔄 Opening IHX portal...")
#     page.goto(URL, timeout=60000)

#     page.wait_for_load_state("domcontentloaded")

#     close_cookie_fast(page)
#     login(page)

#     recon_page = open_reconciliation(page)

#     # 🔥 Ensure page is stable before keyboard
#     recon_page.wait_for_timeout(3000)

#     perform_export_keyboard_steps(recon_page)

#     time.sleep(10)
#     browser.close()





















from playwright.sync_api import sync_playwright
import time
import os

URL = "https://provider.ihx.in/"
RECON_URL = "https://provider.ihx.in/reconciliation/recon-tat-report"

USERNAME = "accounts@kokilabenhospitals.com"
PASSWORD = "Kokila@231465"

DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")


# =========================
# ⚡ COOKIE HANDLER
# =========================
def close_cookie_fast(page):
    try:
        page.locator("button[aria-label='close'], .close, text=×").click(timeout=2000)
        return
    except:
        pass

    try:
        page.locator("text=Accept").click(timeout=2000)
        return
    except:
        pass

    try:
        page.locator("text=Reject").click(timeout=2000)
        return
    except:
        pass

    page.evaluate("""
        document.querySelectorAll('[class*=cookie], [id*=cookie], .modal, .overlay')
            .forEach(el => el.remove());
    """)


# =========================
# 🔐 LOGIN
# =========================
def login(page):
    print("🔐 Logging in...")

    page.fill("input[placeholder='Username']", USERNAME)
    page.fill("input[placeholder='Password']", PASSWORD)

    # Remove blocking modal
    try:
        page.wait_for_selector(".ant-modal-wrap", timeout=3000)
        page.evaluate("""
            document.querySelectorAll('.ant-modal-wrap, .ant-modal-mask')
                .forEach(el => el.remove());
        """)
    except:
        pass

    btn = page.locator("button.login-btn")

    try:
        btn.click(timeout=5000)
    except:
        btn.click(force=True)

    print("✅ Login clicked")

    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(3000)

    # Wait for dashboard sidebar
    page.wait_for_selector(".ant-layout-sider", timeout=20000)
    print("✅ Dashboard loaded")


# =========================
# 📂 OPEN RECONCILIATION (FIXED)
# =========================
def open_reconciliation(page):
    print("📂 Opening Reconciliation report...")

    page.goto(RECON_URL, timeout=60000)

    # 🔥 FIXED: no networkidle
    page.wait_for_load_state("domcontentloaded")
    page.wait_for_timeout(3000)

    close_cookie_fast(page)

    try:
        page.wait_for_selector("text=Filter By Payor", timeout=20000)
        print("✅ Page loaded")
    except:
        print("⚠️ Fallback wait")
        page.wait_for_timeout(5000)

    return page


# =========================
# ⌨️ KEYBOARD FLOW
# =========================
def perform_export_keyboard_steps(page):
    print("⌨️ Running keyboard sequence...")

    # Focus grid
    page.mouse.click(900, 500)
    page.wait_for_timeout(800)

    def press(key, delay=250):
        page.keyboard.press(key)
        page.wait_for_timeout(delay)

    # 5 Tabs → Ctrl + Enter
    for _ in range(5):
        press("Tab")

    page.keyboard.down("Control")
    page.keyboard.press("Enter")
    page.keyboard.up("Control")

    # 2 Tabs → Enter
    for _ in range(2):
        press("Tab")
    press("Enter")

    # 9 Tabs → Alt + Shift + F10
    for _ in range(9):
        press("Tab")

    page.keyboard.down("Alt")
    page.keyboard.down("Shift")
    page.keyboard.press("F10")
    page.keyboard.up("Shift")
    page.keyboard.up("Alt")

    # 2 Tabs → Enter → Enter
    for _ in range(2):
        press("Tab")
    press("Enter")
    press("Enter")

    # 4 Tabs → Enter
    for _ in range(4):
        press("Tab")
    press("Enter")

    print("✅ Keyboard flow completed")


# =========================
# 🧠 MAIN
# =========================
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    # Enable downloads
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()

    print("🔄 Opening IHX portal...")
    page.goto(URL, timeout=60000)

    page.wait_for_load_state("domcontentloaded")

    close_cookie_fast(page)
    login(page)

    recon_page = open_reconciliation(page)

    recon_page.wait_for_timeout(3000)

    # =========================
    # ⬇️ DOWNLOAD CAPTURE
    # =========================
    print("⬇️ Waiting for download...")

    with recon_page.expect_download() as download_info:
        perform_export_keyboard_steps(recon_page)

    download = download_info.value

    file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
    download.save_as(file_path)

    print(f"✅ File downloaded to: {file_path}")

    time.sleep(5)
    browser.close()