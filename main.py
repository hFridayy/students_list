import sys
from src.config import load_config
from src.excel_lookup import find_student_in_excel, StudentNotFound, DuplicateStudent
from src.browser import get_context
from src.list_page import find_student_row
from src.detail_page import library_approved
from src.approver import approve_student
from src.logger import log_result

def run(student_name: str):
    cfg = load_config("config.yaml")
    try:
        student = find_student_in_excel("students.xlsx", student_name)
    except (StudentNotFound, DuplicateStudent) as e:
        print(e)
        return

    with get_context(cfg) as (browser, context):
        list_page = context.new_page()
        row, page_num = find_student_row(list_page, student, cfg)
        if row is None:
            log_result(student, "not_found_on_site")
            return

        detail_page = context.new_page()
        approved = library_approved(detail_page, student, cfg)
        detail_page.close()

        if not approved:
            log_result(student, "library_not_approved")
            return

        if cfg["require_confirmation"]:
            input(f"Library approved for {student['name']}. Press Enter to approve...")

        approve_student(list_page, student, cfg)
        log_result(student, "approved")

if __name__ == "__main__":
    run(sys.argv[1])