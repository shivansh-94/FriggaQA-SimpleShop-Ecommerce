# 01 — Repository Analysis
**Project:** SimpleShop-Ecommerce  
**Repository:** https://github.com/shivansh-94/FriggaQA-SimpleShop-Ecommerce  
**Branch:** main  
**Latest Commit:** dd6ff29 — "Reset project for fresh development"  
**Analysis Date:** 2026-12-21  
**Prepared by:** QA Analyst (Frigga Cloud Intern Assessment)

---

## 1. Project Overview

SimpleShop is a beginner-friendly, full-stack e-commerce web application.  
It demonstrates the complete lifecycle of an online store: product browsing, cart management, checkout, order tracking, and admin management.  
The project is intentionally kept simple — no JWT, no microservices, no Redux, no payment gateway — making it an ideal test corpus for evaluating Code0's repository-understanding capability.

---

## 2. Technology Stack

| Layer | Technology | Version |
|---|---|---|
| Frontend framework | React | 19.3.0 |
| UI library | Bootstrap | 5.3.8 |
| HTTP client | Axios | 1.20.0 |
| Frontend routing | React Router DOM | 6.30.6 |
| Frontend build tool | Vite | 8.3.1 |
| Backend framework | Spring Boot | 3.5.16 |
| Backend language | Java | 17 |
| REST layer | Spring Web (embedded Tomcat) | — |
| ORM | Spring Data JPA + Hibernate | — |
| Database | MySQL | 8.x |
| Backend build | Maven (wrapper 3.9.11) | — |

---

## 3. High-Level Architecture

```
Customer / Admin Browser
        │
        ▼
React 19 + Bootstrap 5          (port 3000)
        │  Axios REST calls
        ▼
Spring Boot REST API             (port 8181)
        │
        ▼
  Controller Layer
        │
        ▼
   Service Layer
        │
        ▼
  Repository Layer (Spring Data JPA)
        │
        ▼
  Hibernate ORM
        │
        ▼
MySQL Database                   (port 3306, db: ecommerce_db)
```

**Important note:** `application.properties` sets `server.port=8181`.  
`frontend/src/services/api.js` sets `API_BASE_URL = 'http://localhost:8181/api'`.  
The README describes port 8080, but the actual runtime configuration is **port 8181**.  
This is a factual discrepancy a tool like Code0 may or may not catch — a key test point.

---

## 4. Folder Structure

