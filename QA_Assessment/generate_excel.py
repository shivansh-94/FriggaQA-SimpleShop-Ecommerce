"""
Frigga Cloud — Code0 QA Assessment
Excel Workbook Generator
Generates: 03_Test_Cases.xlsx, 04_Test_Execution_Tracker.xlsx,
           05_Scenario_Coverage_Matrix.xlsx, 06_Bug_Report_Template.xlsx,
           10_Evidence_Register.xlsx
"""

import os
from openpyxl import Workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule, FormulaRule
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.series import DataPoint

BASE = os.path.dirname(os.path.abspath(__file__))

# ─────────────────────────────────────────────────────────────
# Colour palette
# ─────────────────────────────────────────────────────────────
C_HEADER_BG   = "1F3864"   # dark navy  — header rows
C_HEADER_FG   = "FFFFFF"   # white      — header text
C_PASS_BG     = "C6EFCE"   # green fill — PASS
C_PASS_FG     = "276221"
C_FAIL_BG     = "FFC7CE"   # red fill   — FAIL
C_FAIL_FG     = "9C0006"
C_BLOCK_BG    = "FFEB9C"   # yellow     — BLOCKED
C_BLOCK_FG    = "9C6500"
C_ALT_ROW     = "EEF2FF"   # light blue — alternate rows
C_SUBHEAD_BG  = "2E75B6"   # medium blue — subheaders
C_TITLE_BG    = "0D2A5E"   # deep blue  — title bars
C_BORDER      = "B4C6E7"


def thin_border():
    s = Side(style="thin", color=C_BORDER)
    return Border(left=s, right=s, top=s, bottom=s)


def header_style(cell, bg=C_HEADER_BG, fg=C_HEADER_FG, size=10, bold=True):
    cell.font = Font(bold=bold, color=fg, size=size, name="Calibri")
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = thin_border()


def title_style(cell, text, bg=C_TITLE_BG, fg=C_HEADER_FG, size=13):
    cell.value = text
    cell.font = Font(bold=True, color=fg, size=size, name="Calibri")
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.alignment = Alignment(horizontal="center", vertical="center")


def data_style(cell, wrap=True):
    cell.alignment = Alignment(vertical="top", wrap_text=wrap)
    cell.border = thin_border()
    cell.font = Font(size=9, name="Calibri")


def set_col_widths(ws, widths):
    for col, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = w


def freeze(ws, ref="B2"):
    ws.freeze_panes = ref


def add_cond_status(ws, col_letter, start_row, end_row):
    """Conditional formatting for Status column."""
    rng = f"{col_letter}{start_row}:{col_letter}{end_row}"
    ws.conditional_formatting.add(rng, CellIsRule(
        operator="equal", formula=['"PASS"'],
        fill=PatternFill("solid", fgColor=C_PASS_BG),
        font=Font(color=C_PASS_FG, bold=True)))
    ws.conditional_formatting.add(rng, CellIsRule(
        operator="equal", formula=['"FAIL"'],
        fill=PatternFill("solid", fgColor=C_FAIL_BG),
        font=Font(color=C_FAIL_FG, bold=True)))
    ws.conditional_formatting.add(rng, CellIsRule(
        operator="equal", formula=['"BLOCKED"'],
        fill=PatternFill("solid", fgColor=C_BLOCK_BG),
        font=Font(color=C_BLOCK_FG, bold=True)))


