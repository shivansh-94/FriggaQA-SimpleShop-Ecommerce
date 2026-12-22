# 02 — Environment and Setup Report
**Assessment:** Frigga Cloud — Code0 (CodeZero) VS Code Extension  
**Product Under Test:** Code0 by Frigga Cloud  
**Marketplace:** https://marketplace.visualstudio.com/items?itemName=frigga.code0  
**Documentation:** https://www.frigga.cloud/docs/code0/install-and-connect  
**Testing Repository:** SimpleShop-Ecommerce — https://github.com/shivansh-94/FriggaQA-SimpleShop-Ecommerce  
**Report Date:** 2026-12-21  
**Prepared by:** QA Analyst (Software Test Engineer Intern — Frigga Cloud Assessment)

---

## 1. Operating System

| Field | Value |
|---|---|
| Operating System | Windows |
| Platform | win32 |
| Shell | PowerShell |
| Home Directory | C:\Users\shiva |

> **[MANUAL PLACEHOLDER — OS_VERSION]**  
> Run `winver` in the Run dialog (Win+R) to confirm the exact Windows edition and build number.  
> Example: Windows 11 Home, Version 23H2, OS Build 22631.xxxx

---

## 2. Visual Studio Code

| Field | Value |
|---|---|
| IDE | Visual Studio Code |
| Installation Path | *(confirm via Help → About in VS Code)* |
| Version | **[MANUAL PLACEHOLDER — VSCODE_VERSION]** |

> **How to confirm:** In VS Code, open **Help → About**.  
> Record the full version string, e.g.: `Version: 1.95.3 (user setup) — Commit: xxxx`

**Screenshot required:** `Evidence/01_Installation/01_vscode_about.png`

---

## 3. Code0 Extension

| Field | Value |
|---|---|
| Extension Name | Code0 |
| Publisher | Frigga |
| Extension ID | `frigga.code0` |
| Marketplace URL | https://marketplace.visualstudio.com/items?itemName=frigga.code0 |
| Installed Version | **[MANUAL PLACEHOLDER — CODE0_VERSION]** |
| Installation Status | **[MANUAL PLACEHOLDER — ACTIVE / ERROR]** |

> **How to confirm:** In VS Code, open **Extensions** panel (Ctrl+Shift+X).  
> Search for `Code0` or `frigga.code0`.  
> The installed version is shown below the extension name.

**Screenshot required:** `Evidence/01_Installation/02_code0_extension_panel.png`

---

## 4. Kiro AI Assistant

| Field | Value |
|---|---|
| Tool | Kiro AI Assistant |
| Role in this Assessment | QA documentation, analysis, independent source-code verification |
| Version | **[MANUAL PLACEHOLDER — KIRO_VERSION if applicable]** |
| Notes | Kiro is used exclusively as the QA documentation tool. Kiro has not executed any Code0 operations. All Code0 interactions must be performed manually by the assessor in VS Code. |

---

## 5. Repository Information

| Field | Value |
|---|---|
| Repository Name | SimpleShop-Ecommerce |
| Repository URL | https://github.com/shivansh-94/FriggaQA-SimpleShop-Ecommerce |
| Local Path | C:\Users\shiva\Downloads\SimpleShop-Ecommerce |
| Branch | main |
| Latest Commit Hash | dd6ff29 |
| Latest Commit Message | Reset project for fresh development |
| Total Commits (visible) | 3 (dd6ff29, 8df0a45, 19704a0) |

---

## 6. Supporting Runtime Environment

| Software | Required Version | Command to Check | Actual Version |
|---|---|---|---|
| Python | 3.x | `py --version` | 3.13.2 |
| openpyxl | 3.x | `pip show openpyxl` | 3.1.5 |
| Java | 17 | `java -version` | **[MANUAL PLACEHOLDER]** |
| Maven | 3.6.3+ | `mvn -version` | **[MANUAL PLACEHOLDER]** |
| Node.js | 24 LTS | `node -v` | **[MANUAL PLACEHOLDER]** |
| npm | — | `npm -v` | **[MANUAL PLACEHOLDER]** |
| MySQL | 8.x | `mysql --version` | **[MANUAL PLACEHOLDER]** |

> These runtime versions are required only to run the SimpleShop application itself, not to test Code0.  
> Code0 testing requires only VS Code + the Code0 extension + the opened repository.

---

## 7. Code0 Installation Procedure

The following steps describe how to install Code0 in Visual Studio Code.

### Step 1 — Open Extensions Panel
Press `Ctrl+Shift+X` or click the Extensions icon in the Activity Bar.

### Step 2 — Search for Code0
Type `Code0` or `frigga.code0` in the search bar.

### Step 3 — Select the Extension
Locate the extension published by **Frigga**. Confirm the publisher matches `frigga` before installing.

### Step 4 — Install
Click the **Install** button. Wait for the installation to complete.

### Step 5 — Confirm Activation
Check the Activity Bar (left sidebar) for the Code0 icon.  
If the extension requires a reload, click **Reload Required**.

**Screenshot required:** `Evidence/01_Installation/03_code0_install_button.png`  
**Screenshot required:** `Evidence/01_Installation/04_code0_activity_bar_icon.png`

---

## 8. Code0 Onboarding Procedure

Based on the product documentation at https://www.frigga.cloud/docs/code0/install-and-connect:

### Step 1 — Open Code0 Panel
Click the Code0 icon in the VS Code Activity Bar.

### Step 2 — Sign In / Connect to Frigga Cloud
Code0 requires authentication with a Frigga Cloud account.  
Click **Sign In** or **Connect** in the Code0 sidebar panel.

**Screenshot required:** `Evidence/02_Onboarding/01_code0_signin_prompt.png`