```
SimpleShop-Ecommerce/
│
├── README.md
├── .gitignore
├── Code0_QA_Assessment_Workbook.xlsx      ← pre-existing assessment artefact
│
├── database/
│   └── ecommerce.sql                      ← optional SQL seed script
│
├── backend/
│   ├── pom.xml                            ← Maven build, Java 17, Spring Boot 3.5.16
│   ├── mvnw / mvnw.cmd                    ← Maven wrapper scripts
│   └── src/
│       ├── main/
│       │   ├── java/com/examplesimpleshop/ecommerce/
│       │   │   ├── EcommerceApplication.java          ← Spring Boot entry point
│       │   │   ├── config/
│       │   │   │   ├── CorsConfig.java                ← CORS: allows localhost:3000
│       │   │   │   └── DataInitializer.java           ← Seeds 4 categories, 10 products, 2 users
│       │   │   ├── controller/
│       │   │   │   ├── UserController.java            ← /api/users
│       │   │   │   ├── ProductController.java         ← /api/products
│       │   │   │   ├── OrderController.java           ← /api/orders
│       │   │   │   ├── CategoryController.java        ← /api/categories
│       │   │   │   ├── DashboardController.java       ← /api/dashboard/counts
│       │   │   │   └── ApiExceptionHandler.java       ← @RestControllerAdvice
│       │   │   ├── dto/
│       │   │   │   ├── LoginRequest.java
│       │   │   │   ├── RegisterRequest.java
│       │   │   │   ├── ProductRequest.java
│       │   │   │   ├── OrderRequest.java
│       │   │   │   └── OrderItemRequest.java
│       │   │   ├── entity/
│       │   │   │   ├── User.java
│       │   │   │   ├── Product.java
│       │   │   │   ├── Category.java
│       │   │   │   ├── Order.java
│       │   │   │   ├── OrderItem.java
│       │   │   │   ├── Role.java                      ← enum: USER, ADMIN
│       │   │   │   └── OrderStatus.java               ← enum: PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED
│       │   │   ├── repository/
│       │   │   │   ├── UserRepository.java
│       │   │   │   ├── ProductRepository.java
│       │   │   │   ├── OrderRepository.java
│       │   │   │   └── CategoryRepository.java
│       │   │   └── service/
│       │   │       ├── UserService.java
│       │   │       ├── ProductService.java
│       │   │       ├── OrderService.java
│       │   │       ├── CategoryService.java
│       │   │       └── DashboardService.java
│       │   └── resources/
│       │       └── application.properties
│       └── test/
│           └── java/.../EcommerceApplicationTests.java
│
└── frontend/
    ├── package.json                        ← React 19, Bootstrap 5, Axios, React Router 6, Vite 8
    ├── vite.config.js
    ├── index.html
    └── src/
        ├── main.jsx                        ← React entry point, Bootstrap imported here
        ├── App.jsx                         ← Router setup, global state (user, cart)
        ├── App.css
        ├── index.js                        ← Pointer comment only (entry is main.jsx)
        ├── components/
        │   ├── Navbar.jsx
        │   ├── Footer.jsx
        │   ├── ProductCard.jsx
        │   ├── ProductForm.jsx
        │   ├── ProtectedRoute.jsx
        │   ├── Loading.jsx
        │   └── ErrorMessage.jsx
        ├── pages/
        │   ├── Home.jsx
        │   ├── Products.jsx
        │   ├── ProductDetails.jsx
        │   ├── Categories.jsx
        │   ├── Login.jsx
        │   ├── Register.jsx
        │   ├── Cart.jsx
        │   ├── Checkout.jsx
        │   ├── MyOrders.jsx
        │   ├── OrderDetails.jsx
        │   ├── AdminDashboard.jsx
        │   ├── AdminProducts.jsx
        │   ├── AddProduct.jsx
        │   ├── EditProduct.jsx
        │   ├── AdminCategories.jsx
        │   ├── AdminOrders.jsx
        │   ├── AdminOrderDetails.jsx
        │   └── AdminUsers.jsx
        └── services/
            └── api.js                      ← All Axios calls; API_BASE_URL = http://localhost:8181/api
```

---

## 5. Important Files — Reference Points for Code0 Testing

| # | File | Why It Matters |
|---|---|---|
| 1 | `EcommerceApplication.java` | Spring Boot application entry point; `@SpringBootApplication` |
| 2 | `application.properties` | Server port 8181, MySQL URL, JPA config |
| 3 | `CorsConfig.java` | Allows only `http://localhost:3000`; cross-origin setup |
| 4 | `DataInitializer.java` | Seeds 4 categories, 10 products, 2 users on first startup |
| 5 | `UserService.java` | Register (email dedup, lowercase), login (plain-text password compare) |
| 6 | `OrderService.java` | Transactional order creation with stock deduction; cancellation restores stock |
| 7 | `ProductService.java` | CRUD + keyword search + category filter; `copyFields()` helper |
| 8 | `CategoryService.java` | Prevents deletion if products reference the category |
| 9 | `DashboardService.java` | Returns counts of products, categories, users, orders via 4 repositories |
| 10 | `ApiExceptionHandler.java` | `@RestControllerAdvice`; handles 4 exception types |
| 11 | `Order.java` | 12 fields; `@OneToMany` to `OrderItem`; `addItem()` helper method |
| 12 | `OrderRepository.java` | Custom query: `findByUserIdOrderByOrderDateDesc()`, `countByUserId()` |
| 13 | `ProductRepository.java` | Custom queries: keyword search, by-category, exists-by-category |
| 14 | `api.js` (frontend) | All 20 API functions; `API_BASE_URL = http://localhost:8181/api` |
| 15 | `App.jsx` | React Router setup; global user/cart state; 15 routes including protected admin routes |
| 16 | `ProtectedRoute.jsx` | Guards user and admin routes; `adminOnly` prop redirects non-admins |
| 17 | `Checkout.jsx` | Builds `OrderRequest` payload from cart + user; navigates to order on success |
| 18 | `OrderController.java` | `PUT /api/orders/{id}/status` extracts status from `Map<String, String>` body |
| 19 | `ProductController.java` | `GET /api/products` with optional `keyword` and `categoryId` query params |
| 20 | `pom.xml` | Spring Boot 3.5.16, Java 17, mysql-connector-j, h2 (test only), validation starter |