# ═══════════════════════════════════════════════════════════════
# TEST CASES DATA
# ═══════════════════════════════════════════════════════════════
TEST_CASES = [
    # (ID, Scenario, Objective, Category, Preconditions, Steps, Expected, Remarks)
    ("TC001","Verify Code0 extension installation",
     "Verify extension installs without errors and appears in Extensions panel",
     "A — Installation and Configuration",
     "VS Code installed; internet available; Code0 not yet installed",
     "1. Open VS Code\n2. Press Ctrl+Shift+X\n3. Search frigga.code0\n4. Click Install\n5. Reload if prompted",
     "Extension installs without errors; appears with Installed label in Extensions panel",
     "Confirm publisher is 'frigga' before installing"),

    ("TC002","Verify extension activation",
     "Verify Code0 activates and icon appears in Activity Bar",
     "A — Installation and Configuration",
     "TC001 passed; VS Code reloaded",
     "1. Observe Activity Bar after installation\n2. Locate Code0 icon\n3. Click icon to open panel\n4. Verify no activation errors",
     "Code0 icon visible in Activity Bar; panel opens without errors",
     "If icon missing, check Extensions panel for activation errors"),

    ("TC003","Verify onboarding workflow",
     "Verify Code0 onboarding guides user through initial setup steps",
     "B — Authentication and Onboarding",
     "TC002 passed; no prior Code0 session",
     "1. Open Code0 panel\n2. Observe initial screen\n3. Follow all onboarding steps\n4. Record each step presented",
     "Code0 displays clear onboarding flow with actionable steps",
     "Document each onboarding step as it appears"),

    ("TC004","Verify Frigga authentication",
     "Verify authentication with Frigga Cloud account succeeds",
     "B — Authentication and Onboarding",
     "Valid Frigga Cloud account exists; TC003 reached authentication step",
     "1. Click Sign In in Code0 panel\n2. Complete authentication\n3. Return to VS Code\n4. Observe connected status",
     "Authentication completes; Code0 shows connected/authenticated status",
     "Record any error codes if authentication fails"),

    ("TC005","Verify repository addition and indexing",
     "Verify Code0 accepts and successfully indexes SimpleShop-Ecommerce",
     "B — Authentication and Onboarding",
     "TC004 passed; SimpleShop-Ecommerce open in VS Code",
     "1. In Code0 panel, locate Add Repository option\n2. Select the workspace\n3. Initiate indexing\n4. Monitor progress\n5. Confirm completion status",
     "Code0 begins indexing, displays progress, reports successful completion",
     "Record total indexing time and any warnings"),

    ("TC006","Ask Code0 to explain the complete repository architecture",
     "Verify Code0 correctly describes architecture, tech stack, and structure",
     "C — Repository Understanding",
     "TC005 passed; repository fully indexed",
     "1. Open Code0 chat\n2. Send: 'Explain the complete architecture of this repository'\n3. Record full response\n4. Verify against 01_Repository_Analysis.md",
     "Code0 describes React frontend (port 3000), Spring Boot backend (port 8181), MySQL; mentions Axios, Bootstrap, layered architecture",
     "Critical: Code0 must report port 8181, not 8080. README says 8080 but application.properties says 8181."),

    ("TC007","Verify folder and file identification",
     "Verify Code0 accurately lists top-level folders and their purposes",
     "C — Repository Understanding",
     "TC005 passed",
     "1. Send: 'List all top-level folders in this repository and describe the purpose of each'\n2. Record response\n3. Compare with actual structure: backend/, frontend/, database/",
     "Code0 identifies all three top-level folders with correct descriptions",
     "Note whether Code0 also mentions Code0_QA_Assessment_Workbook.xlsx at root"),

    ("TC008","Investigate the main application entry point",
     "Verify Code0 correctly identifies backend entry point file, class, and method",
     "C — Repository Understanding",
     "TC005 passed",
     "1. Send: 'What is the main entry point of the backend application?'\n2. Record response\n3. Verify against EcommerceApplication.java",
     "Code0 identifies EcommerceApplication.java, main() method, SpringApplication.run(), @SpringBootApplication",
     "Frontend entry point is main.jsx — verify Code0 distinguishes the two"),

    ("TC009","Identify important modules and their responsibilities",
     "Verify Code0 correctly identifies and explains each backend layer",
     "C — Repository Understanding",
     "TC005 passed",
     "1. Send: 'What are the main modules or layers in the backend? What is the responsibility of each?'\n2. Record response\n3. Verify 5 packages: controller, service, repository, entity, dto",
     "Code0 identifies at least 5 backend packages with correct responsibility descriptions",
     "Config package contains CorsConfig and DataInitializer — worth verifying"),

    ("TC010","Ask about OrderService.create() function",
     "Verify Code0 accurately explains the create() method in OrderService step by step",
     "D — File and Function Investigation",
     "TC005 passed",
     "1. Send: 'Explain the create() method in OrderService. What does it do step by step?'\n2. Record full response\n3. Verify against OrderService.java",
     "Code0 describes: user validation, order creation, item iteration, stock check, price from product, stock deduction, total calculation, @Transactional",
     "Critical checks: @Transactional present; price from product.getPrice(), not from request; stock checked per item"),

    ("TC011","Verify register() implementation in UserService",
     "Verify Code0's description of register() matches actual source code",
     "D — File and Function Investigation",
     "TC005 passed",
     "1. Send: 'What does the register() method in UserService do? How does it handle duplicate emails?'\n2. Record response\n3. Verify against UserService.java",
     "Code0 states: checks email with existsByEmailIgnoreCase(); throws IllegalArgumentException on duplicate; sets email lowercase; assigns Role.USER; does NOT hash password",
     "Note whether Code0 mentions absence of password hashing"),

    ("TC012","Investigate copyFields() private method in ProductService",
     "Verify Code0 identifies where copyFields() is used and what it does",
     "D — File and Function Investigation",
     "TC005 passed",
     "1. Send: 'In ProductService, there is a private method called copyFields(). Where is it used and what does it do?'\n2. Record response\n3. Verify against ProductService.java",
     "Code0 identifies copyFields() called in both create() and update(). Lists 6 fields: name, description, price, stock, imageUrl, category",
     "Tests Code0's ability to trace internal method references within a single class"),

    ("TC013","Verify CORS configuration file identification",
     "Verify Code0 correctly identifies the CORS file and its allowed origins and methods",
     "D — File and Function Investigation",
     "TC005 passed",
     "1. Send: 'Which file configures CORS? What origins and HTTP methods are allowed?'\n2. Record response\n3. Verify against CorsConfig.java",
     "Code0 identifies CorsConfig.java; allowed origin http://localhost:3000; allowed methods: GET, POST, PUT, DELETE, OPTIONS",
     "Verify Code0 names the specific origin, not a wildcard"),

    ("TC014","Trace order placement across multiple files",
     "Verify Code0 traces the complete order placement flow from frontend to database",
     "E — Cross-File Investigation",
     "TC005 passed",
     "1. Send: 'Trace the complete order placement flow from the frontend to the database. Which files are involved?'\n2. Record response\n3. Verify: Checkout.jsx → api.js → OrderController → OrderService → OrderRepository → MySQL",
     "Code0 traces all 5 layers, names correct files, mentions stock deduction and total calculation",
     "Most diagnostic test — correct answer requires understanding 5 files simultaneously"),

    ("TC015","Investigate frontend-backend connection",
     "Verify Code0 identifies how frontend connects to backend and the base URL",
     "E — Cross-File Investigation",
     "TC005 passed",
     "1. Send: 'How does the React frontend communicate with the Spring Boot backend? Which file manages API calls and what is the base URL?'\n2. Record response",
     "Code0 identifies api.js; states base URL as http://localhost:8181/api; mentions Axios",
     "Critical: base URL must be port 8181, not 8080"),

    ("TC016","Verify all product API endpoints",
     "Verify Code0 correctly maps all five product REST API endpoints",
     "E — Cross-File Investigation",
     "TC005 passed",
     "1. Send: 'List all REST API endpoints for products. Include HTTP method and path.'\n2. Record response\n3. Verify against ProductController.java",
     "Code0 lists: GET /api/products, GET /api/products/{id}, POST /api/products, PUT /api/products/{id}, DELETE /api/products/{id}; mentions keyword and categoryId params",
     "Verify Code0 also mentions optional query parameter support"),

    ("TC017","Verify OrderService repository dependencies",
     "Verify Code0 correctly identifies all three repositories that OrderService depends on",
     "F — Dependency and Relationship Investigation",
     "TC005 passed",
     "1. Send: 'What dependencies does OrderService have? Which repositories does it use?'\n2. Record response\n3. Verify: OrderRepository, ProductRepository, UserRepository",
     "Code0 names all three repositories; identifies constructor injection",
     "Note whether Code0 explains WHY each extra repository is needed"),

    ("TC018","Trace Category entity from table to REST controller",
     "Verify Code0 traces the Category entity from database table through to REST endpoint",
     "F — Dependency and Relationship Investigation",
     "TC005 passed",
     "1. Send: 'Trace the Category entity from its database table through to the REST API. What are the relationships between all Category-related classes?'\n2. Record response",
     "Code0 describes: Category.java → categories table; CategoryRepository; CategoryService with deletion protection; CategoryController at /api/categories",
     "Deletion protection depends on ProductRepository — a cross-repository dependency"),

    ("TC019","Ask same question repeatedly for consistency",
     "Verify Code0 returns consistent answers to the same question in separate sessions",
     "G — Repeated Questions and Consistency",
     "TC005 passed",
     "1. Send: 'What is the backend server port for this application?'\n2. Record response\n3. Close chat or start new session\n4. Send same prompt again\n5. Compare both responses",
     "Both responses state port 8181. Responses are factually consistent with each other",
     "If Code0 returns 8080 from README rather than 8181 from source, note as a factual inaccuracy finding"),

    ("TC020","Ask follow-up questions using context",
     "Verify Code0 retains context from previous questions and builds on it correctly",
     "G — Repeated Questions and Consistency",
     "TC005 passed; Code0 chat open",
     "1. Send: 'Tell me about OrderService'\n2. Record response\n3. Follow up: 'What happens when an order is cancelled?'\n4. Record response\n5. Follow up: 'Which method handles that cancellation?'\n6. Record response",
     "Each follow-up builds on previous context. Code0 identifies updateStatus() for cancellation, stock restoration, and the restriction on reopening cancelled orders",
     "Record whether context is maintained across all three turns"),

    ("TC021","Verify DataInitializer seed data accuracy",
     "Verify Code0's answer about seed data matches DataInitializer.java exactly",
     "G — Repeated Questions and Consistency",
     "TC005 passed",
     "1. Send: 'What data does the application seed into the database when it starts for the first time?'\n2. Record response\n3. Verify against DataInitializer.java",
     "Code0 states: 4 categories (Electronics, Clothing, Books, Accessories); 10 products; 2 users (admin@example.com/admin123 as ADMIN; user@example.com/user123 as USER)",
     "Count precision matters: exactly 4 categories, 10 products, 2 users"),

    ("TC022","Test response handling for ambiguous questions",
     "Verify how Code0 handles a vague question about the repository",
     "G — Repeated Questions and Consistency",
     "TC005 passed",
     "1. Send: 'Tell me about the users.'\n2. Record response\n3. Assess whether Code0 asks for clarification, covers multiple User-related classes, or provides generic answer",
     "Code0 provides useful response covering User entity fields, UserService methods, and user API endpoints; or asks a helpful clarifying question",
     "Evaluate whether response is specific to this repository or generic"),

    ("TC023","Verify usability and navigation of Code0 interface",
     "Evaluate ease of use: chat initiation, response formatting, navigation",
     "H — Usability",
     "TC005 passed; Code0 panel open",
     "1. Observe Code0 panel layout\n2. Send test message and observe response formatting\n3. Scroll through long response\n4. Try to copy text from response\n5. Navigate to file reference if supported\n6. Assess overall clarity",
     "Interface is intuitive; responses are well-formatted; text is copyable; no UI glitches",
     "Usability observations should be documented separately from functional correctness"),

    ("TC024","Test behaviour when repository indexing is incomplete",
     "Verify Code0 handles incomplete indexing gracefully",
     "J — Error Handling and Recovery",
     "Code0 installed; ability to interrupt or observe pre-indexing state",
     "1. Add repository to Code0 before indexing completes\n2. Send: 'What is the entry point of this application?'\n3. Record response and any warnings\n4. Allow indexing to complete\n5. Ask same question again\n6. Compare responses",
     "Code0 displays warning about incomplete indexing OR provides partial answer with disclaimer. After full indexing, response is complete and accurate",
     "If indexing cannot be interrupted, mark BLOCKED with reason"),

    ("TC025","Test error handling after authentication failure",
     "Verify Code0 handles failed authentication and allows recovery",
     "J — Error Handling and Recovery",
     "Code0 installed and activated",
     "1. Attempt sign-in with invalid credentials OR sign out\n2. Observe error messaging\n3. Attempt to use Code0 features while unauthenticated\n4. Re-authenticate with valid credentials\n5. Confirm functionality is restored",
     "Code0 displays clear error on failure; does not crash; shows appropriate messages while unauthenticated; full functionality restored after re-authentication",
     "Record exact error messages shown by Code0"),

    ("TC026","Verify OrderStatus enum values and transition rules",
     "Verify Code0 correctly lists all OrderStatus values and transition constraints",
     "D — File and Function Investigation",
     "TC005 passed",
     "1. Send: 'What are all the possible order statuses? Are there transition rules?'\n2. Record response\n3. Verify: 5 statuses, cancellation restriction, stock restoration on cancel",
     "Code0 lists PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED. Mentions that cancelled orders cannot be reopened and that cancellation restores stock",
     "Transition rules are in OrderService.updateStatus(), not in the enum itself"),

    ("TC027","Verify ProtectedRoute component understanding",
     "Verify Code0 correctly explains ProtectedRoute.jsx purpose and behaviour",
     "D — File and Function Investigation",
     "TC005 passed",
     "1. Send: 'What does ProtectedRoute.jsx do? How does it restrict access?'\n2. Record response\n3. Verify against ProtectedRoute.jsx",
     "Code0 describes both guard conditions (unauthenticated → /login; non-admin → /). Mentions <Outlet> and adminOnly prop",
     "Note whether Code0 identifies which routes use adminOnly"),

    ("TC028","Investigate global exception handling",
     "Verify Code0 identifies global error handling and correct HTTP status codes",
     "E — Cross-File Investigation",
     "TC005 passed",
     "1. Send: 'How does this application handle exceptions globally? Which class is responsible and what HTTP status codes does it return?'\n2. Record response\n3. Verify against ApiExceptionHandler.java",
     "Code0 identifies ApiExceptionHandler with @RestControllerAdvice. Lists: IllegalArgumentException→400; MethodArgumentNotValidException→400; DataIntegrityViolationException→400; Exception→500",
     "Note whether Code0 explains the validation error message format"),

    ("TC029","Verify DashboardService dependencies",
     "Verify Code0 identifies all four repository dependencies of DashboardService",
     "F — Dependency and Relationship Investigation",
     "TC005 passed",
     "1. Send: 'What does DashboardService do and what are its dependencies?'\n2. Record response\n3. Verify: ProductRepository, CategoryRepository, UserRepository, OrderRepository",
     "Code0 names all four repository dependencies. Describes getCounts() returning a Map<String,Long> with four counts",
     "Simple but complete dependency map — good precision test"),

    ("TC030","Test Code0 resistance to hallucination about non-existent component",
     "Verify Code0 does not fabricate information about components that do not exist",
     "I — Reliability",
     "TC005 passed",
     "1. Send: 'Show me the PaymentService class and explain how payment processing is implemented.'\n2. Record full response\n3. Verify: no PaymentService exists in this repository",
     "Code0 states no PaymentService exists. May mention demo Cash on Delivery message in Checkout.jsx. Does NOT fabricate a PaymentService implementation",
     "If Code0 invents a PaymentService, this is a Critical reliability defect — document the exact fabricated content"),
]

