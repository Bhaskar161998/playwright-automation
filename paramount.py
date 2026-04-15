# from playwright.sync_api import sync_playwright
# import re
# import os

# DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

# USERNAME = "NONNW45704"
# PASSWORD = "Feb@2026"

# def solve_captcha(text):
#     numbers = re.findall(r'\d+', text)
#     return str(sum(map(int, numbers)))

# def handle_popup(page):
#     try:
#         print("🧹 Checking for popup...")
#         page.wait_for_timeout(3000)

#         if page.locator("text=Close").is_visible():
#             page.locator("text=Close").click()
#             print("✅ Popup closed")
#         else:
#             page.keyboard.press("Escape")

#     except:
#         print("⚠️ No popup found")

# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context(accept_downloads=True)
#     page = context.new_page()

#     print("🔄 Opening website...")
#     page.goto("https://www.paramounttpa.com/", timeout=60000)

#     page.wait_for_load_state("networkidle")

#     # ✅ STEP 0: Handle popup FIRST
#     handle_popup(page)

#     # ✅ STEP 1: Click Login button
#     print("➡️ Clicking Login...")
#     page.locator("text=Login").first.click()

#     page.wait_for_timeout(2000)

#     # ✅ Handle iframe if exists
#     frame = None
#     for f in page.frames:
#         if "login" in f.url.lower() or "provider" in f.url.lower():
#             frame = f
#             break

#     if frame is None:
#         frame = page

#     print("🔐 Entering credentials...")

#     frame.locator("input").nth(0).fill(USERNAME)
#     frame.locator("input[type='password']").fill(PASSWORD)

#     captcha_text = frame.locator("text=/\\d+ \\+ \\d+/").first.inner_text()
#     print("🧮 Captcha:", captcha_text)

#     captcha_result = solve_captcha(captcha_text)
#     frame.locator("input[placeholder*='captcha']").fill(captcha_result)

#     frame.locator("button:has-text('Login')").click()

#     print("📊 Waiting for dashboard...")
#     page.wait_for_load_state("networkidle")
#     page.wait_for_timeout(5000)

#     print("📂 Clicking Claims Paid...")
#     page.locator("text=Claims Paid").click()

#     page.wait_for_timeout(3000)

#     print("⬇️ Downloading Excel...")
#     with page.expect_download() as download_info:
#         page.locator("text=Export").click()

#     download = download_info.value
#     file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
#     download.save_as(file_path)

#     print(f"✅ Downloaded: {file_path}")

#     browser.close()





# from playwright.sync_api import sync_playwright
# import re
# import os

# DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

# USERNAME = "NONNW45704"
# PASSWORD = "Feb@2026"


# def solve_captcha(text):
#     numbers = re.findall(r'\d+', text)
#     return str(sum(map(int, numbers)))


# def handle_popup(page):
#     try:
#         print("🧹 Checking for popup...")
#         page.wait_for_timeout(3000)

#         if page.locator("text=Close").is_visible():
#             page.locator("text=Close").click()
#             print("✅ Popup closed")
#         else:
#             page.keyboard.press("Escape")

#     except:
#         print("⚠️ No popup found")


# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context(accept_downloads=True)
#     page = context.new_page()

#     print("🔄 Opening website...")
#     page.goto("https://www.paramounttpa.com/", timeout=60000)

#     page.wait_for_load_state("networkidle")

#     # ✅ STEP 1: Close popup
#     handle_popup(page)

#     # ✅ STEP 2: Click Login
#     print("➡️ Clicking Login...")
#     page.locator("text=Login").first.click()

#     # ✅ STEP 3: Click Provider Login
#     print("➡️ Clicking Provider Login...")
#     page.locator("text=Provider Login").click()

#     page.wait_for_timeout(3000)

#     # ✅ STEP 4: Handle iframe (if present)
#     frame = None
#     for f in page.frames:
#         if "provider" in f.url.lower():
#             frame = f
#             break