---

## 6. Key Functions and Methods

### Backend

| Function | Class | Description |
|---|---|---|
| `main()` | `EcommerceApplication` | Launches Spring Boot app with `SpringApplication.run()` |
| `loadSampleData()` | `DataInitializer` | `CommandLineRunner` bean; seeds DB on first run if tables are empty |
| `register()` | `UserService` | Validates email uniqueness (case-insensitive), sets role to `USER`, saves |
| `login()` | `UserService` | Finds by email (case-insensitive), compares plain-text password |
| `create()` | `OrderService` | `@Transactional`; validates user, iterates items, deducts stock, calculates total |
| `updateStatus()` | `OrderService` | `@Transactional`; blocked if already `CANCELLED`; cancellation restores stock |
| `getAll()` | `OrderService` | Returns all orders sorted by `orderDate` descending (in-memory sort) |
| `copyFields()` | `ProductService` | Private helper mapping `ProductRequest` fields onto a `Product` entity |
| `delete()` | `CategoryService` | Throws `IllegalArgumentException` if products still reference the category |
| `getCounts()` | `DashboardService` | Returns `Map` with four `count()` calls |
| `addCorsMappings()` | `CorsConfig` | Applies CORS to `/api/**`; allows GET, POST, PUT, DELETE, OPTIONS |
| `handleBadRequest()` | `ApiExceptionHandler` | Maps `IllegalArgumentException` → 400 |
| `handleValidation()` | `ApiExceptionHandler` | Maps `MethodArgumentNotValidException` → 400 with first field error message |
| `handleDatabaseConstraint()` | `ApiExceptionHandler` | Maps `DataIntegrityViolationException` → 400 |

### Frontend

| Function | File | Description |
|---|---|---|
| `handleAddToCart()` | `App.jsx` | Adds product to cart; respects stock limit; alerts on stock breach |
| `handleIncrease()` | `App.jsx` | Increments cart item quantity; blocked at stock ceiling |
| `handleDecrease()` | `App.jsx` | Decrements quantity; removes item when it reaches 0 |
| `handleLogin()` / `handleLogout()` | `App.jsx` | Updates user state and localStorage |
| `getStoredUser()` / `getStoredCart()` | `App.jsx` | Reads from localStorage with try/catch fallback |
| `handleSubmit()` | `Checkout.jsx` | Posts `OrderRequest` to API; clears cart; navigates to order details |
| All 20 exported functions | `api.js` | Thin Axios wrappers for every backend endpoint |

---

## 7. Entity Relationships

```
Category (1) ──────── (*) Product
Product   (1) ──────── (*) OrderItem
Order     (1) ──────── (*) OrderItem
User      (1) ──────── (*) Order
```

- `Product.category` → `@ManyToOne` EAGER fetch; `@JoinColumn(name="category_id")`
- `Order.user` → `@ManyToOne` EAGER fetch; `@JsonIgnore` prevents circular serialisation
- `Order.items` → `@OneToMany` CASCADE ALL, orphanRemoval=true
- `OrderItem.order` → `@ManyToOne` LAZY fetch; `@JsonIgnore`
- `OrderItem.product` → `@ManyToOne` EAGER fetch
- `User.orders` → `@OneToMany` with `@JsonIgnore`

---

