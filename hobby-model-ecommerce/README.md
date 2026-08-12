# Elite PC — PC Components, PC Builder, CRM & E-commerce

## Cấu trúc mã nguồn

```text
hobby-model-ecommerce/
├── frontend/   # Blade, JavaScript, CSS, Vite và public assets
├── backend/    # Laravel, API, service, database, migration và test
├── docs/       # Tài liệu dự án
└── docker-compose.yml
```

Backend được cấu hình để đọc Blade và thư mục public từ `frontend`, do đó giao diện và nghiệp vụ được quản lý trong hai thư mục riêng nhưng vẫn chạy như một hệ thống thống nhất.

Niên luận cơ sở của **Nguyễn Minh Trí — B2307067**. Đây là hệ thống thương mại điện tử Laravel 12 cho cửa hàng linh kiện PC, có PC Builder, Mini CRM, loyalty, gợi ý sản phẩm và email automation. Giao diện và email hỗ trợ đầy đủ tiếng Việt/Anh.

## Chức năng

- Customer: đăng ký/đăng nhập/khôi phục mật khẩu, profile, catalog linh kiện, lọc theo socket/chuẩn RAM/form factor, recommendation, cart, checkout, theo dõi đơn và loyalty.
- PC Builder: chọn 8 nhóm linh kiện, kiểm tra CPU–mainboard, RAM–mainboard, mainboard–case, GPU–case, CPU–cooler và công suất nguồn; thêm cả cấu hình vào giỏ trong một lần.
- Admin: dashboard dùng dữ liệu database, CRUD sản phẩm, category/brand REST API, quản lý trạng thái đơn, Customer 360, RFM/segmentation, automation logs và trigger demo.
- Backend: session cookie + CSRF, phân quyền/ownership, validation, transaction checkout và loyalty, cron hằng ngày, email theo ngôn ngữ khách hàng.
- Dữ liệu demo: 24 linh kiện thuộc 8 nhóm, 12 khách hàng, 24 đơn hàng, lịch sử điểm và giỏ hàng bỏ quên.

## Công nghệ và kiến trúc

- PHP 8.2+, Laravel 12, Laravel Reverb, Laravel Echo, Eloquent ORM, Blade, Bootstrap 5, PostgreSQL 17.
- Kiến trúc: Route → Controller → Service → Eloquent/Repository abstraction → Database.
- Tài liệu thiết kế đầy đủ: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
- Đặc tả REST API: [docs/openapi.yaml](docs/openapi.yaml).

## Cài đặt

Yêu cầu: PHP 8.2+, Composer và một database MySQL/PostgreSQL. Nếu máy đã có XAMPP/MySQL như môi trường hiện tại thì **không cần Docker**:

```bash
cd backend
composer install
npm --prefix ../frontend install
php artisan key:generate
php artisan migrate --seed
composer run dev
```

Giữ cấu hình `DB_CONNECTION=mysql` và nhóm `DB_*` hiện có trong `.env`, sau đó mở `http://localhost:8000`. Lệnh `composer run dev` chạy đồng thời web server, queue worker, Reverb WebSocket và Vite trong một terminal.

## Cập nhật theo thời gian thực

- Admin nhận thông báo ngay khi khách hàng tạo đơn mới.
- Khách hàng nhận trạng thái mới và timeline được cập nhật ngay khi admin xử lý đơn.
- Admin dashboard/danh sách đơn tự cập nhật trạng thái đang hiển thị.
- Kênh đơn hàng là private channel; chỉ chủ đơn hoặc admin được phép đăng ký.

Broadcasting dùng Laravel Reverb + Laravel Echo. Queue worker và Reverb đã nằm trong `composer run dev`; không cần mở thêm terminal riêng. Các biến `BROADCAST_CONNECTION`, `REVERB_*` và `VITE_REVERB_*` nằm trong `.env.example`.

Docker chỉ là lựa chọn thay thế để chạy PostgreSQL/Mailpit khi máy chưa có database:

```bash
docker compose up -d
```

Khi dùng phương án này, cần cài Docker Desktop, chuyển `.env` sang PostgreSQL theo `.env.example` và bật extension `pdo_pgsql`. Mailpit sẽ ở `http://localhost:8025`. SQLite được dùng riêng cho kiểm thử tự động.

## Chạy lịch automation

Ở một terminal riêng:

```bash
cd backend
php artisan schedule:work
```

Job `abandoned-cart-reminders` chạy mỗi ngày lúc 08:00. Admin có thể chạy thủ công trên trang Marketing Automation; cả hai cách dùng chung `MarketingAutomationService`.

## Kiểm thử

```bash
cd backend
php artisan test
```

Bộ test dùng SQLite in-memory, không tác động database local. Hiện có test cho PC Builder/compatibility, catalog seed, auth/authorization/i18n, search/filter/recommendation, cart/checkout/ownership, order transition, loyalty chống trùng, CRM/RFM và abandoned-cart anti-spam.

## Tài khoản demo

Chỉ dùng trong môi trường development sau khi chạy seed:

| Vai trò | Email | Mật khẩu |
|---|---|---|
| Admin | `admin@example.com` | `Admin@123` |
| Customer | `customer@example.com` | `Customer@123` |

Customer demo có đơn hoàn tất, loyalty, lịch sử mua và một giỏ hàng cũ hơn 24 giờ.

## Biến môi trường chính

`DB_*`, `SESSION_*`, `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `EMAIL_FROM`, `FRONTEND_URL`, `CRM_HIGH_VALUE_THRESHOLD`. Không commit `.env` hay secrets. Với production, đặt `APP_DEBUG=false`, HTTPS, `SESSION_SECURE_COOKIE=true`, SMTP thật và chạy queue/scheduler bằng process manager.

## Demo đề xuất

1. Mở **Build PC** → chọn Ryzen 5 7600, mainboard B650, RAM DDR5 và các linh kiện còn lại → kiểm tra tương thích → thêm cả bộ vào giỏ.
2. Thử đổi mainboard sang B760 để trình bày cảnh báo sai socket.
3. Admin login → dashboard → mở đơn → chuyển tuần tự đến `COMPLETED` → kiểm tra điểm tự cộng.
4. Admin → Customers → Customer 360 để xem spending, AOV, RFM, segment, favorite category/brand.
5. Admin → Marketing Automation → trigger job → kiểm tra log và email VI/EN trong Mailpit.

## Cấu trúc chính

```text
app/Http/Controllers       Web + REST controllers
app/Services               Checkout, loyalty, CRM, recommendation, email, automation
app/Models                 Eloquent entities
database/migrations        Schema có FK/index/unique/timestamps
database/seeders           Demo dataset
lang/vi, lang/en           Toàn bộ UI translations
resources/views            Customer + admin responsive UI
routes/web.php             Web và /api endpoints
routes/console.php         Scheduled automation
tests/Feature              Integration tests
docs                       Architecture + OpenAPI
```

## Giới hạn triển khai

- Phương thức thanh toán hiện là COD/chuyển khoản, chưa tích hợp cổng thanh toán bên thứ ba vì nằm ngoài scope.
- SMTP mặc định là `log`; đặt `MAIL_MAILER=smtp` để gửi thật.
- Hình demo lấy từ URL công khai; production nên upload ảnh lên object storage/CDN riêng.