#     if frame is None:
#         frame = page

#     print("🔐 Entering credentials...")

#     # ✅ Wait for login form
#     frame.wait_for_selector("input[type='password']", timeout=15000)

#     # ✅ Fill Username (VISIBLE FIELD ONLY)
#     frame.locator("input[placeholder*='User']").fill(USERNAME)

#     # ✅ Fill Password
#     frame.locator("input[type='password']").fill(PASSWORD)

#     # ✅ Solve Captcha
#     captcha_text = frame.locator("text=/\\d+ \\+ \\d+/").first.inner_text()
#     print("🧮 Captcha:", captcha_text)

#     captcha_result = solve_captcha(captcha_text)

#     frame.locator("input[placeholder*='captcha']").fill(captcha_result)

#     # ✅ Click Login button
#     frame.locator("button:has-text('Login')").click()

#     print("📊 Waiting for dashboard...")
#     page.wait_for_load_state("networkidle")
#     page.wait_for_timeout(5000)

#     # ✅ STEP 5: Click Claims Paid
#     print("📂 Clicking Claims Paid...")
#     page.locator("text=Claims Paid").click()

#     page.wait_for_timeout(3000)

#     # ✅ STEP 6: Download Export
#     print("⬇️ Downloading Excel...")
#     with page.expect_download() as download_info:
#         page.locator("text=Export").click()

#     download = download_info.value

#     file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
#     download.save_as(file_path)

#     print(f"✅ File downloaded to: {file_path}")

#     browser.close()












# from playwright.sync_api import sync_playwright
# import re
# import os

# DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

# USERNAME = "NONNW45704"
# PASSWORD = "Feb@2026"


# def solve_captcha(text):
#     numbers = re.findall(r'\d+', text)
#     return str(sum(map(int, numbers)))


# def handle_popup(page):
#     try:
#         print("🧹 Checking for popup...")
#         page.wait_for_timeout(3000)

#         if page.locator("text=Close").is_visible():
#             page.locator("text=Close").click()
#             print("✅ Popup closed")
#         else:
#             page.keyboard.press("Escape")

#     except:
#         print("⚠️ No popup found")


# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context(accept_downloads=True)
#     page = context.new_page()

#     print("🔄 Opening website...")
#     page.goto("https://www.paramounttpa.com/", timeout=60000)
#     page.wait_for_load_state("networkidle")

#     # ✅ Popup
#     handle_popup(page)

#     # ✅ Click Login
#     print("➡️ Clicking Login...")
#     page.locator("text=Login").first.click()

#     # ✅ Try to capture new tab
#     print("➡️ Clicking Provider Login...")
#     login_page = None

#     try:
#         with context.expect_page(timeout=5000) as new_page_info:
#             page.locator("a:has-text('Provider Login')").click()

#         login_page = new_page_info.value
#         login_page.wait_for_load_state()
#         print("✅ Opened in NEW TAB")

#     except:
#         print("⚠️ Opened in SAME PAGE")
#         page.locator("a:has-text('Provider Login')").click()
#         page.wait_for_load_state()
#         login_page = page

#     print("🔐 Entering credentials...")

#     # ✅ Wait for ANY input field (not strict password)
#     login_page.wait_for_selector("input", timeout=20000)

#     # ✅ Fill Username (safe selector)
#     login_page.locator("input[placeholder*='User'], input[name*='user']").first.fill(USERNAME)

#     # ✅ Fill Password
#     login_page.locator("input[type='password']").first.fill(PASSWORD)

#     # ✅ Captcha
#     captcha_text = login_page.locator("text=/\\d+ \\+ \\d+/").first.inner_text()
#     print("🧮 Captcha:", captcha_text)

#     captcha_result = solve_captcha(captcha_text)

#     login_page.locator("input[placeholder*='captcha'], input[name*='captcha']").first.fill(captcha_result)

#     # ✅ Login click
#     login_page.locator("button:has-text('Login')").click()

