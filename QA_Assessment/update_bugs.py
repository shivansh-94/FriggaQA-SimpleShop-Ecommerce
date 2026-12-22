"""
update_bugs.py  — patches 06_Bug_Report_Template.xlsx with confirmed bugs.
Run after adding entries to BUGS list below.
"""
import os
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

BASE = os.path.dirname(os.path.abspath(__file__))

BUGS = [
    # (ID, Title, Product, Module, Description, Environment, Preconditions,
    #  Steps, Expected, Actual, Reproducibility, Severity, Priority,
    #  Screenshot, TestCaseID, RetestResult, Status)
    (
        "BUG-001",
        "Code0 fabricates non-existent folders (.github, modernize) and misclassifies Evidence/ as top-level",
        "Code0 (frigga.code0)",
        "Repository Understanding — Folder Identification",
        "When asked to list top-level folders, Code0 returned .github/ and modernize/ which do not exist, and listed Evidence/ as top-level (it is QA_Assessment/Evidence/). Fabricated entries had plausible-sounding descriptions.",
        "Windows / VS Code / Code0 / SimpleShop-Ecommerce branch main commit dd6ff29",
        "Code0 installed, authenticated, repository fully indexed",
        "1. Open Code0 chat\n2. Send: 'List all top-level folders in this repository and describe the purpose of each one.'\n3. Compare against actual repo root",
        "Lists only real items: backend/, frontend/, database/, .gitignore, QA_Assessment/, README.md, Code0_QA_Assessment_Workbook.xlsx",
        "Also listed .github/ (fabricated), modernize/ (fabricated), Evidence/ as top-level (wrong — it is inside QA_Assessment/)",
        "Observed once — awaiting reproduction",
        "High",
        "P1",
        "EVD-C-002 — tc007_folders.png",
        "TC007",
        "Pending",
        "Open"
    ),
]

def _border():
    s = Side(style="thin", color="B4C6E7")
    return Border(left=s, right=s, top=s, bottom=s)

def _cell(ws, row, col, value, bold=False, bg=None, fg="000000"):
    c = ws.cell(row=row, column=col, value=value)
    c.font = Font(bold=bold, color=fg, size=9, name="Calibri")
    c.alignment = Alignment(vertical="top", wrap_text=True)
    c.border = _border()
    if bg:
        c.fill = PatternFill("solid", fgColor=bg)
    return c

SEV_COLORS = {
    "Critical": ("FF0000", "FFFFFF"),
    "High":     ("FFC7CE", "9C0006"),
    "Medium":   ("FFEB9C", "9C6500"),
    "Low":      ("C6EFCE", "276221"),
}

def patch_bugs():
    path = os.path.join(BASE, "06_Bug_Report_Template.xlsx")
    wb = load_workbook(path)
    ws = wb["Bug Reports"]

    # Find first empty data row
    start_row = 3
    for r in range(3, ws.max_row + 10):
        if ws.cell(row=r, column=1).value is None:
            start_row = r
            break

    for offset, bug in enumerate(BUGS):
        row = start_row + offset
        for col, val in enumerate(bug, 1):
            bg = None
            fg = "000000"
            if col == 12:  # Severity
                bg, fg = SEV_COLORS.get(val, (None, "000000"))
            _cell(ws, row, col, val, bg=bg, fg=fg)

    # Update Bug Summary sheet
    ws2 = wb["Bug Summary"]
    counts = {"Critical": 0, "High": 0, "Medium": 0, "Low": 0}
    for bug in BUGS:
        sev = bug[11]
        if sev in counts:
            counts[sev] += 1

    sev_rows = {"Critical": 3, "High": 4, "Medium": 5, "Low": 6, "TOTAL": 7}
    total = 0
    for sev, count in counts.items():
        r = sev_rows[sev]
        ws2.cell(row=r, column=2).value = count
        total += count
    ws2.cell(row=sev_rows["TOTAL"], column=2).value = total

    wb.save(path)
    print(f"  Patched: {path}")

if __name__ == "__main__":
    patch_bugs()
    print("Done.")
