# Phase 0 — System Analysis & Architecture

## 1. Requirements analysis

Hệ thống phục vụ bán mô hình sưu tầm, đồng thời biến dữ liệu giao dịch thành hồ sơ CRM và hành động marketing. Phạm vi bắt buộc gồm e-commerce đầy đủ, song ngữ VI/EN, loyalty, recommendation theo nội dung, Customer 360/RFM, abandoned-cart email, admin dashboard, REST API, database thật và responsive UI. Số tiền lưu nguyên giá trị VND; code trạng thái/segment trong database không phụ thuộc locale.

Yêu cầu phi chức năng: tính đúng tồn kho và tiền trong transaction, không tin giá frontend, ownership trên tài nguyên khách hàng, idempotency khi cộng điểm/gửi reminder, audit lịch sử trạng thái, không lộ secrets/password, giao diện mobile-first và dữ liệu dashboard lấy từ database.

## 2. Actors và use cases

| Actor | Use cases chính |
|---|---|
| Customer | Auth/reset password, profile/language, browse/search/filter, product detail/recommendation, cart, checkout, order tracking/history, loyalty history, email automation |
| Admin | Dashboard, product/category/brand CRUD, order workflow, customer list/Customer 360, CRM metrics, loyalty audit, automation logs/manual trigger, VI/EN |
| Scheduler | Chạy abandoned-cart job mỗi ngày |
| SMTP | Nhận welcome/reset/order/abandoned-cart email đã cá nhân hóa ngôn ngữ |

## 3. Technology stack decision

Source ban đầu đã dùng Laravel/Blade nên hệ thống tiếp tục Laravel 12 thay vì viết lại Node/Vue. Laravel cung cấp routing, secure session cookie, CSRF, validation, rate limiting, mail, scheduler, transaction và Eloquent phù hợp quy mô niên luận. PostgreSQL 17 là database mục tiêu; SQLite in-memory chỉ dùng cho test. Bootstrap 5 + CSS riêng đảm bảo responsive và giảm độ phức tạp build.

## 4. Architecture

```mermaid
flowchart LR
    UI["Blade responsive UI / REST client"] --> R["Web & API Routes"]
    R --> C["Controllers + validation"]
    C --> S["Domain Services"]
    S --> E["Eloquent models / query layer"]
    E --> P[(PostgreSQL)]
    S --> M["Laravel Mail"] --> SMTP["SMTP / Mailpit"]
    CRON["Laravel Scheduler"] --> MAS["MarketingAutomationService"]
    MAS --> M
```

Controller chỉ điều phối request/response. Nghiệp vụ nằm ở `CartService`, `CheckoutService`, `OrderService`, `LoyaltyService`, `CRMService`, `RecommendationService`, `EmailService`, `MarketingAutomationService`. Dashboard queries được đóng trong controller nhỏ vì là read-model aggregation, không thay đổi nghiệp vụ.

## 5. Folder structure

```text
app/Http/Controllers/{Admin}
app/Http/Middleware
app/Models
app/Services
app/Support
config
database/{migrations,seeders,factories}
lang/{vi,en}
resources/views/{admin,auth,cart,checkout,orders,products,profile}
routes/{web,console}.php
tests/{Feature,Unit}
docs
```

## 6. ERD và relationships

```mermaid
erDiagram
    USERS ||--|| CARTS : owns
    USERS ||--o{ ORDERS : places
    USERS ||--o{ POINT_TRANSACTIONS : receives
    CATEGORIES ||--o{ PRODUCTS : classifies
    BRANDS ||--o{ PRODUCTS : manufactures
    PRODUCTS ||--o{ PRODUCT_IMAGES : has
    PRODUCTS }o--o{ TAGS : tagged
    CARTS ||--o{ CART_ITEMS : contains
    PRODUCTS ||--o{ CART_ITEMS : selected
    ORDERS ||--|{ ORDER_ITEMS : snapshots
    ORDERS ||--o{ ORDER_STATUS_HISTORY : audits
    ORDERS ||--o| POINT_TRANSACTIONS : awards
    CARTS ||--o{ MARKETING_AUTOMATION_LOGS : triggers
    PRODUCTS ||--o{ PRODUCT_VIEWS : records
```

Các bảng: `users`, `categories`, `brands`, `products`, `product_images`, `tags`, `product_tag`, `carts`, `cart_items`, `orders`, `order_items`, `order_status_history`, `point_transactions`, `password_reset_tokens`, `marketing_automation_logs`, `product_views`; bảng Laravel hạ tầng gồm `sessions`, `cache`, `jobs`, `failed_jobs`.

