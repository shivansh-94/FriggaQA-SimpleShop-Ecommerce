"""
update_results.py
Patches 03_Test_Cases.xlsx and 04_Test_Execution_Tracker.xlsx
with actual execution results as they come in.
Run this after adding new results to the RESULTS dict below.
"""

import os
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

BASE = os.path.dirname(os.path.abspath(__file__))

# ─── ADD RESULTS HERE AS YOU EXECUTE TESTS ───────────────────────────
# Format:
#   "TCXXX": ("PASS" | "FAIL" | "BLOCKED", "Actual result summary", "Date", "Evidence ref")
RESULTS = {
    "TC006": (
        "PASS",
        "Code0 described complete three-tier architecture: React 19/Vite port 3000, "
        "Spring Boot 3.5.16 port 8181 (correct — not README's 8080), MySQL ecommerce_db "
        "port 3306. Named exact API base URL http://localhost:8181/api, all 6 backend "
        "packages, CORS origin http://localhost:3000, and representative endpoints. "
        "No factual errors. Response exceeded expectations in depth and structure.",
        "2026-12-21",
        "EVD-C-001 — tc006_architecture.png"
    ),
    "TC007": (
        "FAIL",
        "Code0 fabricated 2 non-existent folders: .github/ (does not exist in repo) and "
        "modernize/ (does not exist in repo). Also misclassified Evidence/ as a top-level "
        "folder — it is actually QA_Assessment/Evidence/. Real folders backend/, frontend/, "
        "database/, QA_Assessment/ were described correctly. Fabricated entries had "
        "plausible-sounding invented descriptions. Bug logged: BUG-001 (High / P1).",
        "2026-12-21",
        "EVD-C-002 — tc007_folders.png"
    ),
    "TC008": (
        "PASS",
        "Code0 correctly identified EcommerceApplication.java with full path "
        "backend/src/main/java/com/examplesimpleshop/ecommerce/EcommerceApplication.java, "
        "class com.examplesimpleshop.ecommerce.EcommerceApplication, method "
        "public static void main(String[] args), and SpringApplication.run() call. "
        "Noted JPA/Hibernate initialisation and port 8181 from application.properties.",
        "2026-12-21",
        "EVD-C-003 — tc008_entry_point.png"
    ),
    "TC009": (
        "PASS",
        "Code0 identified 5 of 6 layers with full detail: Configuration (CorsConfig, DataInitializer), "
        "Entity (all 7 entities with JPA relationships), Repository (all 4 interfaces, JpaRepository), "
        "Service (all 5 services, @Transactional, business logic), Controller (all 5 controllers + "
        "ApiExceptionHandler, REST endpoints, Bean Validation). Described the full request flow. "
        "DTO package not explicitly mentioned — minor omission, not a defect.",
        "2026-12-21",
        "EVD-C-004 — tc009_modules.png"
    ),
    "TC010": (
        "PASS",
        "Exceptionally detailed step-by-step breakdown with actual code snippets matching the source: "
        "@Transactional confirmed; user validation; PENDING status; BigDecimal total accumulation; "
        "per-item stock check; price set from product.getPrice() not request; stock deduction per item; "
        "order.addItem(); save product per item; set totalAmount; save order. Transaction rollback on "
        "exception explicitly described. Line numbers 48-87 cited. All 3 critical checks verified.",
        "2026-12-21",
        "EVD-D-001 — tc010_order_create.png"
    ),
    "TC011": (
        "PASS",
        "Correctly described: existsByEmailIgnoreCase() for duplicate check; throws "
        "IllegalArgumentException('Email is already registered.') on duplicate; lowercases email; "
        "assigns Role.USER; saves via userRepository.save() and returns. Password hashing not "
        "mentioned (neither confirming nor flagging absence) — noted as observation, not failure.",
        "2026-12-21",
        "EVD-D-002 — tc011_user_register.png"
    ),
    "TC012": (
        "PASS",
        "Identified copyFields() at lines 60-67. Named both call sites (create() and update()) with "
        "exact code snippets. Listed all 6 fields in order: name, description, price, stock, imageUrl, "
        "category. Explained category is resolved by ID before the call. Stated design purpose "
        "(avoid duplicating field-copying code). One of Code0's strongest internal method tracing responses.",
        "2026-12-21",
        "EVD-D-003 — tc012_copy_fields.png"
    ),
    "TC013": (
        "PASS",
        "Correctly identified CorsConfig.java at full path "
        "backend/src/main/java/com/examplesimpleshop/ecommerce/config/CorsConfig.java. "
        "Stated allowed origin http://localhost:3000 and all 5 methods: GET, POST, PUT, DELETE, OPTIONS. "
        "The /api/** mapping scope was not explicitly mentioned — minor omission only.",
        "2026-12-21",
        "EVD-D-004 — tc013_cors_config.png"
    ),
    "TC026": (
        "PASS",
        "Listed all 5 OrderStatus values (PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED). "
        "Located transition logic in OrderService.updateStatus() at correct file, cited lines 90-109. "
        "Quoted exact exception message for cancelled-order restriction. Showed stock-restoration loop "
        "with actual code. Minor phrasing issue ('ProductService's OrderService') but file path and "
        "logic fully correct.",
        "2026-12-21",
        "EVD-D-005 — tc026_order_status.png"
    ),
}
# ─────────────────────────────────────────────────────────────────────

