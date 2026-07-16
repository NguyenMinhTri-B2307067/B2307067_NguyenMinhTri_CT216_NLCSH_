<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Elite Collect - E-commerce</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
    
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

    <nav class="navbar navbar-expand-lg navbar-dark navbar-custom py-3">
        <div class="container">
            <a class="navbar-brand fw-bold text-white tracking-wide" href="/">ELITE COLLECT</a>
            
            <div class="collapse navbar-collapse justify-content-center">
                <ul class="navbar-nav mb-2 mb-lg-0 gap-4">
                    <li class="nav-item"><a class="nav-link active text-white" href="#" style="border-bottom: 2px solid #66E8E8;">Home</a></li>
                    <li class="nav-item"><a class="nav-link text-secondary" href="#">Explore</a></li>
                    <li class="nav-item"><a class="nav-link text-secondary" href="#">New Arrivals</a></li>
                </ul>
            </div>

            <div class="d-flex align-items-center gap-3">
                <div class="input-group input-group-sm" style="width: 200px;">
                    <span class="input-group-text bg-transparent border-0 text-secondary" style="position: absolute; z-index: 10; margin-top: 2px;"><i class="bi bi-search"></i></span>
                    <input type="text" class="form-control search-bar ps-5" placeholder="Search collection...">
                </div>
                <a href="#" class="text-white fs-5"><i class="bi bi-cart2"></i></a>
                <a href="#" class="text-white fs-5"><i class="bi bi-bell"></i></a>
                <img src="https://ui-avatars.com/api/?name=Admin&background=66E8E8&color=000" alt="User" class="rounded-circle" width="32" height="32">
            </div>
        </div>
    </nav>

    <main>
        @yield('content')
    </main>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>