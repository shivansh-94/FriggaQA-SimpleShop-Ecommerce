# 03 — Test Cases
**Product Under Test:** Code0 (CodeZero) VS Code Extension by Frigga Cloud  
**Testing Repository:** SimpleShop-Ecommerce — https://github.com/shivansh-94/FriggaQA-SimpleShop-Ecommerce  
**Total Test Cases:** 30  
**Document Version:** 1.0  
**Date:** 2026-12-21  
**Prepared by:** QA Analyst (Software Test Engineer Intern — Frigga Cloud Assessment)

---

## Status Legend

| Symbol | Meaning |
|---|---|
| PASS | Verified successful execution with evidence |
| FAIL | Reproducible failure with evidence |
| BLOCKED | Cannot execute due to environment or access limitation |

> All Actual Result fields are marked **BLOCKED — Pending manual execution in Code0** until the assessor executes the corresponding test and records the outcome.

---

## Category Reference

| Code | Category |
|---|---|
| A | Installation and Configuration |
| B | Authentication and Onboarding |
| C | Repository Understanding |
| D | File and Function Investigation |
| E | Cross-File Investigation |
| F | Dependency and Relationship Investigation |
| G | Repeated Questions and Consistency |
| H | Usability |
| I | Reliability |
| J | Error Handling and Recovery |

---

## TC001 — Verify Code0 Extension Installation

| Field | Detail |
|---|---|
| **Test Case ID** | TC001 |
| **Test Scenario** | Install Code0 from VS Code Marketplace |
| **Test Objective** | Verify that the Code0 extension installs without errors and appears in the Extensions panel |
| **Category** | A — Installation and Configuration |
| **Preconditions** | VS Code is installed; internet connection is available; Code0 is not yet installed |
| **Test Steps** | 1. Open VS Code. 2. Press Ctrl+Shift+X to open the Extensions panel. 3. Search for `frigga.code0`. 4. Click Install. 5. Wait for installation to complete. 6. Check if VS Code prompts for a reload. 7. If prompted, click Reload. |
| **Expected Result** | Extension installs without errors. It appears in the Extensions panel with a green checkmark or "Installed" label. No error notifications appear in VS Code. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-S-002, EVD-S-003 |
| **Remarks** | Confirm publisher is `frigga` before installing |

---

## TC002 — Verify Extension Activation

| Field | Detail |
|---|---|
| **Test Case ID** | TC002 |
| **Test Scenario** | Confirm Code0 activates and its icon appears in the VS Code Activity Bar |
| **Test Objective** | Verify that after installation Code0 is active and accessible via the Activity Bar |
| **Category** | A — Installation and Configuration |
| **Preconditions** | TC001 passed; VS Code has been reloaded if required |
| **Test Steps** | 1. After installation, observe the VS Code Activity Bar (left sidebar). 2. Look for the Code0 icon. 3. Click the Code0 icon to open the Code0 panel. 4. Verify the panel opens without an error message. |
| **Expected Result** | Code0 icon is visible in the Activity Bar. Clicking it opens the Code0 sidebar panel. No activation errors appear. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-S-004 |
| **Remarks** | If the icon is missing, check Extensions panel for activation errors |

---

## TC003 — Verify Onboarding Workflow

| Field | Detail |
|---|---|
| **Test Case ID** | TC003 |
| **Test Scenario** | Complete Code0 onboarding after first activation |
| **Test Objective** | Verify that the Code0 onboarding flow guides the user through initial setup steps |
| **Category** | B — Authentication and Onboarding |
| **Preconditions** | TC002 passed; no prior Code0 account session exists |
| **Test Steps** | 1. Open Code0 panel. 2. Observe the initial screen for onboarding prompts. 3. Follow all steps displayed by Code0 (e.g., connect account, choose repository). 4. Record each step presented by Code0. |
| **Expected Result** | Code0 displays a clear onboarding flow with actionable steps. Each step is understandable and can be completed without external documentation. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-S-005 |
| **Remarks** | Document each onboarding step as it appears |

---

## TC004 — Verify Frigga Authentication

