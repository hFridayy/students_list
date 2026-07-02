from src.browser import get_context

def approve_7th_course(context):
    page = context.new_page()
    page.goto("", timeout=120000)
    page.wait_for_load_state("domcontentloaded", timeout=120000)

    rows = page.locator("table tbody tr")
    count = rows.count()
    
    while True:
        if page.locator("table tbody tr").count() == 0:
            break
        row = page.locator("table tbody tr").nth(0)
        modal_id = row.locator("a.btn.btn-success.open-modal").get_attribute("href")
        row.locator("a.btn.btn-success.open-modal").click()
        page.wait_for_selector(f"{modal_id} button[name='action'][value='approve']")
        page.locator(f"{modal_id} button[name='action'][value='approve']").click()
        page.wait_for_load_state("domcontentloaded", timeout=120000)

if __name__ == "__main__":
    from src.browser import get_context
    browser, context = get_context()
    approve_7th_course(context)
    input("Press Enter to close...")
    browser.close()