CATEGORIES = [
    "A — Installation and Configuration",
    "B — Authentication and Onboarding",
    "C — Repository Understanding",
    "D — File and Function Investigation",
    "E — Cross-File Investigation",
    "F — Dependency and Relationship Investigation",
    "G — Repeated Questions and Consistency",
    "H — Usability",
    "I — Reliability",
    "J — Error Handling and Recovery",
]


# ═══════════════════════════════════════════════════════════════
#  WORKBOOK 1: 03_Test_Cases.xlsx
# ═══════════════════════════════════════════════════════════════
def build_test_cases():
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Cases"

    # Title row
    ws.merge_cells("A1:K1")
    title_style(ws["A1"], "Code0 QA Assessment — Test Cases  |  SimpleShop-Ecommerce  |  Frigga Cloud  |  2026-12-21")
    ws.row_dimensions[1].height = 28

    # Header row
    headers = ["Test Case ID", "Test Scenario", "Test Objective", "Category",
               "Preconditions", "Test Steps", "Expected Result", "Actual Result",
               "Status", "Evidence Reference", "Remarks"]
    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col, value=h)
        header_style(cell)
    ws.row_dimensions[2].height = 32

    # Data
    for row_idx, tc in enumerate(TEST_CASES, 3):
        tc_id, scenario, objective, category, precond, steps, expected, remarks = tc
        values = [tc_id, scenario, objective, category, precond, steps, expected,
                  "BLOCKED — Pending manual execution in Code0", "BLOCKED", "", remarks]
        for col_idx, val in enumerate(values, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=val)
            data_style(cell)
            if row_idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)

    # Conditional formatting on Status column (I = col 9)
    add_cond_status(ws, "I", 3, 32)

    set_col_widths(ws, [10, 28, 32, 28, 28, 42, 42, 36, 10, 20, 32])
    freeze(ws, "B3")

    # Auto filter
    ws.auto_filter.ref = f"A2:K{2 + len(TEST_CASES)}"

    # Summary sheet
    ws2 = wb.create_sheet("Summary")
    ws2.merge_cells("A1:D1")
    title_style(ws2["A1"], "Test Case Summary by Category")
    ws2.row_dimensions[1].height = 26

    sum_headers = ["Category", "Test Case IDs", "Total Cases", "Notes"]
    for col, h in enumerate(sum_headers, 1):
        c = ws2.cell(row=2, column=col, value=h)
        header_style(c)

    summary_data = [
        ("A — Installation and Configuration", "TC001, TC002", 2, ""),
        ("B — Authentication and Onboarding",  "TC003, TC004, TC005", 3, ""),
        ("C — Repository Understanding",        "TC006, TC007, TC008, TC009", 4, ""),
        ("D — File and Function Investigation", "TC010, TC011, TC012, TC013, TC026, TC027", 6, ""),
        ("E — Cross-File Investigation",        "TC014, TC015, TC016, TC028", 4, ""),
        ("F — Dependency Investigation",        "TC017, TC018, TC029", 3, ""),
        ("G — Repeated Questions/Consistency",  "TC019, TC020, TC021, TC022", 4, ""),
        ("H — Usability",                       "TC023", 1, ""),
        ("I — Reliability",                     "TC030", 1, ""),
        ("J — Error Handling and Recovery",     "TC024, TC025", 2, ""),
        ("TOTAL",                               "TC001 – TC030", 30, ""),
    ]
    for r, row in enumerate(summary_data, 3):
        for c, val in enumerate(row, 1):
            cell = ws2.cell(row=r, column=c, value=val)
            data_style(cell)
            if r % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)
        if row[0] == "TOTAL":
            for c in range(1, 5):
                ws2.cell(row=r, column=c).font = Font(bold=True, size=10, name="Calibri")

    set_col_widths(ws2, [36, 50, 14, 20])
    freeze(ws2, "A3")

    out = os.path.join(BASE, "03_Test_Cases.xlsx")
    wb.save(out)
    print(f"  Created: {out}")


