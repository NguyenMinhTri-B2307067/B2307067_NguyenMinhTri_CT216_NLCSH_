<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NMT Collect - E-commerce</title>
  
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
   
    <link rel="stylesheet" href="{{ asset('css/style.css') }}">
    <link rel="stylesheet" href="{{ asset('css/navbar.css') }}">

    <link rel="stylesheet" href="{{ asset('css/live-search.css') }}">

    @stack('styles')

    <style>
        body {
            background-color: #0B1117; /* Màu nền tối xanh đen giống thiết kế */
            color: #FFFFFF;
            font-family: 'Inter', 'Segoe UI', sans-serif;
        }
        .text-cyan { color: #66E8E8 !important; }
        .bg-cyan { background-color: #66E8E8 !important; color: #000 !important; border: none; }
        .btn-glow { box-shadow: 0 0 15px rgba(102, 232, 232, 0.4); }
        .navbar-custom { background-color: #0B1117; border-bottom: 1px solid #1F2937; }
        .search-bar { background-color: #1F2937; border: none; color: #fff; border-radius: 8px; }
        .search-bar:focus { background-color: #374151; color: #fff; box-shadow: none; }
    </style>
</head>
<body>

    <nav class="navbar navbar-expand-lg custom-navbar py-3 sticky-top">
    <div class="container">
        <!-- Logo -->
        <a class="navbar-brand fw-bold fs-4" href="#" style="color: #B5F5F5; letter-spacing: 0.5px;">ELITE COLLECT</a>

        <!-- Nút Toggler cho giao diện Mobile -->
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
            <span class="navbar-toggler-icon"></span>
        </button>

        <!-- Khối Menu và Tool bên phải -->
        <div class="collapse navbar-collapse" id="navbarNav">
            
            <!-- Menu Items nằm ở giữa (dùng mx-auto) -->
            <ul class="navbar-nav mx-auto gap-4">
                <li class="nav-item">
                    <a class="nav-link active" href="#">Home</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="#">Explore</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="#">New Arrivals</a>
                </li>
            </ul>

           <div class="d-flex align-items-center gap-4 ms-auto">
    
                <!-- 1. THANH TÌM KIẾM -->
                <div class="search-container position-relative" style="width: 320px;">
                    <form action="/search" method="GET" class="m-0 position-relative">
                        <i class="bi bi-search position-absolute search-icon-left"></i>
                        <input type="text" name="keyword" class="form-control shadow-none elite-search-input" 
                            id="search-keyword" placeholder="Search collection..." autocomplete="off">
                    </form>
                    <div id="search-results-box" class="position-absolute w-100 bg-dark border border-secondary rounded mt-2 d-none shadow-lg" 
                        style="z-index: 1050; max-height: 400px; overflow-y: auto;">
                    </div>
                </div>

                <!-- 2. CÁC ICON HÀNH ĐỘNG (Giỏ hàng & Thông báo) -->
                <!-- Thêm d-flex gap-3 để tách 2 icon ra một chút -->
                <div class="d-flex align-items-center gap-3">
                    <a href="#" class="text-white text-decoration-none fs-5 transition-opacity" style="opacity: 0.8;">
                        <i class="bi bi-cart2"></i>
                    </a>
                    <a href="#" class="text-white text-decoration-none fs-5 transition-opacity" style="opacity: 0.8;">
                        <i class="bi bi-bell"></i>
                    </a>
                </div>

                <!-- 3. AVATAR USER -->
                <a href="#">
                    <!-- Fix cứng width, height và dùng object-fit để dù ảnh có lỗi cũng ra hình tròn đều, không phá layout -->
                    <img src="/duong-dan-anh-cua-ong.jpg" alt="User" 
                        class="rounded-circle border border-secondary" 
                        style="width: 40px; height: 40px; object-fit: cover;">
                </a>
            </div>
            
        </div>
    </div>
</nav>

   <main>
        @yield('content')
    </main>

    <!-- ==========================================
         FOOTER
    =========================================== -->
    <footer class="custom-footer py-5 mt-5">
        <div class="container text-center">
            <!-- Tên thương hiệu màu Cyan -->
            <h4 class="fw-bold mb-4 footer-brand">ELITE COLLECT</h4>
            
            <!-- Danh sách các link -->
            <div class="d-flex justify-content-center gap-4 mb-4 flex-wrap">
                <a href="#" class="footer-link">PRIVACY</a>
                <a href="#" class="footer-link">TERMS</a>
                <a href="#" class="footer-link">SHIPPING</a>
                <a href="#" class="footer-link">SUPPORT</a>
            </div>
            
            <!-- Dòng bản quyền -->
            <p class="footer-copyright mb-0">
                &copy; {{ date('Y') }} ELITE COLLECT. ALL RIGHTS RESERVED.
            </p>
        </div>
    </footer>

    <!-- Bootstrap JS Bundle -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
    <script src="{{ asset('js/live-search.js') }}"></script>

    @stack('scripts')
</body>
</html>