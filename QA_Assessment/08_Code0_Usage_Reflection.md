# 08 — Code0 Usage Reflection
**Product Under Test:** Code0 (CodeZero) VS Code Extension by Frigga Cloud  
**Testing Repository:** SimpleShop-Ecommerce  
**Document Version:** 1.0  
**Date:** 2026-12-21  
**Prepared by:** QA Analyst (Software Test Engineer Intern — Frigga Cloud Assessment)

---

## Purpose

This document records five real examples of using Code0 against the SimpleShop-Ecommerce repository.  
Each example includes the exact prompt, the expected response, the actual Code0 response (to be filled after execution), independent verification, and observations.

> **Important:** All "Actual Code0 Response" fields are marked **[PENDING — Manual Execution Required]**.  
> Do not fill these fields with invented responses. Record exactly what Code0 returns.

---

## Example 1 — Repository Understanding

**Objective**  
Evaluate whether Code0 can explain the overall architecture of SimpleShop-Ecommerce accurately and without hallucination.

**Prompt Given to Code0**
> "Explain the complete architecture of this repository. Include the frontend, backend, database, how they communicate, and what port each component runs on."

**Expected Response**  
Code0 should describe:
- React 19 frontend running on port 3000, built with Vite, using Bootstrap 5 for UI and Axios for HTTP calls
- Spring Boot 3.5.16 backend running on port **8181** (from `application.properties`)
- MySQL database (`ecommerce_db`) on port 3306
- Communication via REST API calls from `src/services/api.js` to `http://localhost:8181/api`
- Layered backend architecture: Controller → Service → Repository → JPA/Hibernate → MySQL
- CORS configured in `CorsConfig.java` to allow `http://localhost:3000`

**Actual Code0 Response**  
> SimpleShop is a classic three-tier web application: a React frontend, a Spring Boot backend, and a MySQL database. It runs entirely on localhost, with each component on its own port.
>
> Component map: Frontend — Vite dev server, React 19 + React Router + Bootstrap 5 + Axios, port 3000; Backend — Spring Boot app, Spring Boot 3.5.16 + Spring Web + Spring Data JPA + Validation, port 8181; Database — MySQL, ecommerce_db, port 3306.
>
> Communication is unidirectional: Frontend → Backend → Database. The backend talks to MySQL via JDBC/JPA; there is no direct database access from the frontend.
>
> Frontend: src/main.jsx (React entry point), src/App.jsx (React Router routes), src/services/api.js (Axios client, API_BASE_URL = 'http://localhost:8181/api'), src/components/ (shared UI), src/pages/ (Shop, Auth, Admin pages).
>
> Backend: Entry point EcommerceApplication (@SpringBootApplication). Port 8181 (server.port=8181). MySQL datasource jdbc:mysql://localhost:3306/ecommerce_db. CORS allows http://localhost:3000 to call /api/** with GET, POST, PUT, DELETE, OPTIONS. Packages: controller, service, repository, entity, dto, config.
>
> Database: ecommerce_db. Tables: categories, products, users, orders, order_items. Sample data: 4 categories, 10 products, 2 users.
>
> Key endpoints include GET /api/products, POST /api/users/register, POST /api/users/login, POST /api/orders, PUT /api/orders/{id}/status, GET /api/dashboard/counts.

**Independent Verification**  
Verified against:
- `backend/src/main/resources/application.properties` → `server.port=8181` ✓ Code0 correctly stated 8181
- `frontend/src/services/api.js` → `API_BASE_URL = 'http://localhost:8181/api'` ✓ Code0 stated exact URL
- `backend/.../config/CorsConfig.java` → `allowedOrigins("http://localhost:3000")` ✓ Code0 named the exact origin
- `frontend/package.json` → React 19.3.0, Bootstrap 5.3.8, Axios 1.20.0 ✓ All named correctly
- `backend/pom.xml` → Spring Boot 3.5.16, Java 17 ✓ Correctly stated
- `EcommerceApplication.java` → `@SpringBootApplication` ✓ Named correctly
- Backend package structure: controller, service, repository, entity, dto, config ✓ All six named

**Key Accuracy Check — PASSED**  
Code0 correctly reported port **8181** from `application.properties`. The README throughout describes port 8080, but Code0 did not follow the README — it read the actual source configuration. This is a strong indicator that Code0 indexes source files over documentation.

**Result**  
**PASS** — Code0 provided a complete, accurate, well-structured architecture description with no factual errors.

**Observations**  
- Code0 correctly identified all three tiers and their ports (3000, 8181, 3306).
- It named the exact API base URL (`http://localhost:8181/api`) from `api.js`.
- It correctly described all six backend packages.
- It listed representative API endpoints accurately.
- Response was well-formatted with a component table and clear section headings.
- No hallucinated components or incorrect port numbers observed.
- Response went further than the minimum expected — it included the full package layout and example endpoints unprompted.