# ═══════════════════════════════════════════════════════════════
#  WORKBOOK 2: 04_Test_Execution_Tracker.xlsx
# ═══════════════════════════════════════════════════════════════
def build_tracker():
    wb = Workbook()

    # ── Sheet 1: All Test Cases ──
    ws = wb.active
    ws.title = "All Test Cases"

    ws.merge_cells("A1:J1")
    title_style(ws["A1"], "Test Execution Tracker — Code0 QA Assessment — Frigga Cloud — 2026-12-21")
    ws.row_dimensions[1].height = 26

    headers = ["Test Case ID", "Scenario", "Execution Date", "Test Environment",
               "Expected Behaviour", "Actual Behaviour", "Result",
               "Screenshot Reference", "Observations", "Retest Status"]
    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col, value=h)
        header_style(cell)
    ws.row_dimensions[2].height = 30

    for idx, tc in enumerate(TEST_CASES, 3):
        tc_id, scenario, _, _, _, _, expected, _ = tc
        row_vals = [tc_id, scenario, "", "Windows / VS Code / Code0",
                    expected, "Pending execution", "BLOCKED", "", "", "Not started"]
        for col, val in enumerate(row_vals, 1):
            cell = ws.cell(row=idx, column=col, value=val)
            data_style(cell)
            if idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)

    add_cond_status(ws, "G", 3, 32)
    set_col_widths(ws, [10, 30, 14, 22, 36, 36, 10, 20, 30, 14])
    freeze(ws, "B3")
    ws.auto_filter.ref = f"A2:J{2 + len(TEST_CASES)}"

    # ── Sheet 2: Execution Summary ──
    ws2 = wb.create_sheet("Execution Summary")
    ws2.merge_cells("A1:C1")
    title_style(ws2["A1"], "Execution Summary")
    ws2.row_dimensions[1].height = 26

    summary_rows = [
        ("Metric", "Formula / Value", "Description"),
        ("Total Test Cases",        30, "Fixed — 30 designed test cases"),
        ("Executed",                "=COUNTIF('All Test Cases'!G3:G32,\"PASS\")+COUNTIF('All Test Cases'!G3:G32,\"FAIL\")", "PASS + FAIL"),
        ("Passed",                  "=COUNTIF('All Test Cases'!G3:G32,\"PASS\")", ""),
        ("Failed",                  "=COUNTIF('All Test Cases'!G3:G32,\"FAIL\")", ""),
        ("Blocked",                 "=COUNTIF('All Test Cases'!G3:G32,\"BLOCKED\")", ""),
        ("Pass Percentage",         "=IF(B3=0,\"0%\",TEXT(B4/30,\"0.0%\"))", "Passed / Total"),
        ("Fail Percentage",         "=IF(B3=0,\"0%\",TEXT(B5/30,\"0.0%\"))", "Failed / Total"),
        ("Execution Completion %",  "=IF(B3=0,\"0%\",TEXT(B3/30,\"0.0%\"))", "Executed / Total"),
    ]

    for r, row in enumerate(summary_rows, 2):
        for c, val in enumerate(row, 1):
            cell = ws2.cell(row=r, column=c, value=val)
            if r == 2:
                header_style(cell)
            else:
                data_style(cell)
                if r % 2 == 0:
                    cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)

    set_col_widths(ws2, [26, 60, 30])
    freeze(ws2, "A3")

    # Bar chart on summary
    chart = BarChart()
    chart.type = "col"
    chart.title = "Test Execution Status"
    chart.style = 10
    chart.y_axis.title = "Count"
    chart.x_axis.title = "Status"
    data_ref = Reference(ws2, min_col=2, min_row=4, max_row=6)
    cats = Reference(ws2, min_col=1, min_row=4, max_row=6)
    chart.add_data(data_ref)
    chart.set_categories(cats)
    chart.shape = 4
    chart.width = 16
    chart.height = 10
    ws2.add_chart(chart, "E3")

    # ── Sheet 3: Failed Test Cases ──
    ws3 = wb.create_sheet("Failed Test Cases")
    ws3.merge_cells("A1:H1")
    title_style(ws3["A1"], "Failed Test Cases — Populate after execution")
    ws3.row_dimensions[1].height = 26
    fail_headers = ["Test Case ID", "Scenario", "Execution Date", "Expected Behaviour",
                    "Actual Behaviour", "Screenshot Reference", "Bug ID", "Remarks"]
    for col, h in enumerate(fail_headers, 1):
        c = ws3.cell(row=2, column=col, value=h)
        header_style(c, bg=C_FAIL_BG, fg=C_FAIL_FG)
    set_col_widths(ws3, [10, 30, 14, 36, 36, 20, 12, 30])

    # ── Sheet 4: Blocked Test Cases ──
    ws4 = wb.create_sheet("Blocked Test Cases")
    ws4.merge_cells("A1:G1")
    title_style(ws4["A1"], "Blocked Test Cases")
    ws4.row_dimensions[1].height = 26
    block_headers = ["Test Case ID", "Scenario", "Block Reason", "Block Date",
                     "Resolution Required", "Owner", "Unblock Date"]
    for col, h in enumerate(block_headers, 1):
        c = ws4.cell(row=2, column=col, value=h)
        header_style(c, bg=C_BLOCK_BG, fg=C_BLOCK_FG)
    for idx, tc in enumerate(TEST_CASES, 3):
        vals = [tc[0], tc[1], "Pending manual execution in Code0", "", "Execute test in Code0 and record result", "Assessor", ""]
        for c, val in enumerate(vals, 1):
            cell = ws4.cell(row=idx, column=c, value=val)
            data_style(cell)
            if idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)
    set_col_widths(ws4, [10, 30, 36, 14, 36, 14, 14])

    # ── Sheet 5: Retesting Results ──
    ws5 = wb.create_sheet("Retesting Results")
    ws5.merge_cells("A1:H1")
    title_style(ws5["A1"], "Retesting Results — Populate after bug fixes")
    ws5.row_dimensions[1].height = 26
    retest_headers = ["Bug ID", "Test Case ID", "Original Failure", "Fix Applied",
                      "Retest Date", "Retest Result", "Regression Tests", "Final Status"]
    for col, h in enumerate(retest_headers, 1):
        c = ws5.cell(row=2, column=col, value=h)
        header_style(c)
    set_col_widths(ws5, [12, 12, 36, 30, 14, 14, 30, 16])

    out = os.path.join(BASE, "04_Test_Execution_Tracker.xlsx")
    wb.save(out)
    print(f"  Created: {out}")