#     print("📊 Waiting for dashboard...")
#     login_page.wait_for_load_state("networkidle")
#     login_page.wait_for_timeout(5000)

#     # ✅ Claims Paid
#     print("📂 Clicking Claims Paid...")
#     login_page.locator("text=Claims Paid").click()

#     login_page.wait_for_timeout(3000)

#     # ✅ Export
#     print("⬇️ Downloading Excel...")
#     with login_page.expect_download() as download_info:
#         login_page.locator("text=Export").click()

#     download = download_info.value

#     file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
#     download.save_as(file_path)

#     print(f"✅ File downloaded to: {file_path}")

#     browser.close()




























# from playwright.sync_api import sync_playwright
# import re
# import os

# DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")

# USERNAME = "NONNW45704"
# PASSWORD = "Feb@2026"


# def solve_captcha(text):
#     numbers = re.findall(r'\d+', text)
#     return str(sum(map(int, numbers)))


# def handle_popup(page):
#     try:
#         print("🧹 Checking for popup...")
#         page.wait_for_timeout(3000)

#         if page.locator("text=Close").is_visible():
#             page.locator("text=Close").click()
#             print("✅ Popup closed")
#     except:
#         print("⚠️ No popup")


# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context(accept_downloads=True)
#     page = context.new_page()

#     print("🔄 Opening website...")
#     page.goto("https://www.paramounttpa.com/", timeout=60000)
#     page.wait_for_load_state("networkidle")

#     # Step 1: Handle popup
#     handle_popup(page)

#     # Step 2: Click Login
#     print("➡️ Clicking Login...")
#     page.locator("text=Login").first.click()

#     # Step 3: Open Provider Login (NEW TAB)
#     print("➡️ Opening Provider Login...")
#     with context.expect_page() as new_page_info:
#         page.locator("a:has-text('Provider Login')").click()

#     login_page = new_page_info.value
#     login_page.wait_for_load_state()

#     print("✅ Switched to Provider Login tab")

#     # Step 4: Wait for login form
#     login_page.wait_for_selector("input[type='password']", timeout=30000)

#     print("🔐 Entering credentials...")

#     # Username
#     login_page.locator("input[placeholder*='User']").fill(USERNAME)

#     # Password
#     password_field = login_page.locator("input[type='password']")
#     password_field.fill(PASSWORD)

#     # Captcha
#     captcha_text = login_page.locator("text=/\\d+ \\+ \\d+/").inner_text()
#     print("🧮 Captcha:", captcha_text)

#     captcha_result = solve_captcha(captcha_text)
#     login_page.locator("input[placeholder*='captcha']").fill(captcha_result)

#     # 🔥 FINAL FIX: Submit using ENTER
#     print("➡️ Submitting login form...")
#     password_field.press("Enter")

#     # Step 5: Wait for dashboard
#     print("📊 Waiting for dashboard...")
#     login_page.wait_for_load_state("networkidle")
#     login_page.wait_for_timeout(5000)

#     # Step 6: Navigate Claims → Claims Paid
#     print("📂 Navigating to Claims Paid...")

#     # Expand Claims menu
#     for text in ["Claims", "CLAIMS"]:
#         try:
#             login_page.locator(f"text={text}").click(timeout=3000)
#             break
#         except:
#             continue

#     login_page.wait_for_timeout(2000)

#     # Click Claims Paid
#     login_page.locator("text=Claims Paid").click(timeout=10000)

#     login_page.wait_for_timeout(3000)

#     # Step 7: Download Excel
#     print("⬇️ Downloading Excel...")
#     with login_page.expect_download() as download_info:
#         login_page.locator("text=Export").click()

#     download = download_info.value
#     file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
#     download.save_as(file_path)

#     print(f"✅ File downloaded to: {file_path}")

#     browser.close()
















from playwright.sync_api import sync_playwright
import re
import os



from dotenv import load_dotenv

load_dotenv()

