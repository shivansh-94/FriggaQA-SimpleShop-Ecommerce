# 06 — Bug Reports
**Product Under Test:** Code0 (CodeZero) VS Code Extension by Frigga Cloud  
**Testing Repository:** SimpleShop-Ecommerce  
**Document Version:** 1.0  
**Date:** 2026-12-21  
**Prepared by:** QA Analyst (Software Test Engineer Intern — Frigga Cloud Assessment)

---

## Important Notice

> No bugs have been confirmed at this stage.  
> All test cases are marked BLOCKED — Pending manual execution in Code0.  
> This document will be updated as tests are executed and defects are reproduced.  
>  
> **Rules applied:**  
> - A defect is only reported after it is independently reproduced at least once.  
> - A difference between a Code0 response and the source code is investigated before classification.  
> - A single ambiguous prompt result is not sufficient to log a bug.  
> - Usability observations are logged separately from functional defects.

---

## Severity Definitions

| Severity | Definition |
|---|---|
| Critical | Causes complete failure of a core feature; application unusable; data fabrication |
| High | Major feature is broken or produces consistently incorrect results |
| Medium | Feature works but produces partially incorrect or inconsistent results |
| Low | Minor cosmetic issue, wording problem, or non-critical inconsistency |

## Priority Definitions

| Priority | Definition |
|---|---|
| P0 | Must fix immediately — blocks testing or core functionality |
| P1 | Must fix before release |
| P2 | Should fix in the next release |
| P3 | Nice to fix when resources allow |

---

## Confirmed Defects

---

### BUG-001 — Code0 Fabricates Non-Existent Top-Level Folders

| Field | Detail |
|---|---|
| **Bug ID** | BUG-001 |
| **Bug Title** | Code0 fabricates non-existent top-level folders (.github, modernize) and misclassifies a nested folder (Evidence/) as top-level |
| **Product** | Code0 (frigga.code0) |
| **Module / Feature** | Repository Understanding — Folder and File Identification |
| **Description** | When asked to list top-level folders in SimpleShop-Ecommerce, Code0 returned eight items. Three are factually incorrect: `.github/` does not exist in this repository; `modernize/` does not exist in this repository; `Evidence/` is not a top-level folder — it is a subdirectory inside `QA_Assessment/`. Fabricated entries were given plausible-sounding purpose descriptions, making them harder to detect without independent source verification. |
| **Environment** | Windows / VS Code / Code0 (frigga.code0) / SimpleShop-Ecommerce — branch main, commit dd6ff29 |
| **Preconditions** | Code0 installed, authenticated, SimpleShop-Ecommerce repository fully indexed |
| **Steps to Reproduce** | 1. Open Code0 chat with SimpleShop-Ecommerce indexed. 2. Send: "List all top-level folders in this repository and describe the purpose of each one." 3. Compare the response against the actual directory listing of the repository root. |
| **Expected Result** | Code0 lists only real top-level items: `backend/`, `frontend/`, `database/`, `.gitignore`, `QA_Assessment/`, `README.md`, `Code0_QA_Assessment_Workbook.xlsx` |
| **Actual Result** | Code0 additionally listed `.github/` (does not exist), `modernize/` (does not exist), and `Evidence/` as a top-level folder (it is `QA_Assessment/Evidence/`) — with invented descriptions for each |
| **Reproducibility** | Observed once — requires one additional reproduction to formally confirm |
| **Severity** | **High** — fabricated file structure information directly contradicts Code0's core value proposition of accurate repository understanding |
| **Priority** | **P1** |
| **Screenshot / Evidence** | EVD-C-002 — `Evidence/04_Repository_Understanding/tc007_folders.png` |
| **Test Case ID** | TC007 |
| **Retest Result** | Pending |
| **Current Status** | Open — Awaiting reproduction confirmation |

---

## Bug Report Template (for each defect found)

```
Bug ID         : BUG-XXX
Bug Title      : 
Product        : Code0 (frigga.code0)
Module/Feature : 
Description    : 

Environment    :
  OS           : Windows [version]
  VS Code      : [version]
  Code0        : [version]

Preconditions  : 

Steps to Reproduce:
  1. 
  2. 
  3. 

Expected Result  : 
Actual Result    : 
Reproducibility  : Always / Intermittent / Rarely
Severity         : Critical / High / Medium / Low
Priority         : P0 / P1 / P2 / P3
Screenshot       : [Evidence ID]
Test Case ID     : TC0XX
Retest Result    : Pending
Current Status   : Open / In Progress / Resolved / Closed
```

---

## Usability Observations (Not Bugs)

*No usability observations recorded yet. This section will be populated after test execution.*

### Template for Usability Observations

```
OBS-ID   : OBS-XXX
Title    : 
Feature  : 
Observed : 
Suggestion: 
Test Case: TC0XX
```

---

## Feature Requests (Not Bugs)

*No feature requests recorded yet.*

### Template for Feature Requests

```
FR-ID     : FR-XXX
Title     : 
Feature   : 
Current   : 
Requested : 
Rationale : 
```

---

## Bug Summary Table

| Bug ID | Title | Severity | Priority | Status | Test Case ID | Evidence |
|---|---|---|---|---|---|---|
| BUG-001 | Code0 fabricates non-existent folders (.github, modernize) and misclassifies Evidence/ as top-level | High | P1 | Open | TC007 | EVD-C-002 |

---

*End of Bug Reports*