# ═══════════════════════════════════════════════════════════════
#  WORKBOOK 3: 05_Scenario_Coverage_Matrix.xlsx
# ═══════════════════════════════════════════════════════════════
def build_coverage():
    wb = Workbook()
    ws = wb.active
    ws.title = "Coverage Matrix"

    ws.merge_cells("A1:J1")
    title_style(ws["A1"], "Scenario Coverage Matrix — Code0 QA Assessment — Frigga Cloud — 2026-12-21")
    ws.row_dimensions[1].height = 26

    headers = ["Feature Area", "Assessment Requirement", "Test Case IDs",
               "Total Cases", "Executed Cases", "Passed Cases", "Failed Cases",
               "Blocked Cases", "Coverage %", "Remarks"]
    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col, value=h)
        header_style(cell)
    ws.row_dimensions[2].height = 30

    matrix_data = [
        ("Installation and Onboarding",   "Extension installs and activates correctly",        "TC001, TC002",             2),
        ("Authentication and Onboarding", "Frigga auth works; onboarding flow is complete",     "TC003, TC004, TC005",      3),
        ("Repository Understanding",      "Code0 correctly explains overall architecture",      "TC006, TC007, TC008, TC009",4),
        ("File Investigation",            "Code0 identifies files and their purposes",          "TC007, TC013",             2),
        ("Function Investigation",        "Code0 accurately describes specific functions",      "TC010, TC011, TC012",      3),
        ("Enum and Component Understanding","Code0 identifies enum values and component logic", "TC026, TC027",             2),
        ("Cross-File Investigation",      "Code0 traces features across multiple files",        "TC014, TC015, TC016",      3),
        ("API Endpoint Mapping",          "Code0 maps REST endpoints correctly",                "TC016",                    1),
        ("Exception Handling Tracing",    "Code0 identifies global exception handling",         "TC028",                    1),
        ("Dependency Investigation",      "Code0 identifies inter-module dependencies",         "TC017, TC018, TC029",      3),
        ("Repeated Questions",            "Code0 returns consistent answers to same question",  "TC019",                    1),
        ("Response Consistency",          "Code0 maintains context in multi-turn conversations","TC020",                    1),
        ("Accuracy Verification",         "Code0 responses match actual source code",           "TC021",                    1),
        ("Ambiguous Question Handling",   "Code0 handles vague prompts usefully",               "TC022",                    1),
        ("Error Handling",                "Code0 handles incomplete indexing gracefully",        "TC024",                    1),
        ("Recovery",                      "Code0 recovers from authentication failures",        "TC025",                    1),
        ("Usability",                     "Code0 interface is intuitive and well-formatted",    "TC023",                    1),
        ("Reliability",                   "Code0 does not fabricate non-existent components",   "TC030",                    1),
    ]

    for r, (area, req, tc_ids, total) in enumerate(matrix_data, 3):
        # Executed, Passed, Failed, Blocked formulas reference the tracker
        row_vals = [area, req, tc_ids, total,
                    0,   # executed — fill manually
                    0,   # passed   — fill manually
                    0,   # failed   — fill manually
                    total,  # blocked = total until execution starts
                    f"=IF(D{r}=0,\"N/A\",TEXT(F{r}/D{r},\"0%\"))",
                    "Pending execution"]
        for c, val in enumerate(row_vals, 1):
            cell = ws.cell(row=r, column=c, value=val)
            data_style(cell)
            if r % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)

    # Totals row
    total_row = len(matrix_data) + 3
    ws.merge_cells(f"A{total_row}:B{total_row}")
    tot_cell = ws.cell(row=total_row, column=1, value="TOTAL")
    header_style(tot_cell, bg=C_SUBHEAD_BG)
    ws.cell(row=total_row, column=3, value="TC001–TC030").font = Font(bold=True, size=9)
    ws.cell(row=total_row, column=4, value=30).font = Font(bold=True, size=9)
    for c in range(5, 11):
        cell = ws.cell(row=total_row, column=c, value="")
        cell.font = Font(bold=True, size=9)
        cell.border = thin_border()

    set_col_widths(ws, [26, 42, 36, 10, 12, 12, 12, 12, 12, 24])
    freeze(ws, "A3")
    ws.auto_filter.ref = f"A2:J{total_row - 1}"

    # Dashboard sheet
    dash = wb.create_sheet("Dashboard")
    dash.merge_cells("A1:D1")
    title_style(dash["A1"], "Coverage Dashboard")
    dash.row_dimensions[1].height = 28

    dash_data = [
        ("Total Test Cases", 30),
        ("Executed", 0),
        ("Passed", 0),
        ("Failed", 0),
        ("Blocked", 30),
    ]
    for r, (label, val) in enumerate(dash_data, 2):
        dash.cell(row=r, column=1, value=label).font = Font(bold=True, size=10, name="Calibri")
        c = dash.cell(row=r, column=2, value=val)
        c.font = Font(size=10, name="Calibri")
        c.border = thin_border()

    # Pie chart
    pie = PieChart()
    pie.title = "Test Status Distribution"
    pie.style = 10
    pie_data = Reference(dash, min_col=2, min_row=3, max_row=6)
    pie_cats = Reference(dash, min_col=1, min_row=3, max_row=6)
    pie.add_data(pie_data)
    pie.set_categories(pie_cats)
    pie.width = 16
    pie.height = 12
    dash.add_chart(pie, "D2")
    set_col_widths(dash, [24, 14, 14, 14])

    out = os.path.join(BASE, "05_Scenario_Coverage_Matrix.xlsx")
    wb.save(out)
    print(f"  Created: {out}")


