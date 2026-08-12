# Cấu trúc Frontend và Backend

Dự án vẫn là một ứng dụng Laravel thống nhất để triển khai đơn giản, nhưng mã nguồn đã được chia theo ranh giới chức năng rõ ràng. Cách tổ chức này giúp thay đổi giao diện khách hàng, trang quản trị hoặc API mà không phải sửa một tệp route/JavaScript chung.

## 1. Storefront — giao diện khách hàng

- Route: `backend/routes/storefront.php`
- Layout: `frontend/resources/views/layouts/app.blade.php`
- View: `frontend/resources/views/home.blade.php`, `products/`, `pc-builder/`, `cart/`, `checkout/`, `orders/`, `profile/`, `auth/`
- JavaScript đầu vào: `frontend/resources/js/storefront.js`
- JavaScript theo chức năng: `frontend/resources/js/storefront/`

Storefront phụ trách xem và tìm kiếm sản phẩm, xây dựng cấu hình PC, tài khoản, giỏ hàng, thanh toán và theo dõi đơn hàng.

## 2. Admin — giao diện quản trị

- Route: `backend/routes/admin.php`
- Controller: `backend/app/Http/Controllers/Admin/`
- Layout: `frontend/resources/views/layouts/admin.blade.php`
- View: `frontend/resources/views/admin/`
- JavaScript đầu vào: `frontend/resources/js/admin.js`
- JavaScript theo chức năng: `frontend/resources/js/admin/`

Mọi route quản trị đều có tiền tố `/admin`, tên `admin.*` và middleware `auth`, `admin`.

## 3. Backend và API

- API: `backend/routes/api.php`
- Controller dùng chung: `backend/app/Http/Controllers/`
- Nghiệp vụ: `backend/app/Services/`
- Dữ liệu: `backend/app/Models/`
- Sự kiện realtime: `backend/app/Events/`
- Phân quyền và locale: `backend/app/Http/Middleware/`

API hiện dùng session/cookie giống giao diện Blade để không làm thay đổi chức năng đăng nhập hiện tại. Nếu tách frontend sang một domain hoặc repository độc lập, bước tiếp theo là dùng Laravel Sanctum cho xác thực API và cấu hình CORS.

## 4. Mã dùng chung

- Cấu hình Axios và Laravel Echo: `frontend/resources/js/bootstrap.js`, `frontend/resources/js/echo.js`
- Tiện ích realtime: `frontend/resources/js/shared/realtime.js`
- Hệ thống kiểu giao diện dùng chung: `frontend/public/css/style.css`

Phần dùng chung chỉ chứa hạ tầng hoặc design system; logic đặc thù Storefront/Admin nằm trong thư mục tương ứng.

## 5. Điểm lắp ghép

`backend/routes/web.php` chỉ nạp ba tệp route:

1. `storefront.php`
2. `admin.php`
3. `api.php`

`frontend/vite.config.js` biên dịch hai bundle JavaScript độc lập. Layout khách hàng chỉ tải `storefront.js`; layout quản trị chỉ tải `admin.js`.

## 6. Kiểm tra sau khi thay đổi

```powershell
cd backend
php artisan route:list --except-vendor
npm --prefix ../frontend run build
php artisan test --compact
```

Ba lệnh lần lượt kiểm tra route, biên dịch tài nguyên giao diện và chạy kiểm thử hồi quy.
