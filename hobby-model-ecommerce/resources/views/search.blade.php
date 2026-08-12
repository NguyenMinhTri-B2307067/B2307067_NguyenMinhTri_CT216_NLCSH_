@extends('layouts.app')

@section('content')
<!-- Link tới file CSS của ông để ăn được class .product-card, .btn-cart-sm, v.v. -->
<link rel="stylesheet" href="{{ asset('css/style.css') }}">

<div class="container py-5">
    <!-- KHU VỰC ĐIỀU HƯỚNG (GO BACK & BREADCRUMB) -->
    <div class="mb-5">
        <!-- Nút Go Back sử dụng Javascript để lùi lại đúng trang trước đó -->
        <a href="javascript:history.back()" class="btn btn-go-back rounded-pill px-4 py-2 text-white mb-4 d-inline-flex align-items-center">
            <i class="bi bi-arrow-left me-2"></i> Go Back
        </a>

        <!-- Breadcrumb -->
        <div class="text-secondary d-flex align-items-center" style="font-size: 1.05rem;">
            <a href="/" class="text-secondary text-decoration-none hover-white">Home</a> 
            <span class="mx-2 fs-5">›</span> 
            <span class="text-secondary">Search</span> 
            <span class="mx-2 fs-5">›</span> 
            <span class="text-white fw-bold text-uppercase">"{{ $keyword }}"</span>
        </div>
    </div>

    <style>
        .btn-go-back {
            border: 1px solid #3d454d;
            background-color: transparent;
            transition: all 0.2s ease-in-out;
        }
        .btn-go-back:hover {
            background-color: #272c31;
            border-color: #4a545e;
            color: #fff;
        }
        .hover-white {
            transition: color 0.2s;
        }
        .hover-white:hover {
            color: #ffffff !important;
        }
    </style>
    
    <!-- Tiêu đề trang kết quả -->
    <div class="mb-5">
        <h3 class="text-white fw-bold mb-2">
            Search Results for: <span style="color: #B5F5F5;">"{{ $keyword }}"</span>
        </h3>
        <p class="text-secondary">Found {{ $products->total() }} items</p>
    </div>

    @if($products->count() > 0)
        <!-- Lưới sản phẩm (Sử dụng cấu trúc row g-4 y hệt trang Home) -->
        <div class="row g-4 mb-5">
            @foreach($products as $product)
                <div class="col-12 col-md-6 col-lg-3">
                    <div class="product-card h-100 p-3 position-relative">
                        <!-- Badges -->
                        <div class="position-absolute top-0 start-0 p-3 z-3">
                            <span class="badge bg-dark border border-secondary mb-1">
                                {{ strtoupper($product->series_name ?? 'COLLECTION') }}
                            </span><br>
                            <span class="badge-crm">
                                <i class="bi bi-database me-1"></i>+{{ $product->reward_points ?? 0 }} Pts
                            </span>
                        </div>
                        
                        <!-- Ảnh sản phẩm -->
                        <a href="{{ route('product.show', $product->slug) }}">
                            <img src="{{ \Illuminate\Support\Str::startsWith($product->image_url, 'http') ? $product->image_url : asset('storage/' . $product->image_url) }}" 
                                 class="img-fluid rounded mb-3 w-100" 
                                 style="object-fit: cover; height: 250px;" 
                                 alt="{{ $product->name }}">
                        </a>
                        
                        <!-- Thông tin sản phẩm -->
                        <div class="d-flex justify-content-between align-items-end">
                            <div>
                                <h6 class="fw-bold mb-1">
                                    <a href="{{ route('product.show', $product->slug) }}" class="text-white text-decoration-none hover-cyan">
                                        {{ \Illuminate\Support\Str::limit($product->name, 20) }}
                                    </a>
                                </h6>
                                <!-- Đã thêm ?? 0 để chống lỗi NULL -->
                                <span class="text-secondary">${{ number_format($product->price ?? 0, 2) }}</span>
                            </div>
                            <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                        </div>
                    </div>
                </div>
            @endforeach
        </div>

        <!-- Thanh phân trang (Pagination) -->
        <div class="d-flex justify-content-center mt-5">
            {{ $products->appends(['keyword' => $keyword])->links('pagination::bootstrap-5') }}
        </div>

    @else
        <!-- Hiển thị giao diện "Suy" khi không tìm thấy gì -->
        <div class="text-center py-5 bg-dark border border-secondary rounded" style="min-height: 400px; display: flex; flex-direction: column; justify-content: center; align-items: center;">
            <i class="bi bi-search text-secondary mb-3" style="font-size: 4rem;"></i>
            <h4 class="text-white fw-bold">No results found</h4>
            <p class="text-secondary mb-4">We couldn't find anything matching <span class="text-white">"{{ $keyword }}"</span>. <br> Try checking your spelling or using less specific terms.</p>
            <a href="/" class="btn fw-bold px-4 py-2 rounded-pill" style="background-color: #B5F5F5; color: #1a1d20;">
                Back to Home
            </a>
        </div>
    @endif
</div>
@endsection