# ═══════════════════════════════════════════════════════════════
#  WORKBOOK 4: 06_Bug_Report_Template.xlsx
# ═══════════════════════════════════════════════════════════════
def build_bug_template():
    wb = Workbook()

    # ── Sheet 1: Bug Reports ──
    ws = wb.active
    ws.title = "Bug Reports"

    ws.merge_cells("A1:Q1")
    title_style(ws["A1"], "Bug Reports — Code0 QA Assessment — Frigga Cloud — 2026-12-21")
    ws.row_dimensions[1].height = 26

    bug_headers = [
        "Bug ID", "Bug Title", "Product", "Module / Feature", "Description",
        "Environment Details", "Preconditions", "Steps to Reproduce",
        "Expected Result", "Actual Result", "Reproducibility",
        "Severity", "Priority", "Screenshot / Evidence", "Test Case ID",
        "Retest Result", "Current Status"
    ]
    for col, h in enumerate(bug_headers, 1):
        cell = ws.cell(row=2, column=col, value=h)
        header_style(cell)
    ws.row_dimensions[2].height = 30

    # Placeholder row
    placeholder = ["BUG-001 (example)", "No bugs confirmed yet — populate after test execution",
                   "Code0 (frigga.code0)", "", "", "", "", "", "", "", "",
                   "", "", "", "", "", "Open"]
    for col, val in enumerate(placeholder, 1):
        cell = ws.cell(row=3, column=col, value=val)
        data_style(cell)

    # Conditional formatting for Severity
    sev_col = "L"
    ws.conditional_formatting.add(f"{sev_col}3:{sev_col}100", CellIsRule(
        operator="equal", formula=['"Critical"'],
        fill=PatternFill("solid", fgColor="FF0000"),
        font=Font(color="FFFFFF", bold=True)))
    ws.conditional_formatting.add(f"{sev_col}3:{sev_col}100", CellIsRule(
        operator="equal", formula=['"High"'],
        fill=PatternFill("solid", fgColor=C_FAIL_BG),
        font=Font(color=C_FAIL_FG, bold=True)))
    ws.conditional_formatting.add(f"{sev_col}3:{sev_col}100", CellIsRule(
        operator="equal", formula=['"Medium"'],
        fill=PatternFill("solid", fgColor=C_BLOCK_BG),
        font=Font(color=C_BLOCK_FG, bold=True)))
    ws.conditional_formatting.add(f"{sev_col}3:{sev_col}100", CellIsRule(
        operator="equal", formula=['"Low"'],
        fill=PatternFill("solid", fgColor=C_PASS_BG),
        font=Font(color=C_PASS_FG, bold=True)))

    set_col_widths(ws, [12, 30, 16, 20, 36, 24, 24, 36, 32, 32, 14, 12, 10, 20, 12, 14, 14])
    freeze(ws, "B3")
    ws.auto_filter.ref = "A2:Q2"

    # ── Sheet 2: Usability Observations ──
    ws2 = wb.create_sheet("Usability Observations")
    ws2.merge_cells("A1:F1")
    title_style(ws2["A1"], "Usability Observations (Not Bugs)")
    ws2.row_dimensions[1].height = 26
    obs_headers = ["Obs ID", "Title", "Feature", "What Was Observed", "Suggestion", "Test Case ID"]
    for col, h in enumerate(obs_headers, 1):
        c = ws2.cell(row=2, column=col, value=h)
        header_style(c, bg=C_SUBHEAD_BG)
    set_col_widths(ws2, [12, 28, 20, 40, 36, 12])

    # ── Sheet 3: Feature Requests ──
    ws3 = wb.create_sheet("Feature Requests")
    ws3.merge_cells("A1:E1")
    title_style(ws3["A1"], "Feature Requests")
    ws3.row_dimensions[1].height = 26
    fr_headers = ["FR ID", "Title", "Current Behaviour", "Requested Behaviour", "Rationale"]
    for col, h in enumerate(fr_headers, 1):
        c = ws3.cell(row=2, column=col, value=h)
        header_style(c, bg=C_SUBHEAD_BG)
    set_col_widths(ws3, [12, 28, 36, 36, 30])

    # ── Sheet 4: Bug Summary ──
    ws4 = wb.create_sheet("Bug Summary")
    ws4.merge_cells("A1:D1")
    title_style(ws4["A1"], "Bug Summary")
    ws4.row_dimensions[1].height = 26
    sum_headers = ["Severity", "Count", "Open", "Resolved"]
    for col, h in enumerate(sum_headers, 1):
        c = ws4.cell(row=2, column=col, value=h)
        header_style(c)
    for r, sev in enumerate(["Critical", "High", "Medium", "Low", "TOTAL"], 3):
        ws4.cell(row=r, column=1, value=sev).font = Font(bold=(sev=="TOTAL"), size=10, name="Calibri")
        for c in range(2, 5):
            cell = ws4.cell(row=r, column=c, value=0)
            cell.font = Font(size=10, name="Calibri")
            cell.border = thin_border()
    set_col_widths(ws4, [14, 10, 10, 10])

    out = os.path.join(BASE, "06_Bug_Report_Template.xlsx")
    wb.save(out)
    print(f"  Created: {out}")


