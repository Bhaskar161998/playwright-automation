# from playwright.sync_api import sync_playwright
# import time
# import os

# URL = "https://provider.ihx.in/"
# RECON_URL = "https://provider.ihx.in/reconciliation/recon-tat-report"

# USERNAME = "accounts@kokilabenhospitals.com"
# PASSWORD = "Kokila@231465"

# DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")


# # =========================
# # ⚡ OVERLAY HANDLER
# # =========================
# def close_overlays(page):
#     try:
#         page.locator("button[aria-label='close'], .close, text=×").click(timeout=2000)
#     except:
#         pass

#     page.evaluate("""
#         document.querySelectorAll('.ant-modal-wrap, .ant-modal-mask, [class*=cookie], [id*=cookie]')
#             .forEach(el => el.remove());
#     """)


# # =========================
# # 🔐 LOGIN
# # =========================
# def login(page):
#     print("🔐 Logging in...")

#     page.fill("input[placeholder='Username']", USERNAME)
#     page.fill("input[placeholder='Password']", PASSWORD)

#     close_overlays(page)
#     page.wait_for_timeout(1000)

#     btn = page.locator("button.login-btn")

#     try:
#         btn.click(timeout=5000)
#     except:
#         btn.click(force=True)

#     page.wait_for_selector(".ant-layout-sider", timeout=30000)
#     print("✅ Dashboard loaded")

#     page.wait_for_timeout(2000)


# # =========================
# # 📂 OPEN RECONCILIATION
# # =========================
# def open_reconciliation(page):
#     print("📂 Opening Reconciliation report...")

#     page.goto(RECON_URL, timeout=60000)

#     page.wait_for_load_state("domcontentloaded")
#     close_overlays(page)

#     return page


# # =========================
# # ⌨️ KEYBOARD FLOW (FINAL)
# # =========================
# def perform_export_keyboard_steps(page):
#     print("⌨️ Running keyboard sequence...")

#     def press(key, delay=400):
#         print(f"➡️ {key}")
#         page.keyboard.press(key)
#         page.wait_for_timeout(delay)

#     def combo(keys, delay=600):
#         print(f"➡️ COMBO: {' + '.join(keys)}")
#         for k in keys:
#             page.keyboard.down(k)
#         page.wait_for_timeout(150)
#         page.keyboard.press(keys[-1])
#         page.wait_for_timeout(150)
#         for k in reversed(keys):
#             page.keyboard.up(k)
#         page.wait_for_timeout(delay)

#     def click_focus():
#         page.mouse.click(900, 500)   # adjust if needed
#         page.wait_for_timeout(800)
#         page.keyboard.press("Escape")
#         page.wait_for_timeout(300)

#     # STEP 1
#     click_focus()
#     for _ in range(5):
#         press("Tab")
#     combo(["Control+Enter"])

#     # STEP 2
#     click_focus()
#     for _ in range(2):
#         press("Tab")
#     press("Enter")

#     # STEP 3
#     click_focus()
#     for _ in range(9):
#         press("Tab")
#     combo(["Alt", "Shift", "F10"])

#     # STEP 4
#     click_focus()
#     for _ in range(2):
#         press("Tab")
#     press("Enter")
#     press("Enter")

#     # STEP 5 (FINAL DOWNLOAD)
#     click_focus()
#     for _ in range(4):
#         press("Tab", delay=500)

#     print("🎯 Triggering download...")
#     press("Enter", delay=800)
#     press("Enter", delay=1000)

#     print("✅ Keyboard flow completed")


# # =========================
# # 🧠 MAIN
# # =========================
# def run():
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)

#         context = browser.new_context(accept_downloads=True)
#         page = context.new_page()

#         print("🔄 Opening IHX portal...")
#         page.goto(URL, timeout=60000)

#         page.wait_for_load_state("domcontentloaded")

#         close_overlays(page)
#         login(page)

#         recon_page = open_reconciliation(page)

#         # 🔥 WAIT FOR TABLE DATA (CRITICAL)
#         print("⏳ Waiting for table data...")
#         try:
#             recon_page.wait_for_selector(".ant-table-tbody tr", timeout=30000)
#             print("✅ Table data loaded")
#         except:
#             print("⚠️ Table not detected, fallback wait")
#             recon_page.wait_for_timeout(5000)

