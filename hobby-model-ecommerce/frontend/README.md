# Frontend

Thư mục này quản lý toàn bộ phần giao diện của ELITE PC:

- `resources/views`: Blade Storefront và Admin.
- `resources/js`: bundle `storefront.js`, `admin.js` và mã dùng chung.
- `resources/css`: CSS được Vite biên dịch.
- `public`: front controller, ảnh, stylesheet và build production.

## Lệnh phát triển

```powershell
cd frontend
npm install
npm run dev
```

Build production:

```powershell
npm run build
```

Vite chỉ phụ trách tài nguyên giao diện. Laravel Backend vẫn phải chạy để render Blade và xử lý request.