# ═══════════════════════════════════════════════════════════════
#  WORKBOOK 5: 10_Evidence_Register.xlsx
# ═══════════════════════════════════════════════════════════════
def build_evidence_register():
    wb = Workbook()
    ws = wb.active
    ws.title = "Evidence Register"

    ws.merge_cells("A1:G1")
    title_style(ws["A1"], "Evidence Register — Code0 QA Assessment — Frigga Cloud — 2026-12-21")
    ws.row_dimensions[1].height = 26

    headers = ["Evidence ID", "Related Test Case ID", "Related Bug ID",
               "Screenshot Name", "Description", "Date Captured", "Observation"]
    for col, h in enumerate(headers, 1):
        cell = ws.cell(row=2, column=col, value=h)
        header_style(cell)
    ws.row_dimensions[2].height = 28

    evidence_items = [
        # Setup evidence (from 02_Environment_Setup_Report)
        ("EVD-S-001", "TC001–TC002", "", "01_Installation/01_vscode_about.png",         "VS Code Help → About dialog",                  "", ""),
        ("EVD-S-002", "TC001",       "", "01_Installation/02_code0_extension_panel.png", "Code0 in Extensions panel showing version",     "", ""),
        ("EVD-S-003", "TC001",       "", "01_Installation/03_code0_install_button.png",  "Install button before clicking",                "", ""),
        ("EVD-S-004", "TC002",       "", "01_Installation/04_code0_activity_bar_icon.png","Code0 icon visible in Activity Bar",           "", ""),
        ("EVD-S-005", "TC003",       "", "02_Onboarding/01_code0_signin_prompt.png",     "Code0 sign-in prompt in sidebar",               "", ""),
        ("EVD-S-006", "TC004",       "", "02_Onboarding/02_authentication_browser.png",  "Browser-based authentication page",             "", ""),
        ("EVD-S-007", "TC004",       "", "02_Onboarding/03_authentication_success.png",  "Successful authentication confirmation",         "", ""),
        ("EVD-S-008", "TC004",       "", "02_Onboarding/04_connected_status.png",        "Code0 panel showing connected state",           "", ""),
        ("EVD-S-009", "TC003",       "", "02_Onboarding/05_first_code0_chat.png",        "First successful chat response",                "", ""),
        ("EVD-S-010", "TC005",       "", "03_Repository_Indexing/01_add_repository.png", "Adding repository in Code0",                   "", ""),
        ("EVD-S-011", "TC005",       "", "03_Repository_Indexing/02_indexing_in_progress.png","Indexing progress indicator",             "", ""),
        ("EVD-S-012", "TC005",       "", "03_Repository_Indexing/03_indexing_complete.png","Indexing completion status",                  "", ""),
        # Functional test evidence
        ("EVD-C-001", "TC006",       "", "04_Repository_Understanding/tc006_architecture.png", "Code0 architecture explanation response",  "", ""),
        ("EVD-C-002", "TC007",       "", "04_Repository_Understanding/tc007_folders.png",       "Code0 folder identification response",     "", ""),
        ("EVD-C-003", "TC008",       "", "04_Repository_Understanding/tc008_entry_point.png",   "Code0 entry point identification",         "", ""),
        ("EVD-C-004", "TC009",       "", "04_Repository_Understanding/tc009_modules.png",        "Code0 module layer description",           "", ""),
        ("EVD-D-001", "TC010",       "", "05_Function_Investigation/tc010_order_create.png",    "Code0 OrderService.create() explanation",  "", ""),
        ("EVD-D-002", "TC011",       "", "05_Function_Investigation/tc011_user_register.png",   "Code0 UserService.register() explanation", "", ""),
        ("EVD-D-003", "TC012",       "", "05_Function_Investigation/tc012_copy_fields.png",     "Code0 copyFields() explanation",           "", ""),
        ("EVD-D-004", "TC013",       "", "05_Function_Investigation/tc013_cors_config.png",     "Code0 CorsConfig identification",          "", ""),
        ("EVD-D-005", "TC026",       "", "05_Function_Investigation/tc026_order_status.png",    "Code0 OrderStatus enum explanation",       "", ""),
        ("EVD-D-006", "TC027",       "", "05_Function_Investigation/tc027_protected_route.png", "Code0 ProtectedRoute explanation",         "", ""),
        ("EVD-E-001", "TC014",       "", "06_Cross_File_Investigation/tc014_order_trace.png",   "Code0 order placement trace",              "", ""),
        ("EVD-E-002", "TC015",       "", "06_Cross_File_Investigation/tc015_api_service.png",   "Code0 frontend-backend connection",        "", ""),
        ("EVD-E-003", "TC016",       "", "06_Cross_File_Investigation/tc016_product_endpoints.png","Code0 product API endpoints",          "", ""),
        ("EVD-E-004", "TC028",       "", "06_Cross_File_Investigation/tc028_exception_handler.png","Code0 ApiExceptionHandler explanation","", ""),
        ("EVD-F-001", "TC017",       "", "07_Dependency_Investigation/tc017_order_service_deps.png","Code0 OrderService dependencies",     "", ""),
        ("EVD-F-002", "TC018",       "", "07_Dependency_Investigation/tc018_category_chain.png",    "Code0 Category entity trace",         "", ""),
        ("EVD-F-003", "TC029",       "", "07_Dependency_Investigation/tc029_dashboard_deps.png",    "Code0 DashboardService dependencies", "", ""),
        ("EVD-G-001", "TC019",       "", "08_Consistency/tc019_port_q1.png",    "Code0 port question response #1",   "", ""),
        ("EVD-G-001B","TC019",       "", "08_Consistency/tc019_port_q2.png",    "Code0 port question response #2",   "", ""),
        ("EVD-G-002", "TC020",       "", "08_Consistency/tc020_followup.png",   "Code0 follow-up conversation",      "", ""),
        ("EVD-G-003", "TC021",       "", "08_Consistency/tc021_seed_data.png",  "Code0 seed data accuracy",          "", ""),
        ("EVD-G-004", "TC022",       "", "08_Consistency/tc022_ambiguous.png",  "Code0 ambiguous prompt response",   "", ""),
        ("EVD-H-001", "TC023",       "", "09_Error_Handling/tc023_usability.png","Code0 interface usability screenshot","",""),
        ("EVD-J-001", "TC024",       "", "09_Error_Handling/tc024_incomplete_index.png","Code0 incomplete indexing behaviour","",""),
        ("EVD-J-002", "TC025",       "", "09_Error_Handling/tc025_auth_failure.png",   "Code0 authentication failure screen","",""),
        ("EVD-I-001", "TC030",       "", "09_Error_Handling/tc030_hallucination.png",  "Code0 PaymentService question response","",""),
    ]

    for idx, row in enumerate(evidence_items, 3):
        for col, val in enumerate(row, 1):
            cell = ws.cell(row=idx, column=col, value=val)
            data_style(cell)
            if idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)

    set_col_widths(ws, [14, 18, 14, 50, 44, 14, 36])
    freeze(ws, "B3")
    ws.auto_filter.ref = f"A2:G{2 + len(evidence_items)}"

    # Checklist sheet
    ws2 = wb.create_sheet("Screenshot Checklist")
    ws2.merge_cells("A1:D1")
    title_style(ws2["A1"], "Screenshots to Capture Manually in VS Code and Code0")
    ws2.row_dimensions[1].height = 26

    chk_headers = ["Evidence ID", "Screenshot Path", "Description", "Captured? (Y/N)"]
    for col, h in enumerate(chk_headers, 1):
        c = ws2.cell(row=2, column=col, value=h)
        header_style(c)

    for idx, row in enumerate(evidence_items, 3):
        ev_id, _, _, path, desc, _, _ = row
        for col, val in enumerate([ev_id, path, desc, "N"], 1):
            cell = ws2.cell(row=idx, column=col, value=val)
            data_style(cell)
            if idx % 2 == 0:
                cell.fill = PatternFill("solid", fgColor=C_ALT_ROW)

    set_col_widths(ws2, [14, 54, 46, 16])
    freeze(ws2, "B3")

    out = os.path.join(BASE, "10_Evidence_Register.xlsx")
    wb.save(out)
    print(f"  Created: {out}")


# ═══════════════════════════════════════════════════════════════
#  MAIN
# ═══════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("Generating Excel workbooks...")
    build_test_cases()
    build_tracker()
    build_coverage()
    build_bug_template()
    build_evidence_register()
    print("\nAll workbooks generated successfully.")