## 8. API Endpoint Summary

### Users  (`/api/users`)
| Method | Path | Description |
|---|---|---|
| POST | `/register` | Create user; always assigns `Role.USER` |
| POST | `/login` | Authenticate; returns `User` object |
| GET  | `/` | List all users |

### Products  (`/api/products`)
| Method | Path | Description |
|---|---|---|
| GET    | `/` | All products; optional `?keyword=` or `?categoryId=` |
| GET    | `/{id}` | Single product |
| POST   | `/` | Create product |
| PUT    | `/{id}` | Update product |
| DELETE | `/{id}` | Delete product |

### Categories  (`/api/categories`)
| Method | Path | Description |
|---|---|---|
| GET    | `/` | All categories |
| GET    | `/{id}` | Single category |
| POST   | `/` | Create category |
| PUT    | `/{id}` | Update category |
| DELETE | `/{id}` | Delete category (blocked if products exist) |

### Orders  (`/api/orders`)
| Method | Path | Description |
|---|---|---|
| GET  | `/` | All orders sorted by date desc |
| GET  | `/{id}` | Single order |
| GET  | `/user/{userId}` | Orders for a user |
| POST | `/` | Create order (transactional; deducts stock) |
| PUT  | `/{id}/status` | Update order status |

### Dashboard  (`/api/dashboard`)
| Method | Path | Description |
|---|---|---|
| GET | `/counts` | Returns products/categories/users/orders counts |

---

## 9. Database Configuration

- **Database:** `ecommerce_db` on MySQL at `localhost:3306`
- **Credentials (default):** `root` / `root`
- **DDL strategy:** `hibernate.ddl-auto=update` (creates/updates tables from entities)
- **Timezone:** `Asia/Kolkata`
- **SQL logging:** `spring.jpa.show-sql=true`, `format_sql=true`
- **Tables created by Hibernate:** `users`, `products`, `categories`, `orders`, `order_items`

---

## 10. Frontend State Management

- **User state:** Stored in React `useState` in `App.jsx`; persisted to `localStorage` under key `simpleshopUser`
- **Cart state:** Stored in React `useState` in `App.jsx`; persisted to `localStorage` under key `simpleshopCart`
- **No Redux or Context API** — state is passed as props down the component tree
- **Route protection:** `ProtectedRoute` component wraps user and admin routes; `adminOnly` prop enforces `Role.ADMIN`

---

## 11. Module Dependency Map

```
App.jsx
 ├── components/Navbar.jsx
 ├── components/Footer.jsx
 ├── components/ProtectedRoute.jsx
 ├── pages/Home.jsx          → services/api.js (getProducts, getCategories)
 │                           → components/ProductCard.jsx
 ├── pages/Products.jsx      → services/api.js
 │                           → components/ProductCard.jsx
 ├── pages/ProductDetails.jsx→ services/api.js
 ├── pages/Checkout.jsx      → services/api.js (createOrder)
 ├── pages/MyOrders.jsx      → services/api.js (getOrdersByUser)
 ├── pages/Login.jsx         → services/api.js (loginUser)
 ├── pages/Register.jsx      → services/api.js (registerUser)
 ├── pages/AdminDashboard.jsx→ services/api.js (getDashboardCounts)
 ├── pages/AdminProducts.jsx → services/api.js
 ├── pages/AddProduct.jsx    → services/api.js
 ├── pages/EditProduct.jsx   → services/api.js
 ├── pages/AdminCategories.jsx→ services/api.js
 ├── pages/AdminOrders.jsx   → services/api.js
 └── pages/AdminUsers.jsx    → services/api.js
```

Backend dependency chain:
```
Controller → Service → Repository → JPA/Hibernate → MySQL
ProductService also depends on CategoryRepository (to validate categoryId on create/update)
CategoryService also depends on ProductRepository (to block deletion if products exist)
OrderService depends on UserRepository + ProductRepository + OrderRepository
DashboardService depends on all 4 repositories
```

---

## 12. External Libraries and Dependencies

