from playwright.sync_api import sync_playwright

def save_auth_state():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://dsc.kaznmu.kz/app_user_pl.php?student_name=&scholl_name=&education_program=&education_level=&course=&country=&page=1&size=5000")
        input("Log in manually in the browser, then press Enter here...")
        context.storage_state(path="auth_state.json")
        browser.close()

def get_context():
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(storage_state="auth_state.json")
    return browser, context


if __name__ == "__main__":
    save_auth_state()