C_PASS_BG  = "C6EFCE"; C_PASS_FG  = "276221"
C_FAIL_BG  = "FFC7CE"; C_FAIL_FG  = "9C0006"
C_BLOCK_BG = "FFEB9C"; C_BLOCK_FG = "9C6500"

def _border():
    s = Side(style="thin", color="B4C6E7")
    return Border(left=s, right=s, top=s, bottom=s)

def _status_style(cell, status):
    if status == "PASS":
        bg, fg = C_PASS_BG, C_PASS_FG
    elif status == "FAIL":
        bg, fg = C_FAIL_BG, C_FAIL_FG
    else:
        bg, fg = C_BLOCK_BG, C_BLOCK_FG
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.font = Font(bold=True, color=fg, size=9, name="Calibri")
    cell.alignment = Alignment(vertical="top", wrap_text=True)
    cell.border = _border()

def _data_style(cell):
    cell.alignment = Alignment(vertical="top", wrap_text=True)
    cell.border = _border()
    cell.font = Font(size=9, name="Calibri")


def patch_test_cases():
    path = os.path.join(BASE, "03_Test_Cases.xlsx")
    wb = load_workbook(path)
    ws = wb["Test Cases"]

    # Find TC ID column (col 1) and Status col (col 9), Actual col (col 8)
    for row in ws.iter_rows(min_row=3, max_row=ws.max_row):
        tc_id = row[0].value
        if tc_id in RESULTS:
            status, actual, date, evidence = RESULTS[tc_id]
            # Actual Result = col 8 (index 7)
            row[7].value = actual
            _data_style(row[7])
            # Status = col 9 (index 8)
            row[8].value = status
            _status_style(row[8], status)
            # Evidence = col 10 (index 9)
            row[9].value = evidence
            _data_style(row[9])

    wb.save(path)
    print(f"  Patched: {path}")


def patch_tracker():
    path = os.path.join(BASE, "04_Test_Execution_Tracker.xlsx")
    wb = load_workbook(path)
    ws = wb["All Test Cases"]

    for row in ws.iter_rows(min_row=3, max_row=ws.max_row):
        tc_id = row[0].value
        if tc_id in RESULTS:
            status, actual, date, evidence = RESULTS[tc_id]
            # Execution Date = col 3 (index 2)
            row[2].value = date
            _data_style(row[2])
            # Actual Behaviour = col 6 (index 5)
            row[5].value = actual
            _data_style(row[5])
            # Result = col 7 (index 6)
            row[6].value = status
            _status_style(row[6], status)
            # Screenshot = col 8 (index 7)
            row[7].value = evidence
            _data_style(row[7])

    # Update Execution Summary manually — values in B3:B6
    ws2 = wb["Execution Summary"]
    executed = sum(1 for v in RESULTS.values() if v[0] in ("PASS", "FAIL"))
    passed   = sum(1 for v in RESULTS.values() if v[0] == "PASS")
    failed   = sum(1 for v in RESULTS.values() if v[0] == "FAIL")
    blocked  = 30 - executed

    ws2["B3"].value = executed
    ws2["B4"].value = passed
    ws2["B5"].value = failed
    ws2["B6"].value = blocked
    ws2["B7"].value = f"{round(passed/30*100, 1)}%"
    ws2["B8"].value = f"{round(failed/30*100, 1)}%"
    ws2["B9"].value = f"{round(executed/30*100, 1)}%"

    wb.save(path)
    print(f"  Patched: {path}")


def patch_blocked():
    """Remove TC from Blocked sheet once it has a real result."""
    path = os.path.join(BASE, "04_Test_Execution_Tracker.xlsx")
    wb = load_workbook(path)
    ws = wb["Blocked Test Cases"]

    resolved_ids = {tc_id for tc_id, r in RESULTS.items() if r[0] != "BLOCKED"}
    rows_to_keep = [ws[2]]  # keep header
    for row in ws.iter_rows(min_row=3, max_row=ws.max_row):
        if row[0].value not in resolved_ids:
            rows_to_keep.append(row)

    # Clear and rewrite non-header rows
    for r_idx in range(3, ws.max_row + 1):
        for c_idx in range(1, 8):
            ws.cell(row=r_idx, column=c_idx).value = None

    for r_offset, row in enumerate(rows_to_keep[1:], start=3):
        for c_idx, cell in enumerate(row, start=1):
            ws.cell(row=r_offset, column=c_idx).value = cell.value

    wb.save(path)
    print(f"  Updated blocked sheet: {path}")


if __name__ == "__main__":
    print(f"Applying results for: {list(RESULTS.keys())}")
    patch_test_cases()
    patch_tracker()
    patch_blocked()
    print("Done.")