### Backend (pom.xml)
| Dependency | Purpose |
|---|---|
| `spring-boot-starter-web` | REST controllers, embedded Tomcat |
| `spring-boot-starter-data-jpa` | JPA + Hibernate |
| `spring-boot-starter-validation` | Bean validation (`@NotBlank`, `@Email`, etc.) |
| `mysql-connector-j` | MySQL JDBC driver (runtime scope) |
| `h2` | In-memory DB for tests only (test scope) |
| `spring-boot-starter-test` | JUnit 5, Mockito (test scope) |

### Frontend (package.json)
| Dependency | Version | Purpose |
|---|---|---|
| `react` | 19.3.0 | UI library |
| `react-dom` | 19.3.0 | DOM renderer |
| `react-router-dom` | 6.30.6 | Client-side routing |
| `axios` | 1.20.0 | HTTP client |
| `bootstrap` | 5.3.8 | CSS/JS UI framework |
| `vite` | 8.3.1 | Dev server and build tool |
| `@vitejs/plugin-react` | 6.1.1 | Vite plugin for React/JSX |

---

## 13. Known Factual Discrepancies in the Repository

These are real discrepancies found during analysis. They serve as important test anchors for evaluating Code0's accuracy:

| # | Discrepancy | Actual Code | README Claims |
|---|---|---|---|
| 1 | Backend server port | `server.port=8181` in `application.properties` | `http://localhost:8080` throughout README |
| 2 | Frontend API base URL | `http://localhost:8181/api` in `api.js` | README says port 8080 |
| 3 | `index.js` role | Contains only a comment, not an entry point | Could be misidentified as entry |
| 4 | Password storage | Plain-text comparison in `UserService.login()` | README acknowledges in security disclaimer |

---

## 14. Reference Questions for Code0 Testing

The following questions are derived from the actual source code. They have definitive, verifiable answers and are suitable for assessing Code0's accuracy:

| # | Question | Verifiable Answer Source |
|---|---|---|
| Q01 | What is the main entry point of the backend application? | `EcommerceApplication.java` — `main()` calls `SpringApplication.run()` |
| Q02 | What port does the backend server run on? | `server.port=8181` in `application.properties` |
| Q03 | Which file configures CORS and what origin is allowed? | `CorsConfig.java`; allows `http://localhost:3000` |
| Q04 | How does `OrderService.create()` handle insufficient stock? | Throws `IllegalArgumentException("Not enough stock for product: ...")` |
| Q05 | What happens when an order is cancelled in `OrderService.updateStatus()`? | Stock is restored to each product via a loop |
| Q06 | What custom query methods does `ProductRepository` define? | `findByNameContainingIgnoreCase`, `findByCategoryId`, `existsByCategoryId` |
| Q07 | What role does a newly registered user receive? | Always `Role.USER` (set in `UserService.register()`) |
| Q08 | How is the cart persisted on the frontend? | `localStorage` under key `simpleshopCart` |
| Q09 | Which Spring annotation is used to handle exceptions globally? | `@RestControllerAdvice` on `ApiExceptionHandler` |
| Q10 | What does `DataInitializer` seed in the database? | 4 categories, 10 products, 2 users (admin + demo user) |
| Q11 | What is the relationship between `Category` and `Product`? | `Category` → one-to-many `Product`; `Product` has `@ManyToOne` to `Category` |
| Q12 | How does `CategoryService.delete()` protect referential integrity? | Calls `productRepository.existsByCategoryId(id)`; throws exception if true |
| Q13 | What frontend file contains all API calls and what is the base URL? | `src/services/api.js`; `API_BASE_URL = 'http://localhost:8181/api'` |
| Q14 | What is the purpose of `ProtectedRoute.jsx`? | Guards routes; redirects unauthenticated users to `/login`; redirects non-admins if `adminOnly=true` |
| Q15 | List all five `OrderStatus` enum values | `PENDING`, `CONFIRMED`, `SHIPPED`, `DELIVERED`, `CANCELLED` |

---

*End of Repository Analysis*