Constraints quan trọng: email/SKU/slug/order_code unique; một cart mỗi user; một product mỗi cart; một point transaction theo order; FK với cascade/restrict/null phù hợp; index cho status, timestamp, search dimensions; giá và số lượng không âm được kiểm tra ở validation/service; product soft delete giữ lịch sử order snapshot.

## 7. API list

- Auth: `POST /api/auth/register|login|logout|forgot-password|reset-password`, `GET /api/auth/me`.
- Profile: `GET|PUT /api/profile`, `PATCH /api/profile/password|language`.
- Catalog: `GET /api/products`, `/api/products/{id}`, `/api/products/slug/{slug}`, `/api/products/{id}/recommendations`.
- Cart/checkout/order: `GET /api/cart`, `POST|PATCH|DELETE /api/cart/items`, `POST /api/checkout`, `GET /api/orders[/{id}]`.
- Admin: dashboard; product/category/brand CRUD; order list/detail/status; customer list/360/orders/points; automation logs/manual run.

Chi tiết request/response ở `docs/openapi.yaml`.

## 8. Sitemap

Customer: `/`, `/products`, `/products/:slug`, `/login`, `/register`, `/forgot-password`, `/reset-password`, `/profile`, `/cart`, `/checkout`, `/orders`, `/orders/:id`.

Admin: `/admin`, `/admin/products`, `/admin/products/create|:id/edit`, `/admin/orders`, `/admin/orders/:id`, `/admin/customers`, `/admin/customers/:id`, `/admin/automation`.

## 9. Core workflows

Checkout: authenticate → load cart → lock products → validate active/stock → calculate server-side price/shipping → create order + item snapshots + history → decrement stock → clear cart → commit → confirmation email.

Order completion: validate transition → lock order → update status/history → if first transition to `COMPLETED`, calculate `floor(total/10000)` → create unique point transaction → increment user balance → set `points_awarded` in the same transaction.

## 10. Security strategy

- Password uses Laravel adaptive hash; serialization hides password/remember token.
- Encrypted/signed session cookie, CSRF for web mutations, session regeneration after login, logout invalidation.
- Login/reset throttling, centralized Laravel exception response, strict request validation.
- `auth` + `admin` middleware; order/cart ownership checks; no client price accepted.
- Eloquent parameter binding prevents SQL injection; Blade escapes output; secrets stay in `.env`.
- Production: HTTPS, secure cookie, `APP_DEBUG=false`, narrow CORS/reverse proxy, rotated SMTP/database credentials.

## 11. i18n strategy

`SetLocale` resolves authenticated `preferred_language`, then session locale, then `vi`. UI text uses `lang/vi/messages.php` and `lang/en/messages.php`; product/category content uses bilingual columns with Vietnamese fallback. `Format` handles VND and locale dates. Language switch saves session and user preference without a full application restart (only refreshes the current server-rendered page). Email chooses `preferred_language`, fallback `vi`.

## 12. Recommendation architecture

Candidates exclude current/inactive/deleted/out-of-stock products. Score: same category +3, brand +2, series +3, each shared tag +1. Sort score descending with deterministic ID tie-break, return top 6. Score is exposed for demo/explanation; no randomness.

## 13. CRM architecture

Customer 360 aggregates completed orders only for spending/AOV/RFM and derives favorite category/brand from item quantities. Priority: `INACTIVE` (>90 days) → `HIGH_VALUE` (configured threshold) → `LOYAL` (≥5 completed) → `ACTIVE` (≥2) → `NEW`. Code remains language-neutral and UI translates labels.

## 14. Automation architecture

Daily scheduler → `MarketingAutomationService` → carts with items and `updated_at <= now-24h` → compare successful log `cart_updated_at` → localized `EmailService` → SUCCESS/FAILED log. Unchanged cart is skipped; a changed cart creates a new version eligible after 24 hours. Admin trigger calls the exact same service.

## 15. Development plan and completed phases

1. Foundation/schema/auth/i18n.
2. Catalog/search/filter/recommendation/views.
3. Cart/transactional checkout/customer orders.
4. Admin dashboard/catalog/order workflow.
5. Customer 360/RFM/segmentation/atomic loyalty.
6. Localized email/abandoned-cart scheduler/logs.
7. Responsive polish, meaningful seed, REST docs, security/database audit and integration tests.