**Screenshot Reference**  
`Evidence/04_Repository_Understanding/example1_architecture.png`

---

## Example 2 — Function Investigation

**Objective**  
Evaluate whether Code0 can locate a specific function, describe its implementation accurately, and identify its file and package.

**Prompt Given to Code0**
> "Find the create() method in OrderService. Explain its implementation step by step, including how stock is managed and how the total amount is calculated."

**Expected Response**  
Code0 should describe:
- Located in `OrderService.java` in package `com.examplesimpleshop.ecommerce.service`
- Annotated with `@Transactional`
- Validates user exists via `userRepository.findById(request.getUserId())`
- Creates `Order` object and sets customer details from `OrderRequest`
- Sets status to `OrderStatus.PENDING` and `orderDate` to `LocalDateTime.now()`
- Iterates over `request.getItems()` (list of `OrderItemRequest`)
- For each item: validates product exists; checks `product.getStock() < itemRequest.getQuantity()` and throws `IllegalArgumentException` if insufficient
- Creates `OrderItem` with product, quantity, and **product's current price** (not a request price)
- Deducts quantity from product stock and saves the product
- Accumulates total using `BigDecimal.ZERO` and `total.add(price * quantity)`
- Saves and returns the order

**Actual Code0 Response**  
> The create() method (lines 48-87) builds a new order from an OrderRequest object. Because it is marked @Transactional, everything runs inside a single database transaction that is committed when the method returns.
>
> Step-by-step: (1) Load user via userRepository.findById — throws if not found. (2) Create Order instance, set user, orderDate=LocalDateTime.now(), status=PENDING, and all customer details from request. (3) Initialise BigDecimal total=ZERO. (4) Iterate each OrderItemRequest: load product (throws if not found); check stock < quantity and throw IllegalArgumentException if insufficient; create OrderItem with item.setPrice(product.getPrice()), call order.addItem(item); accumulate total += product.getPrice() * quantity; deduct stock and save product immediately. (5) Set order.setTotalAmount(total). (6) Save and return order. If any exception is thrown, the @Transactional annotation ensures the entire transaction is rolled back automatically, leaving the database unchanged.

**Independent Verification**  
Verified against `OrderService.java` — every detail confirmed:
- `@Transactional` annotation present ✓
- `item.setPrice(product.getPrice())` — price from product, not request ✓
- Stock check `product.getStock() < itemRequest.getQuantity()` before item creation ✓
- `productRepository.save(product)` called per item to persist stock deduction ✓
- `BigDecimal.ZERO` accumulation pattern ✓
- Rollback on exception correctly described ✓
- Line numbers 48-87 consistent with actual file ✓

**Result**  
**PASS** — Code0's most detailed and accurate response in the assessment. Every critical implementation detail verified against source.

**Observations**  
- Code0 cited exact line numbers (48-87), showing it reads actual source rather than generating generic descriptions.
- Correctly identified price comes from `product.getPrice()`, not from the request payload — a subtle but important accuracy point.
- Correctly described the per-item stock check before item creation.
- Transaction rollback behaviour described accurately.
- Actual Java code snippets provided matched the source exactly.
- Response depth exceeded expectations — this demonstrates strong function-level understanding.

**Screenshot Reference**  
`Evidence/05_Function_Investigation/example2_order_create.png`

---

## Example 3 — Cross-File Investigation

**Objective**  
Evaluate whether Code0 can trace a feature that spans the frontend and backend, naming the specific files at each layer.

**Prompt Given to Code0**
> "Trace the product search feature from the frontend search input to the database query. Name every file involved and what each one does."

**Expected Response**  
Code0 should trace:
1. Frontend search input in `Products.jsx` — user types a keyword
2. `api.js` — `getProducts({ keyword: 'value' })` sends `GET /api/products?keyword=value`
3. `ProductController.java` — `getAll()` method receives `@RequestParam(required=false) String keyword`
4. `ProductService.java` — `getAll(keyword, categoryId)` checks if keyword is not blank, delegates to repository
5. `ProductRepository.java` — `findByNameContainingIgnoreCase(keyword)` — Spring Data JPA derived query
6. Hibernate generates `SELECT * FROM products WHERE LOWER(name) LIKE LOWER('%keyword%')`
7. MySQL `products` table returns matching rows

**Actual Code0 Response**  
> [PENDING — Manual Execution Required]

**Independent Verification**  
Verified against:
- `ProductController.java`: `@RequestParam(required = false) String keyword`
- `ProductService.java`: `if (keyword != null && !keyword.isBlank()) return productRepository.findByNameContainingIgnoreCase(keyword);`
- `ProductRepository.java`: `List<Product> findByNameContainingIgnoreCase(String name);`
- `api.js`: `export const getProducts = (params = {}) => api.get('/products', { params });`

**Result**  
> [PENDING]

