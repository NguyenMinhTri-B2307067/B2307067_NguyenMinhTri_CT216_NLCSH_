@extends('layouts.app')

@section('content')

<link rel="stylesheet" href="{{ asset('css/style.css') }}">

<div class="hero-section">
    <div class="container">
        <div class="row align-items-center">
            <!-- Tăng độ rộng cột chữ lên col-lg-7 để có không gian thở -->
            <div class="col-lg-7 position-relative z-3">
                <h1 class="display-3 fw-bold mb-3 text-white">
                    Expand Your <br> <span style="color: #B5F5F5;">Collection.</span>
                </h1>
                
                <p class="text-secondary mb-5" style="font-size: 1.15rem; max-width: 500px; line-height: 1.6;">
                    Discover exclusive, limited-edition figures and statues. Curated for the elite collector who demands perfection in every detail.
                </p>
                
                <!-- Khu vực Nút bấm -->
                <div class="d-flex flex-wrap gap-4 mb-5">
                    <button class="btn btn-cyan fw-bold px-5 py-3 rounded-pill d-flex align-items-center">
                        Shop New Arrivals <i class="bi bi-arrow-right ms-2 fs-5"></i>
                    </button>
                    <button class="btn btn-outline-cyan px-5 py-3 rounded-pill d-flex align-items-center">
                        <i class="bi bi-play-circle me-2 fs-5"></i> Watch Trailer
                    </button>
                </div>
                
                <!-- Khu vực Chỉ số -->
                <div class="d-flex gap-5 mt-5">
                    <div>
                        <h2 class="fw-bold mb-0 text-white">500+</h2>
                        <small class="text-secondary fw-bold" style="letter-spacing: 1.5px; font-size: 0.7rem;">PREMIUM FIGURES</small>
                    </div>
                    <div>
                        <h2 class="fw-bold mb-0 text-white">24h</h2>
                        <small class="text-secondary fw-bold" style="letter-spacing: 1.5px; font-size: 0.7rem;">EARLY ACCESS</small>
                    </div>
                    <div>
                        <h2 class="fw-bold mb-0 text-white">10k</h2>
                        <small class="text-secondary fw-bold" style="letter-spacing: 1.5px; font-size: 0.7rem;">ELITE MEMBERS</small>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>

<div class="container mt-5 pb-5">
    <!-- CẬP NHẬT: Render Categories tự động từ Database -->
    <div class="d-flex gap-3 mb-5 overflow-auto pb-2" style="white-space: nowrap;">
        <a href="#" class="category-pill active">All Collections</a>
        @foreach($categories as $category)
            <a href="#" class="category-pill">{{ $category->name }}</a>
        @endforeach
    </div>

    <div class="d-flex justify-content-between align-items-center mb-4">
        <h3 class="fw-bold mb-0">Recommended For You</h3>
        <a href="#" class="text-cyan text-decoration-none" style="font-size: 0.9rem;">View All &rsaquo;</a>
    </div>

    <div class="row g-4">
        @foreach($products as $product)
            <div class="col-12 col-md-6 col-lg-3">
                <div class="product-card h-100 p-3 position-relative">
                    <div class="position-absolute top-0 start-0 p-3 z-3">
                        
                        <!-- CẬP NHẬT 1: Dùng biến series_name thay vì category name -->
                        <span class="badge bg-dark border border-secondary mb-1">
                            {{ strtoupper($product->series_name ?? 'COLLECTION') }}
                        </span><br>
                        
                        <!-- CẬP NHẬT 2: Gọi thẳng điểm CRM từ Database -->
                        <span class="badge-crm">
                            <i class="bi bi-database me-1"></i>+{{ $product->reward_points }} Pts
                        </span>
                    </div>
                    
                    <!-- CẬP NHẬT 3: Cơ chế xử lý link ảnh thông minh đã được thêm vào -->
                    <img src="{{ \Illuminate\Support\Str::startsWith($product->image_url, 'http') ? $product->image_url : asset('storage/' . $product->image_url) }}" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;" alt="{{ $product->name }}">
                    
                    <div class="d-flex justify-content-between align-items-end">
                        <div>
                            <h6 class="text-white fw-bold mb-1">{{ \Illuminate\Support\Str::limit($product->name, 20) }}</h6>
                            
                            <!-- CẬP NHẬT 4: Chuyển đổi định dạng giá sang USD ($) -->
                            <span class="text-secondary">${{ number_format($product->price, 2) }}</span>
                        </div>
                        <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                    </div>
                </div>
            </div>
        @endforeach
    </div>
</div>
@endsection