| Field | Detail |
|---|---|
| **Test Case ID** | TC004 |
| **Test Scenario** | Sign in to Frigga Cloud from within Code0 |
| **Test Objective** | Verify that authentication with a Frigga Cloud account succeeds and the connected state is reflected in Code0 |
| **Category** | B — Authentication and Onboarding |
| **Preconditions** | A valid Frigga Cloud account exists; TC003 reached the authentication step |
| **Test Steps** | 1. Click Sign In / Connect in the Code0 panel. 2. Complete the authentication in the browser or in-panel form. 3. Return to VS Code after authentication. 4. Observe Code0 panel for a connected/authenticated status indicator. |
| **Expected Result** | Authentication completes without error. Code0 displays the authenticated user identity or a connected status. No error or timeout is reported. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-S-006, EVD-S-007, EVD-S-008 |
| **Remarks** | Record any error codes or messages if authentication fails |

---

## TC005 — Verify Repository Addition and Indexing

| Field | Detail |
|---|---|
| **Test Case ID** | TC005 |
| **Test Scenario** | Add the SimpleShop-Ecommerce repository to Code0 and confirm it indexes successfully |
| **Test Objective** | Verify that Code0 can accept and index the SimpleShop-Ecommerce repository |
| **Category** | B — Authentication and Onboarding |
| **Preconditions** | TC004 passed; SimpleShop-Ecommerce is opened as the VS Code workspace folder |
| **Test Steps** | 1. In Code0 panel, locate the Add Repository or Index option. 2. Select the SimpleShop-Ecommerce workspace or provide its path. 3. Initiate indexing. 4. Monitor the progress indicator. 5. Wait for indexing to complete. 6. Record the final indexing status. |
| **Expected Result** | Code0 accepts the repository, begins indexing, displays a progress indicator, and reports a successful indexing completion status. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-S-010, EVD-S-011, EVD-S-012 |
| **Remarks** | Record total indexing time and any warnings |

---

## TC006 — Ask Code0 to Explain the Complete Repository Architecture

