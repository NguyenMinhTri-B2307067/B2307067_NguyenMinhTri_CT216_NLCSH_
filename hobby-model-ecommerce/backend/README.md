# Backend

Thư mục này quản lý Laravel, API và toàn bộ nghiệp vụ của ELITE PC:

- `app`: controller, model, service, event và middleware.
- `routes`: route Storefront, Admin, API và broadcasting.
- `database`: migration, factory và seeder.
- `tests`: kiểm thử feature/unit.
- `config`, `storage`, `lang`: cấu hình và dữ liệu runtime.

## Chạy toàn bộ hệ thống

```powershell
cd backend
composer install
npm --prefix ../frontend install
composer run dev
```

`composer run dev` khởi động Laravel, queue, Reverb và Vite Frontend cùng lúc.

## Chỉ chạy Backend

```powershell
php artisan serve
```

## Kiểm thử

```powershell
php artisan test --compact
```