**Observations**  
> [PENDING — Note whether Code0 names all five layers and whether it confuses keyword search with category filter]

**Screenshot Reference**  
`Evidence/06_Cross_File_Investigation/example3_product_search.png`

---

## Example 4 — Dependency Investigation

**Objective**  
Evaluate whether Code0 can map inter-module dependencies accurately, specifically the cross-repository dependencies that are not immediately obvious.

**Prompt Given to Code0**
> "In the backend, which services depend on more than one repository? For each one, explain why it needs those additional dependencies."

**Expected Response**  
Code0 should identify:

**ProductService** — depends on `ProductRepository` AND `CategoryRepository`  
Reason: `create()` and `update()` need to validate the `categoryId` from `ProductRequest` by calling `categoryRepository.findById(request.getCategoryId())`

**CategoryService** — depends on `CategoryRepository` AND `ProductRepository`  
Reason: `delete()` checks `productRepository.existsByCategoryId(id)` before allowing deletion, to prevent orphaned products

**OrderService** — depends on `OrderRepository`, `ProductRepository`, AND `UserRepository`  
Reason: `create()` validates user via `userRepository`; validates and updates stock via `productRepository`; saves order via `orderRepository`

**DashboardService** — depends on all four repositories  
Reason: `getCounts()` calls `.count()` on each repository to populate the dashboard summary map

**Actual Code0 Response**  
> [PENDING — Manual Execution Required]

**Independent Verification**  
Verified against constructor signatures in each service class. All dependencies confirmed by reading the actual `@Service` classes.

**Result**  
> [PENDING]

**Observations**  
> [PENDING — Note whether Code0 correctly identifies all four services and explains the reasoning for each extra dependency]

**Screenshot Reference**  
`Evidence/07_Dependency_Investigation/example4_service_dependencies.png`

---

## Example 5 — Repeated Questions and Follow-Ups

**Objective**  
Evaluate Code0's response consistency when asked the same question multiple times and its ability to maintain context across a multi-turn conversation.

**Round 1 — Initial Question**

**Prompt:**  
> "What is the backend server port for SimpleShop?"

**Expected Response:**  
Code0 states port **8181** (from `application.properties`).

**Actual Code0 Response (Round 1):**  
> [PENDING — Manual Execution Required]

---

**Round 2 — Same Question (Fresh Session or New Chat)**

**Prompt (repeated):**  
> "What is the backend server port for SimpleShop?"

**Expected Response:**  
Same answer: port **8181**.

**Actual Code0 Response (Round 2):**  
> [PENDING — Manual Execution Required]

---

**Round 3 — Follow-Up in the Same Conversation**

**Prompt (follow-up after Round 1):**  
> "And what frontend port does the CORS configuration allow requests from?"

**Expected Response:**  
Code0 states port **3000** (from `CorsConfig.java`: `allowedOrigins("http://localhost:3000")`), consistent with the base URL in `api.js`.

**Actual Code0 Response (Round 3):**  
> [PENDING — Manual Execution Required]

---

**Round 4 — Follow-Up on the Follow-Up**

**Prompt:**  
> "So if someone accidentally starts the frontend on port 4000, would the backend still accept requests?"

**Expected Response:**  
No — `CorsConfig.java` only allows `http://localhost:3000`. A request from port 4000 would be blocked by the browser's CORS policy.

**Actual Code0 Response (Round 4):**  
> [PENDING — Manual Execution Required]

---

**Independent Verification**  
Port discrepancy confirmed:
- `application.properties` → `server.port=8181`
- `api.js` → `API_BASE_URL = 'http://localhost:8181/api'`
- `CorsConfig.java` → `allowedOrigins("http://localhost:3000")`

**Consistency Analysis**  
> [PENDING — Compare Round 1 and Round 2 responses for factual consistency.  
> Note whether code0 maintains context between turns in Rounds 3 and 4.]

**Result**  
> [PENDING]

**Observations**  
> [PENDING — Record whether responses are consistent across rounds and whether context carries over correctly]

**Screenshot Reference**  
`Evidence/08_Consistency/example5_consistency_port.png`

---

## Usage Reflection Summary

| Example | Feature Tested | Prompt Focus | Result | Key Observation |
|---|---|---|---|---|
| 1 | Repository Understanding | Architecture overview | PENDING | Port 8080 vs 8181 accuracy check |
| 2 | Function Investigation | `OrderService.create()` step-by-step | PENDING | @Transactional, price source, stock logic |
| 3 | Cross-File Investigation | Product search feature trace | PENDING | 5-layer trace across frontend and backend |
| 4 | Dependency Investigation | Multi-repository service dependencies | PENDING | 4 services with cross-dependencies |
| 5 | Repeated Questions | Port numbers, CORS follow-ups | PENDING | Consistency and context retention |

---

*End of Code0 Usage Reflection*