#         recon_page.wait_for_timeout(1500)

#         print("⬇️ Waiting for download...")

#         with recon_page.expect_download(timeout=90000) as download_info:
#             perform_export_keyboard_steps(recon_page)
#             recon_page.wait_for_timeout(2000)

#         download = download_info.value

#         file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
#         download.save_as(file_path)

#         print(f"✅ File downloaded to: {file_path}")

#         time.sleep(5)
#         browser.close()


# # =========================
# # ▶️ EXECUTE
# # =========================
# if __name__ == "__main__":
#     run()









from playwright.sync_api import sync_playwright
import os

# ==============================
# KEYBOARD AUTOMATION FUNCTION
# ==============================
def perform_export_keyboard_steps(page):
    print("⌨️ Running keyboard sequence...")

    def press(key, delay=400):
        print(f"➡️ {key}")
        page.keyboard.press(key)
        page.wait_for_timeout(delay)

    def combo(keys, delay=800):
        print(f"➡️ COMBO: {' + '.join(keys)}")

        # Hold modifier keys
        for k in keys[:-1]:
            page.keyboard.down(k)

        page.wait_for_timeout(200)

        # Press last key
        page.keyboard.press(keys[-1])

        page.wait_for_timeout(200)

        # Release modifier keys
        for k in reversed(keys[:-1]):
            page.keyboard.up(k)

        page.wait_for_timeout(delay)

    def click_focus():
        print("🎯 Setting focus...")
        page.mouse.click(900, 500)   # adjust if needed
        page.wait_for_timeout(800)
        page.keyboard.press("Escape")
        page.wait_for_timeout(500)

    # STEP 1
    click_focus()
    for _ in range(5):
        press("Tab", 500)
    combo(["Control", "Enter"])

    # STEP 2
    click_focus()
    for _ in range(2):
        press("Tab", 500)
    press("Enter", 800)

    # STEP 3
    click_focus()
    for _ in range(9):
        press("Tab", 400)
    combo(["Alt", "Shift", "F10"])

    # STEP 4
    click_focus()
    for _ in range(2):
        press("Tab", 400)
    press("Enter", 600)
    press("Enter", 600)

    # STEP 5
    click_focus()
    for _ in range(4):
        press("Tab", 400)
    press("Enter", 800)

    print("✅ Keyboard sequence completed")


# ==============================
# MAIN SCRIPT
# ==============================
def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("🔄 Opening MD India portal...")
        page.goto("https://mdindiaonline.com/LoginPage.aspx?l=pr")

        page.wait_for_load_state("networkidle")
        page.wait_for_selector("#txtUserName", timeout=60000)

        # Enter username
        print("🔐 Entering username...")
        page.fill("#txtUserName", "150014895")

        # Capture captcha
        print("📸 Capturing captcha...")
        page.locator("#imgCaptcha").screenshot(path="captcha.png")

        # Auto open captcha
        os.startfile("captcha.png")

        captcha_text = input("👉 Enter captcha: ")

        # Enter captcha
        page.fill("#txtCaptcha", captcha_text)

        # Click login
        print("🚀 Clicking login...")
        page.click("#btnLogin")

        # Wait after login
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(5000)

        print("✅ Login completed")

        # ==========================
        # PERFORM KEYBOARD STEPS
        # ==========================
        perform_export_keyboard_steps(page)

        # ==========================
        # DOWNLOAD HANDLING (SAFE)
        # ==========================
        try:
            print("📥 Waiting for download...")

            with page.expect_download(timeout=60000) as download_info:
                # If download is triggered by last Enter
                page.keyboard.press("Enter")

            download = download_info.value
            download.save_as("output_file.xlsx")

            print("✅ File downloaded successfully")

        except Exception as e:
            print("⚠️ Download not triggered:", e)

        page.wait_for_timeout(5000)
        browser.close()


# ==============================
# RUN SCRIPT
# ==============================
if __name__ == "__main__":
    run()