### Step 3 — Authenticate
Complete the Frigga Cloud authentication flow.  
This may open a browser window for OAuth or token-based authentication.

**Screenshot required:** `Evidence/02_Onboarding/02_authentication_browser.png`  
**Screenshot required:** `Evidence/02_Onboarding/03_authentication_success.png`

### Step 4 — Confirm Connected State
After authentication, the Code0 panel should show a connected or authenticated status.

**Screenshot required:** `Evidence/02_Onboarding/04_connected_status.png`

> **[MANUAL PLACEHOLDER — ONBOARDING_RESULT]**  
> Record here whether onboarding completed successfully, any errors encountered, and how they were resolved.

---

## 9. Repository Addition and Indexing

### Step 1 — Open Repository in VS Code
Confirm that `SimpleShop-Ecommerce` is open as the VS Code workspace.  
Use **File → Open Folder** and select `C:\Users\shiva\Downloads\SimpleShop-Ecommerce`.

### Step 2 — Add Repository to Code0
In the Code0 panel, locate the option to add or index a repository.  
Select the opened workspace or provide the repository path/URL.

**Screenshot required:** `Evidence/03_Repository_Indexing/01_add_repository.png`

### Step 3 — Monitor Indexing
Observe the indexing progress indicator in Code0.  
Indexing may take several minutes depending on repository size.

**Screenshot required:** `Evidence/03_Repository_Indexing/02_indexing_in_progress.png`

### Step 4 — Confirm Indexing Complete
Wait for the indexing status to show completion.

**Screenshot required:** `Evidence/03_Repository_Indexing/03_indexing_complete.png`

> **[MANUAL PLACEHOLDER — INDEXING_RESULT]**  
> Record here: duration of indexing, any warnings or errors during indexing, final status displayed by Code0.

---

## 10. AI Provider Configuration

> **[MANUAL PLACEHOLDER — AI_PROVIDER]**  
> Code0 may use an AI provider (e.g., OpenAI, Anthropic, or Frigga's own model).  
> Record here: which AI provider is used, whether an API key is required, and how it was configured.  
> Refer to: https://www.frigga.cloud/docs/code0/install-and-connect

---

## 11. First Successful Code0 Chat

After indexing, verify that Code0 can respond to a simple question about the repository.

**Test prompt to send in Code0:**  
> "What is the main entry point of this application?"

**Expected behaviour:** Code0 should identify `EcommerceApplication.java` and describe the `@SpringBootApplication` annotation and `main()` method.

> **[MANUAL PLACEHOLDER — FIRST_CHAT_RESULT]**  
> Paste the actual Code0 response here after executing the test.

**Screenshot required:** `Evidence/02_Onboarding/05_first_code0_chat.png`

---

## 12. Setup Errors and Resolutions

| # | Error Observed | Resolution | Status |
|---|---|---|---|
| 1 | **[MANUAL PLACEHOLDER]** | **[MANUAL PLACEHOLDER]** | Pending |
| 2 | **[MANUAL PLACEHOLDER]** | **[MANUAL PLACEHOLDER]** | Pending |

> Fill this table with any errors encountered during installation, authentication, or indexing, along with the steps taken to resolve them.  
> If no errors are encountered, record: "Installation and onboarding completed without errors."

---

## 13. Environment Setup Checklist

Before beginning test execution, confirm each item:

| # | Checklist Item | Status |
|---|---|---|
| 1 | Windows OS version confirmed | [ ] |
| 2 | VS Code version recorded | [ ] |
| 3 | Code0 extension installed | [ ] |
| 4 | Code0 extension version recorded | [ ] |
| 5 | Code0 Activity Bar icon visible | [ ] |
| 6 | Frigga Cloud account authenticated | [ ] |
| 7 | SimpleShop-Ecommerce repository opened in VS Code | [ ] |
| 8 | Repository indexed by Code0 | [ ] |
| 9 | Indexing status confirmed as complete | [ ] |
| 10 | First test chat sent and response received | [ ] |
| 11 | All screenshots captured and saved to Evidence folders | [ ] |

---

## 14. Screenshots Checklist

The following screenshots must be captured manually from VS Code and Code0 during setup.

| Evidence ID | Folder | File Name | Description | Status |
|---|---|---|---|---|
| EVD-S-001 | 01_Installation | 01_vscode_about.png | VS Code Help → About dialog | [ ] |
| EVD-S-002 | 01_Installation | 02_code0_extension_panel.png | Code0 in Extensions panel showing version | [ ] |
| EVD-S-003 | 01_Installation | 03_code0_install_button.png | Install button before clicking | [ ] |
| EVD-S-004 | 01_Installation | 04_code0_activity_bar_icon.png | Code0 icon visible in Activity Bar | [ ] |
| EVD-S-005 | 02_Onboarding | 01_code0_signin_prompt.png | Code0 sign-in prompt in sidebar | [ ] |
| EVD-S-006 | 02_Onboarding | 02_authentication_browser.png | Browser-based authentication page | [ ] |
| EVD-S-007 | 02_Onboarding | 03_authentication_success.png | Successful authentication confirmation | [ ] |
| EVD-S-008 | 02_Onboarding | 04_connected_status.png | Code0 panel showing connected state | [ ] |
| EVD-S-009 | 02_Onboarding | 05_first_code0_chat.png | First successful chat response in Code0 | [ ] |
| EVD-S-010 | 03_Repository_Indexing | 01_add_repository.png | Adding the repository in Code0 | [ ] |
| EVD-S-011 | 03_Repository_Indexing | 02_indexing_in_progress.png | Indexing progress indicator | [ ] |
| EVD-S-012 | 03_Repository_Indexing | 03_indexing_complete.png | Indexing completion status | [ ] |

---

*End of Environment and Setup Report*
