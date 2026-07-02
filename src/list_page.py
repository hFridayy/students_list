from playwright.sync_api import Page
from src.excel_lookup import normalize_name

def find_student_row(context, student: dict, cfg: dict):
    page = context.new_page()
    page.goto("https://dsc.kaznmu.kz/app_user_pl.php?student_name=&scholl_name=&education_program=&education_level=&course=&country=&page=1&size=5000", timeout=120000)
    page.wait_for_load_state("domcontentloaded", timeout=120000)

    rows = page.locator("table tbody tr").all()
    target = normalize_name(student["name"])

    for row in rows:
        row_text = row.inner_text()
        normalized_row = normalize_name(row_text)
        if target in normalized_row:
            return row, 1
    return None, None

if __name__ == "__main__":
    from src.browser import get_context
    browser, context = get_context()
    student = {"name": "Садик"}
    row, page_num = find_student_row(context, student, {})
    if row is None:
        print("Student not found on page")
    else:
        print("Found student on page", page_num)
        print(row.inner_text())
    browser.close()