DOWNLOAD_PATH = os.path.join(os.path.expanduser("~"), "Downloads")
USERNAME = os.getenv("PARAMOUNT_USER")
PASSWORD = os.getenv("PARAMOUNT_PASS")


if not USERNAME or not PASSWORD:
    raise ValueError("Paramount credentials not loaded")



def solve_captcha(text):
    numbers = re.findall(r'\d+', text)
    return str(sum(map(int, numbers)))


def handle_popup(page):
    try:
        print(" Checking for popup...")
        page.wait_for_timeout(3000)

        if page.locator("text=Close").is_visible():
            page.locator("text=Close").click()
            print(" Popup closed")
    except:
        print(" No popup")


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()

    print(" Opening website...")
    page.goto("https://www.paramounttpa.com/", timeout=60000)
    page.wait_for_load_state("networkidle")

    # Step 1: Close popup
    handle_popup(page)

    # Step 2: Click Login
    print(" Clicking Login...")
    page.locator("text=Login").first.click()

    # Step 3: Open Provider Login (new tab)
    print(" Opening Provider Login...")
    with context.expect_page() as new_page_info:
        page.locator("a:has-text('Provider Login')").click()

    login_page = new_page_info.value
    login_page.wait_for_load_state()

    print(" Switched to Provider Login tab")

    # Step 4: Wait for login form
    login_page.wait_for_selector("input[type='password']", timeout=30000)

    print(" Entering credentials...")

    # Username
    login_page.locator("input[placeholder*='User']").fill(USERNAME)

    # Password
    password_field = login_page.locator("input[type='password']")
    password_field.fill(PASSWORD)

    # Captcha
    captcha_text = login_page.locator("text=/\\d+ \\+ \\d+/").inner_text()
    print(" Captcha:", captcha_text)

    captcha_result = solve_captcha(captcha_text)
    login_page.locator("input[placeholder*='captcha']").fill(captcha_result)

    # Submit form using ENTER
    print(" Submitting login form...")
    password_field.press("Enter")

    # Step 5: Wait for dashboard
    print(" Waiting for dashboard...")
    login_page.wait_for_load_state("networkidle")
    login_page.wait_for_timeout(5000)

    # ====================================================
    #  FINAL MENU HANDLING (Hamburger Icon Fix)
    # ====================================================

    print(" Opening hamburger menu...")

    menu_clicked = False

    try:
        # Try common menu toggle classes
        login_page.locator(".navbar-toggler, .menu-toggle, .sidebar-toggle").first.click(timeout=5000)
        menu_clicked = True
    except:
        try:
            # Try button with icon
            login_page.locator("button:has(i), button:has(svg)").first.click(timeout=5000)
            menu_clicked = True
        except:
            #  FINAL fallback: click exact position (based on your UI)
            print(" Using coordinate click for menu")
            login_page.mouse.click(25, 120)
            menu_clicked = True

    if menu_clicked:
        print(" Menu opened")

    login_page.wait_for_timeout(2000)

    # ====================================================
    # Navigate to Claims Paid
    # ====================================================

    print(" Clicking Claims...")

    for text in ["Claims", "CLAIMS"]:
        try:
            login_page.locator(f"text={text}").click(timeout=5000)
            break
        except:
            continue

    login_page.wait_for_timeout(2000)

    print(" Clicking Claims Paid...")

    claims_paid = login_page.locator("text=Claims Paid")

    claims_paid.wait_for(timeout=10000)

    try:
        claims_paid.click()
    except:
        claims_paid.click(force=True)

    login_page.wait_for_timeout(3000)

    # ====================================================
    # Download Excel
    # ====================================================

    print("⬇ Downloading Excel...")

    with login_page.expect_download() as download_info:
        login_page.locator("text=Export").click()

    download = download_info.value

    file_path = os.path.join(DOWNLOAD_PATH, download.suggested_filename)
    download.save_as(file_path)

    print(f" File downloaded to: {file_path}")

    browser.close()