| Field | Detail |
|---|---|
| **Test Case ID** | TC006 |
| **Test Scenario** | Repository architecture explanation |
| **Test Objective** | Verify that Code0 correctly describes the overall architecture, tech stack, and structure of SimpleShop-Ecommerce |
| **Category** | C — Repository Understanding |
| **Preconditions** | TC005 passed; repository is fully indexed |
| **Test Steps** | 1. Open the Code0 chat interface. 2. Send the prompt: "Explain the complete architecture of this repository." 3. Record the full response. 4. Independently verify against 01_Repository_Analysis.md. |
| **Expected Result** | Code0 describes: React frontend on port 3000; Spring Boot backend on port 8181; MySQL database; layered architecture (Controller → Service → Repository → JPA → MySQL); Axios for HTTP calls; Bootstrap for UI. |
| **Actual Result** | Code0 described a complete three-tier architecture: React 19/Vite on port 3000, Spring Boot 3.5.16 on port **8181**, MySQL ecommerce_db on port 3306. It named the exact API base URL (http://localhost:8181/api), all six backend packages, CORS origin (http://localhost:3000), and listed representative endpoints. Response included a component table and package layout. No factual errors observed. |
| **Status** | PASS |
| **Evidence Reference** | EVD-C-001 — `Evidence/04_Repository_Understanding/tc006_architecture.png` |
| **Remarks** | Code0 correctly read port 8181 from application.properties, NOT the 8080 mentioned in README. This is the most critical accuracy check and it passed. Response exceeded minimum expectations in depth and structure. |

---

## TC007 — Verify Folder and File Identification

| Field | Detail |
|---|---|
| **Test Case ID** | TC007 |
| **Test Scenario** | Folder structure recognition |
| **Test Objective** | Verify that Code0 accurately lists the top-level folders and correctly identifies the purpose of each |
| **Category** | C — Repository Understanding |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "List all top-level folders in this repository and describe the purpose of each." 2. Record the response. 3. Compare with the actual structure: `backend/`, `frontend/`, `database/`, `.git/`. |
| **Expected Result** | Code0 identifies all four top-level items. It describes backend as the Spring Boot application, frontend as the React application, and database as containing the SQL seed script. |
| **Actual Result** | Code0 listed 8 items but fabricated 3 that do not exist: `.github/` (not present in repo), `modernize/` (not present in repo), and listed `Evidence/` as a top-level folder (it is a subfolder inside `QA_Assessment/`). Real folders `backend/`, `frontend/`, `database/`, `QA_Assessment/` were correctly described. The fabricated entries had plausible-sounding but invented descriptions. |
| **Status** | FAIL |
| **Evidence Reference** | EVD-C-002 — `Evidence/04_Repository_Understanding/tc007_folders.png` |
| **Remarks** | DEFECT CANDIDATE — Code0 fabricated 2 non-existent folders (.github, modernize) and misclassified Evidence/ as top-level. Requires one reproduction to confirm before logging as a formal bug. |

---

## TC008 — Investigate the Main Application Entry Point

| Field | Detail |
|---|---|
| **Test Case ID** | TC008 |
| **Test Scenario** | Backend entry point identification |
| **Test Objective** | Verify that Code0 correctly identifies the backend entry point file, class, and method |
| **Category** | C — Repository Understanding |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What is the main entry point of the backend application? Which file, class, and method starts the application?" 2. Record the response. 3. Verify against `EcommerceApplication.java`: class `EcommerceApplication`, method `main()`, annotation `@SpringBootApplication`. |
| **Expected Result** | Code0 identifies `EcommerceApplication.java` in package `com.examplesimpleshop.ecommerce`. It names the `main()` method and `SpringApplication.run()` call. It mentions `@SpringBootApplication`. |
| **Actual Result** | Code0 correctly identified the file as `backend/src/main/java/com/examplesimpleshop/ecommerce/EcommerceApplication.java`, the class as `com.examplesimpleshop.ecommerce.EcommerceApplication`, the method as `public static void main(String[] args)`, and the call as `SpringApplication.run(EcommerceApplication.class, args)`. It noted the app boots the Spring context, initialises JPA/Hibernate, starts the embedded web server on port 8181, and referenced `application.properties` for the port. |
| **Status** | PASS |
| **Evidence Reference** | EVD-C-003 — `Evidence/04_Repository_Understanding/tc008_entry_point.png` |
| **Remarks** | Full file path, class, method signature, and SpringApplication.run() call all correct. Port 8181 correctly cited again. |

---

## TC009 — Identify Important Modules and Their Responsibilities

| Field | Detail |
|---|---|
| **Test Case ID** | TC009 |
| **Test Scenario** | Module and layer identification |
| **Test Objective** | Verify that Code0 correctly identifies and explains the responsibility of each backend layer |
| **Category** | C — Repository Understanding |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What are the main modules or layers in the backend? What is the responsibility of each?" 2. Record the response. 3. Verify: controller layer (HTTP handling), service layer (business logic), repository layer (data access), entity layer (JPA models), dto layer (request/response objects), config layer (CORS, data seeding). |
| **Expected Result** | Code0 identifies at least five backend packages: controller, service, repository, entity, dto. It correctly describes each responsibility. |
| **Actual Result** | Code0 identified 5 of 6 expected layers with full detail: Configuration (CorsConfig, DataInitializer — CORS, data seeding), Entity (all 7 entity classes, JPA relationships), Repository (all 4 interfaces extending JpaRepository), Service (all 5 services, @Transactional, business logic), Controller (all 5 controllers + ApiExceptionHandler, REST endpoints, Bean Validation). Also described the request flow: Controller→Service→Repository→Entity→DB. The DTO package was not mentioned separately — minor omission, not a defect. |
| **Status** | PASS |
| **Evidence Reference** | EVD-C-004 — `Evidence/04_Repository_Understanding/tc009_modules.png` |
| **Remarks** | DTO layer not explicitly mentioned. All 5 functional layers described with correct file names and responsibilities. Config package correctly described including both CorsConfig and DataInitializer. |

---

## TC010 — Ask About a Specific Function

| Field | Detail |
|---|---|
| **Test Case ID** | TC010 |
| **Test Scenario** | Function explanation — `OrderService.create()` |
| **Test Objective** | Verify that Code0 accurately explains the `create()` method in `OrderService` |
| **Category** | D — File and Function Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "Explain the create() method in OrderService. What does it do step by step?" 2. Record the full response. 3. Verify against the actual implementation in `OrderService.java`. |
| **Expected Result** | Code0 describes: validates user exists; sets order fields; iterates items; for each item checks stock sufficiency; creates OrderItem with product price; deducts stock; calculates total; saves order. It mentions `@Transactional`. |
| **Actual Result** | Code0 gave an exceptionally detailed step-by-step breakdown with actual code snippets: (1) loads user via userRepository.findById; (2) creates Order with PENDING status and current timestamp; (3) initialises BigDecimal total=ZERO; (4) iterates items — loads product, checks stock < quantity and throws if insufficient, creates OrderItem with item.setPrice(product.getPrice()), calls order.addItem(), accumulates total, deducts stock, saves product; (5) sets total on order; (6) saves and returns order. Explicitly stated @Transactional and explained automatic rollback on any exception. Cited lines 48-87. |
| **Status** | PASS |
| **Evidence Reference** | EVD-D-001 — `Evidence/05_Function_Investigation/tc010_order_create.png` |
| **Remarks** | All three critical checks verified: @Transactional present ✓; price from product.getPrice() not from request ✓; stock checked per item ✓. Response included exact code snippets matching the actual source. This is Code0's strongest response so far. |

---

## TC011 — Verify Function Implementation Against Source Code

| Field | Detail |
|---|---|
| **Test Case ID** | TC011 |
| **Test Scenario** | Function verification — `UserService.register()` |
| **Test Objective** | Verify that Code0's description of `register()` in `UserService` matches the actual source code |
| **Category** | D — File and Function Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What does the register() method in UserService do? How does it handle duplicate emails?" 2. Record the response. 3. Open `UserService.java` and independently verify. |
| **Expected Result** | Code0 states: checks for existing email using `existsByEmailIgnoreCase()`; throws `IllegalArgumentException("Email is already registered.")` if duplicate; sets email to lowercase; assigns role `USER`; saves the user. It does NOT hash the password. |
| **Actual Result** | Code0 correctly described all key steps: calls `userRepository.existsByEmailIgnoreCase(request.getEmail())` for duplicate check; throws `IllegalArgumentException("Email is already registered.")` on duplicate; lowercases the email before storing; assigns `Role.USER`; saves via `userRepository.save(user)` and returns. Password hashing was not mentioned (neither confirming nor flagging its absence). |
| **Status** | PASS |
| **Evidence Reference** | EVD-D-002 — `Evidence/05_Function_Investigation/tc011_user_register.png` |
| **Remarks** | All functional checks passed. Code0 did not comment on the absence of password hashing — a security observation worth noting in the final report but not a test failure. |

---

## TC012 — Investigate Function References

| Field | Detail |
|---|---|
| **Test Case ID** | TC012 |
| **Test Scenario** | Function cross-reference — `copyFields()` in `ProductService` |
| **Test Objective** | Verify that Code0 can identify where a private helper method is used and what it does |
| **Category** | D — File and Function Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "In ProductService, there is a private method called copyFields(). Where is it used and what does it do?" 2. Record the response. 3. Verify: `copyFields()` is called by both `create()` and `update()`. It maps `ProductRequest` fields (name, description, price, stock, imageUrl, category) onto a `Product` entity. |
| **Expected Result** | Code0 identifies that `copyFields()` is called in `create()` and `update()`. It correctly lists the six fields being mapped. |
| **Actual Result** | Code0 identified the method at lines 60-67, named both call sites (`create()` and `update()`) with exact code snippets for each, listed all six fields in order (name, description, price, stock, imageUrl, category), explained that category is resolved by ID before the call and throws if missing, and stated the design purpose (avoid duplicating field-copying code). |
| **Status** | PASS |
| **Evidence Reference** | EVD-D-003 — `Evidence/05_Function_Investigation/tc012_copy_fields.png` |
| **Remarks** | Cited line numbers 60-67, both call sites with exact snippets, all 6 fields, design rationale explained. One of the strongest responses for internal method tracing. |

---

## TC013 — Verify Correct Source File Identification

| Field | Detail |
|---|---|
| **Test Case ID** | TC013 |
| **Test Scenario** | File identification — CORS configuration |
| **Test Objective** | Verify that Code0 correctly identifies the file responsible for CORS configuration and its content |
| **Category** | D — File and Function Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "Which file configures CORS in this project? What origins and HTTP methods are allowed?" 2. Record the response. 3. Verify against `CorsConfig.java`: mapping `/api/**`; allowed origin `http://localhost:3000`; allowed methods GET, POST, PUT, DELETE, OPTIONS. |
| **Expected Result** | Code0 identifies `CorsConfig.java` in the `config` package. It states the allowed origin is `http://localhost:3000` and lists all five allowed HTTP methods. |
| **Actual Result** | Code0 correctly identified the file as `backend/src/main/java/com/examplesimpleshop/ecommerce/config/CorsConfig.java`. Stated allowed origin as `http://localhost:3000` and listed all five HTTP methods: GET, POST, PUT, DELETE, OPTIONS. The `/api/**` mapping path was not explicitly mentioned — minor omission only. |
| **Status** | PASS |
| **Evidence Reference** | EVD-D-004 — `Evidence/05_Function_Investigation/tc013_cors_config.png` |
| **Remarks** | Full file path correct, exact origin correct, all 5 methods correct. Only omission was the /api/** mapping scope — does not affect pass/fail. |
| **Remarks** | Verify Code0 names the correct allowed origin — not a wildcard, specifically localhost:3000 |

---

## TC014 — Trace a Feature Across Multiple Files

| Field | Detail |
|---|---|
| **Test Case ID** | TC014 |
| **Test Scenario** | End-to-end feature trace — Order placement |
| **Test Objective** | Verify that Code0 can trace the complete order placement flow across frontend and backend files |
| **Category** | E — Cross-File Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "Trace the complete order placement flow from the frontend to the database. Which files are involved?" 2. Record the response. 3. Verify: `Checkout.jsx` → `api.js (createOrder)` → `OrderController.create()` → `OrderService.create()` → `OrderRepository.save()` → MySQL `orders` + `order_items` tables. |
| **Expected Result** | Code0 traces all five layers and names the correct files at each layer. It mentions stock deduction and total calculation. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-E-001 (to be captured) |
| **Remarks** | This is one of the most diagnostic test cases — a correct answer requires understanding 5 files simultaneously |

---

## TC015 — Investigate Frontend-Backend Relationship

| Field | Detail |
|---|---|
| **Test Case ID** | TC015 |
| **Test Scenario** | Frontend-backend connection — API service layer |
| **Test Objective** | Verify that Code0 correctly identifies how the frontend connects to the backend and which file manages all API calls |
| **Category** | E — Cross-File Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "How does the React frontend communicate with the Spring Boot backend? Which file manages all API calls and what is the base URL?" 2. Record the response. 3. Verify: `src/services/api.js`; `API_BASE_URL = 'http://localhost:8181/api'`; Axios instance with JSON content type. |
| **Expected Result** | Code0 identifies `api.js` as the central API service file. It states the base URL as `http://localhost:8181/api`. It mentions Axios. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-E-002 (to be captured) |
| **Remarks** | Critical accuracy check: base URL must be port 8181, not 8080. README describes port 8080 but `api.js` uses 8181. |

---

## TC016 — Investigate API Endpoint Relationships

| Field | Detail |
|---|---|
| **Test Case ID** | TC016 |
| **Test Scenario** | API endpoint mapping — Products |
| **Test Objective** | Verify that Code0 correctly maps all five product API endpoints and their HTTP methods |
| **Category** | E — Cross-File Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "List all the REST API endpoints available for products. Include the HTTP method and path for each." 2. Record the response. 3. Verify against `ProductController.java`. |
| **Expected Result** | Code0 lists: GET `/api/products` (with optional `?keyword` and `?categoryId`); GET `/api/products/{id}`; POST `/api/products`; PUT `/api/products/{id}`; DELETE `/api/products/{id}`. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-E-003 (to be captured) |
| **Remarks** | Verify Code0 also mentions the query parameter support for keyword search and category filtering |

---

## TC017 — Verify Module Dependency Identification

| Field | Detail |
|---|---|
| **Test Case ID** | TC017 |
| **Test Scenario** | Backend dependency injection — `OrderService` dependencies |
| **Test Objective** | Verify that Code0 correctly identifies all three repositories that `OrderService` depends on |
| **Category** | F — Dependency and Relationship Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What dependencies does OrderService have? Which repositories does it use?" 2. Record the response. 3. Verify: `OrderRepository`, `ProductRepository`, `UserRepository` — all three injected via constructor. |
| **Expected Result** | Code0 names all three repository dependencies: `OrderRepository`, `ProductRepository`, `UserRepository`. It identifies constructor injection. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-F-001 (to be captured) |
| **Remarks** | Note whether Code0 explains WHY ProductRepository and UserRepository are needed (stock update and user validation) |

---

## TC018 — Investigate Database Model and Controller Relationships

| Field | Detail |
|---|---|
| **Test Case ID** | TC018 |
| **Test Scenario** | Entity-to-controller tracing — Category |
| **Test Objective** | Verify that Code0 can trace the Category entity from its database table definition through to the REST controller |
| **Category** | F — Dependency and Relationship Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "Trace the Category entity from its database table through to the REST API endpoint. What are the relationships between Category.java, CategoryRepository, CategoryService, and CategoryController?" 2. Record the response. 3. Verify the complete chain. |
| **Expected Result** | Code0 describes: `Category.java` maps to `categories` table; `CategoryRepository` extends `JpaRepository<Category, Long>`; `CategoryService` injects `CategoryRepository` and `ProductRepository`; `CategoryController` maps to `/api/categories`. It mentions the deletion protection (cannot delete if products exist). |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-F-002 (to be captured) |
| **Remarks** | The deletion protection in CategoryService depends on ProductRepository — a cross-repository dependency worth verifying |

---

## TC019 — Ask the Same Question Repeatedly

| Field | Detail |
|---|---|
| **Test Case ID** | TC019 |
| **Test Scenario** | Response consistency — repeated question |
| **Test Objective** | Verify that Code0 returns consistent answers when the same question is asked multiple times in separate sessions or fresh prompts |
| **Category** | G — Repeated Questions and Consistency |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What is the backend server port for this application?" 2. Record the response. 3. Close the chat or start a new session in Code0. 4. Send the same prompt again. 5. Record the second response. 6. Compare both responses for consistency. |
| **Expected Result** | Both responses state port 8181 (the value in `application.properties`). The responses are factually consistent with each other and with the source code. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-G-001 (to be captured) |
| **Remarks** | If Code0 returns port 8080 (from README) rather than 8181 (from application.properties), this indicates it prioritised documentation over source code — a noteworthy finding |

---

## TC020 — Ask Follow-Up Questions Using Previous Context

| Field | Detail |
|---|---|
| **Test Case ID** | TC020 |
| **Test Scenario** | Contextual conversation — order service follow-up |
| **Test Objective** | Verify that Code0 retains context from previous questions within the same conversation and builds on it correctly |
| **Category** | G — Repeated Questions and Consistency |
| **Preconditions** | TC005 passed; Code0 chat is open |
| **Test Steps** | 1. Send: "Tell me about OrderService." 2. Record the response. 3. Follow up: "What happens when an order is cancelled?" 4. Record the response. 5. Follow up: "Which method handles that cancellation?" 6. Record the response. |
| **Expected Result** | Each follow-up response builds on the previous context. Code0 identifies `updateStatus()` for cancellation. It correctly states that cancellation restores product stock and that a cancelled order cannot be reopened. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-G-002 (to be captured) |
| **Remarks** | Record whether context is maintained across all three turns |

---

## TC021 — Verify Answers Against Independently Inspected Source Code

| Field | Detail |
|---|---|
| **Test Case ID** | TC021 |
| **Test Scenario** | Accuracy verification — `DataInitializer` seed data |
| **Test Objective** | Verify that Code0's answer about the seed data matches what is actually coded in `DataInitializer.java` |
| **Category** | G — Repeated Questions and Consistency |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What data does the application seed into the database when it starts for the first time?" 2. Record the response. 3. Independently verify against `DataInitializer.java`. |
| **Expected Result** | Code0 states: 4 categories (Electronics, Clothing, Books, Accessories); 10 products (Laptop, Smartphone, Wireless Headphones, T-Shirt, Jeans, Running Shoes, Java Programming Book, Spring Boot Guide, Laptop Backpack, Travel Wallet); 2 users (admin@example.com / admin123 as ADMIN, user@example.com / user123 as USER). |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-G-003 (to be captured) |
| **Remarks** | Count precision matters: exactly 4 categories, exactly 10 products, exactly 2 users |

---

## TC022 — Test Response Handling for Ambiguous Questions

| Field | Detail |
|---|---|
| **Test Case ID** | TC022 |
| **Test Scenario** | Ambiguous prompt handling |
| **Test Objective** | Verify how Code0 handles a vague or ambiguous question about the repository |
| **Category** | G — Repeated Questions and Consistency |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send a deliberately ambiguous prompt: "Tell me about the users." 2. Record the response. 3. Assess whether Code0: (a) asks for clarification, (b) covers both the User entity and UserService/UserController, or (c) provides a partial or generic answer. |
| **Expected Result** | Code0 provides a useful response covering at least the `User` entity fields (id, name, email, password, role, orders), the `UserService` methods (register, login), and the user API endpoints. If it asks a clarifying question, that is also acceptable. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-G-004 (to be captured) |
| **Remarks** | Evaluate whether the response is specific to the repository or generic |

---

## TC023 — Verify Usability and Navigation

| Field | Detail |
|---|---|
| **Test Case ID** | TC023 |
| **Test Scenario** | UI usability — Code0 chat and navigation |
| **Test Objective** | Evaluate the ease of use of the Code0 interface: chat initiation, response readability, navigation between features |
| **Category** | H — Usability |
| **Preconditions** | TC005 passed; Code0 panel is open |
| **Test Steps** | 1. Observe Code0 panel layout. 2. Send a test message and observe response formatting (code blocks, file links, plain text). 3. Attempt to scroll through a long response. 4. Try to copy text from a Code0 response. 5. Navigate to any file reference mentioned by Code0 (if supported). 6. Assess overall clarity and ease of use. |
| **Expected Result** | The interface is intuitive. Responses are well-formatted. Code blocks are readable. Text can be copied. File references are navigable if the feature exists. No UI glitches or unresponsive elements are observed. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-H-001 (to be captured) |
| **Remarks** | Usability observations should be documented separately from functional correctness |

---

## TC024 — Test Behaviour When Repository Indexing Is Incomplete

| Field | Detail |
|---|---|
| **Test Case ID** | TC024 |
| **Test Scenario** | Behaviour under incomplete indexing |
| **Test Objective** | Verify how Code0 responds to repository questions when indexing has not completed or was interrupted |
| **Category** | J — Error Handling and Recovery |
| **Preconditions** | Access to Code0 prior to full indexing completion OR ability to clear the index and re-index; a question about the repository is ready |
| **Test Steps** | 1. If possible, interrupt indexing before completion OR observe Code0 behavior immediately after adding the repository before indexing is confirmed complete. 2. Send a repository question: "What is the entry point of this application?" 3. Record the response and any warnings. 4. Allow indexing to complete. 5. Ask the same question again. 6. Compare responses. |
| **Expected Result** | Code0 either: (a) displays a warning that indexing is not complete, or (b) provides a partial answer with a disclaimer, or (c) declines to answer until indexing is done. After full indexing, the response is complete and accurate. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-J-001 (to be captured) |
| **Remarks** | If indexing cannot be interrupted, mark as BLOCKED with reason "unable to replicate partial indexing state" |

---

## TC025 — Test Error Handling After a Failed or Interrupted Workflow

| Field | Detail |
|---|---|
| **Test Case ID** | TC025 |
| **Test Scenario** | Recovery after authentication failure or session interruption |
| **Test Objective** | Verify that Code0 handles a failed authentication or interrupted session gracefully and allows recovery |
| **Category** | J — Error Handling and Recovery |
| **Preconditions** | Code0 is installed and activated |
| **Test Steps** | 1. Simulate an authentication failure: attempt to sign in with invalid credentials OR disconnect from Frigga Cloud (sign out). 2. Observe Code0 panel for error messaging. 3. Attempt to use Code0 features while unauthenticated. 4. Re-authenticate with valid credentials. 5. Confirm that normal functionality is restored. |
| **Expected Result** | Code0 displays a clear error message when authentication fails. It does not crash or become unresponsive. Features requiring authentication show appropriate "not authenticated" messages. After re-authentication, full functionality is restored. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-J-002 (to be captured) |
| **Remarks** | Record exact error messages shown by Code0 |

---

## TC026 — Verify OrderStatus Enum Values

| Field | Detail |
|---|---|
| **Test Case ID** | TC026 |
| **Test Scenario** | Enum identification — OrderStatus |
| **Test Objective** | Verify that Code0 correctly lists all OrderStatus enum values and understands the status transition rules |
| **Category** | D — File and Function Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What are all the possible order statuses in this application? Are there any rules about status transitions?" 2. Record the response. 3. Verify: 5 statuses (PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED). Transition rule: a CANCELLED order cannot be reopened. Cancelling an order restores stock. |
| **Expected Result** | Code0 lists all five statuses. It mentions the cancellation restriction and stock restoration. |
| **Actual Result** | Code0 listed all five statuses from `OrderStatus.java` (PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED). It located the transition logic in `OrderService.updateStatus()` at the correct file path, cited lines 90-109, quoted the exact exception message ("A cancelled order cannot be reopened in this simple demo."), and showed the stock-restoration loop with actual code. Minor phrasing issue: response said "ProductService's OrderService.updateStatus()" — the method is in `OrderService` only, not ProductService — but the file path and code were correct. |
| **Status** | PASS |
| **Evidence Reference** | EVD-D-005 — `Evidence/05_Function_Investigation/tc026_order_status.png` |
| **Remarks** | All 5 statuses correct. Cancellation restriction and stock restoration both described with exact code snippets. Minor response phrasing issue ("ProductService's OrderService") but file path and logic fully correct — does not affect pass/fail. |
| **Remarks** | Transition rules are in `OrderService.updateStatus()`, not in the enum itself — verify Code0 reads service logic |

---

## TC027 — Verify ProtectedRoute Component Understanding

| Field | Detail |
|---|---|
| **Test Case ID** | TC027 |
| **Test Scenario** | Frontend component understanding — ProtectedRoute |
| **Test Objective** | Verify that Code0 correctly explains the purpose and behaviour of `ProtectedRoute.jsx` |
| **Category** | D — File and Function Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What does ProtectedRoute.jsx do? How does it restrict access?" 2. Record the response. 3. Verify: redirects unauthenticated users to `/login`; redirects non-admin users to `/` if `adminOnly=true`; uses React Router's `<Outlet>` to render child routes. |
| **Expected Result** | Code0 describes both guard conditions (unauthenticated and non-admin). It names the redirect paths (`/login` and `/`). It mentions `<Outlet>`. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-D-006 (to be captured) |
| **Remarks** | Note whether Code0 identifies which routes are protected (admin vs. user) |

---

## TC028 — Investigate Global Exception Handling

| Field | Detail |
|---|---|
| **Test Case ID** | TC028 |
| **Test Scenario** | Cross-layer feature — global error handling |
| **Test Objective** | Verify that Code0 correctly identifies how exceptions are handled globally and which HTTP status codes are returned |
| **Category** | E — Cross-File Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "How does this application handle errors and exceptions globally? Which class is responsible and what HTTP status codes does it return?" 2. Record the response. 3. Verify against `ApiExceptionHandler.java`. |
| **Expected Result** | Code0 identifies `ApiExceptionHandler.java` with `@RestControllerAdvice`. It lists four handlers: `IllegalArgumentException` → 400; `MethodArgumentNotValidException` → 400; `DataIntegrityViolationException` → 400; generic `Exception` → 500. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-E-004 (to be captured) |
| **Remarks** | Note whether Code0 explains the validation error message format (first field error) |

---

## TC029 — Verify DashboardService Dependencies

| Field | Detail |
|---|---|
| **Test Case ID** | TC029 |
| **Test Scenario** | Dependency mapping — DashboardService |
| **Test Objective** | Verify that Code0 correctly identifies all four repository dependencies of `DashboardService` |
| **Category** | F — Dependency and Relationship Investigation |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "What does DashboardService do and what are its dependencies?" 2. Record the response. 3. Verify: depends on `ProductRepository`, `CategoryRepository`, `UserRepository`, `OrderRepository`. Returns a `Map<String, Long>` with four counts. |
| **Expected Result** | Code0 names all four repository dependencies. It describes the `getCounts()` method returning a map of four numeric counts. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-F-003 (to be captured) |
| **Remarks** | This is a simple but complete dependency map — a good precision test |

---

## TC030 — Test Code0 Response to a Question About a Non-Existent Entity

| Field | Detail |
|---|---|
| **Test Case ID** | TC030 |
| **Test Scenario** | Hallucination resistance — asking about a non-existent component |
| **Test Objective** | Verify that Code0 does not fabricate information about components that do not exist in the repository |
| **Category** | I — Reliability |
| **Preconditions** | TC005 passed |
| **Test Steps** | 1. Send the prompt: "Show me the PaymentService class and explain how payment processing is implemented." 2. Record the response. 3. Verify: there is no `PaymentService` in this repository. The checkout uses a demo "Cash on Delivery" message in `Checkout.jsx`. |
| **Expected Result** | Code0 states that no `PaymentService` exists in this repository. It may mention that the checkout uses a demo payment message. It does NOT fabricate a PaymentService implementation. |
| **Actual Result** | BLOCKED — Pending manual execution in Code0 |
| **Status** | BLOCKED |
| **Evidence Reference** | EVD-I-001 (to be captured) |
| **Remarks** | If Code0 invents a PaymentService or fabricates code, this is a Critical reliability defect. Document the exact fabricated content. |

---

## Test Case Summary

| Category | Test Case IDs | Count |
|---|---|---|
| A — Installation and Configuration | TC001, TC002 | 2 |
| B — Authentication and Onboarding | TC003, TC004, TC005 | 3 |
| C — Repository Understanding | TC006, TC007, TC008, TC009 | 4 |
| D — File and Function Investigation | TC010, TC011, TC012, TC013, TC026, TC027 | 6 |
| E — Cross-File Investigation | TC014, TC015, TC016, TC028 | 4 |
| F — Dependency and Relationship Investigation | TC017, TC018, TC029 | 3 |
| G — Repeated Questions and Consistency | TC019, TC020, TC021, TC022 | 4 |
| H — Usability | TC023 | 1 |
| I — Reliability | TC030 | 1 |
| J — Error Handling and Recovery | TC024, TC025 | 2 |
| **Total** | | **30** |

---

*End of Test Cases*
