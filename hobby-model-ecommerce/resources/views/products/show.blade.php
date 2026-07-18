@extends('layouts.app')

@push('styles')
    <link rel="stylesheet" href="{{ asset('css/product-detail.css') }}">
@endpush

@section('content')
<div class="container mt-4">
    
    <!-- Breadcrumb -->
    <div class="mb-4">
        <a href="/" class="breadcrumb-link">Home</a> 
        <span class="text-secondary mx-2">&rsaquo;</span>
        <a href="#" class="breadcrumb-link">Collectibles</a>
        <span class="text-secondary mx-2">&rsaquo;</span>
        <a href="#" class="breadcrumb-link">{{ $product->series_name ?? 'Series' }}</a>
        <span class="text-secondary mx-2">&rsaquo;</span>
        <span class="text-white" style="font-size: 0.85rem;">{{ $product->name }}</span>
    </div>

    <div class="row g-5 mb-5">
        <!-- ==============================
             CỘT TRÁI: IMAGE GALLERY
        =============================== -->
        <div class="col-lg-7">
            <div class="d-flex gap-3 h-100">
                <!-- Cột Thumbnails dọc -->
                <div class="d-flex flex-column gap-3">
                    <img src="{{ asset('storage/' . $product->image_url) }}" class="gallery-thumbnail active" alt="Thumb 1">
                    <img src="{{ asset('storage/' . $product->image_url) }}" class="gallery-thumbnail" alt="Thumb 2" style="filter: brightness(0.5);">
                    <img src="{{ asset('storage/' . $product->image_url) }}" class="gallery-thumbnail" alt="Thumb 3" style="filter: brightness(0.5);">
                </div>
                
                <!-- Ảnh Chính -->
                <div class="position-relative w-100 bg-dark rounded flex-grow-1 d-flex align-items-center justify-content-center p-4" style="border: 1px solid #1F2937;">
                    <!-- Badges (Exclusive) -->
                    <div class="position-absolute top-0 start-0 p-3 z-3">
                        <span class="badge mb-1 d-block" style="background-color: rgba(181, 245, 245, 0.1); color: #B5F5F5; border: 1px solid rgba(181, 245, 245, 0.3);">EXCLUSIVE</span>
                        <span class="badge" style="background-color: rgba(255, 255, 255, 0.1); color: #fff; border: 1px solid #374151;">1/100 MINTED</span>
                    </div>
                    <img src="{{ \Illuminate\Support\Str::startsWith($product->image_url, 'http') ? $product->image_url : asset('storage/' . $product->image_url) }}" class="img-fluid rounded" alt="{{ $product->name }}" style="max-height: 500px; object-fit: contain;">
                </div>
            </div>
        </div>

        <!-- ==============================
             CỘT PHẢI: CHI TIẾT SẢN PHẨM
        =============================== -->
        <div class="col-lg-5">
            <!-- Đánh giá & Series -->
            <div class="d-flex align-items-center mb-2">
                <span class="text-cyan fw-bold me-3" style="font-size: 0.85rem; letter-spacing: 1px;">{{ strtoupper($product->series_name ?? 'SERIES') }}</span>
                <div class="text-warning" style="font-size: 0.8rem;">
                    <i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-fill"></i><i class="bi bi-star-half"></i>
                </div>
                <span class="text-secondary ms-2" style="font-size: 0.8rem;">(43 Reviews)</span>
            </div>

            <!-- Tên sản phẩm -->
            <h2 class="fw-bold text-white mb-3">{{ $product->name }}</h2>

            <!-- Thông số nhanh (Tags giả lập dựa trên sở thích build model) -->
            <div class="d-flex flex-wrap gap-2 mb-4">
                @if($product->scale)
                    <span class="info-tag">Scale: {{ $product->scale->name }}</span>
                @endif
                
                @if($product->material)
                    <span class="info-tag">Material: {{ $product->material->name }}</span>
                @endif
                
                @if($product->brand)
                    <span class="info-tag">Brand: {{ $product->brand->name }}</span>
                @endif
            </div>

            <!-- Khu vực Giá cả -->
            <div class="d-flex align-items-end gap-3 mb-3">
                <h1 class="fw-bold mb-0">${{ number_format($product->price, 2) }}</h1>
                <span class="text-secondary text-decoration-line-through mb-1 fs-5">${{ number_format($product->price + 100, 2) }}</span>
                <span class="badge mb-2" style="background-color: #374151; color: #fff;">Save $100</span>
            </div>

            <!-- Hộp Điểm thưởng (Loyalty Points) -->
            <div class="loyalty-box p-3 rounded mb-4 d-flex align-items-center">
                <i class="bi bi-gem me-2"></i> Earn {{ $product->reward_points }} Loyalty Points with this purchase
            </div>

            <!-- Chọn số lượng & Trạng thái kho -->
            <div class="d-flex align-items-center gap-4 mb-4">
                <div class="quantity-box d-flex align-items-center">
                    <button type="button" id="btn-minus" class="btn-qty" {{ $product->stock_quantity == 0 ? 'disabled' : '' }}>-</button>
                    
                    <input type="text" id="qty-input" class="text-center" value="{{ $product->stock_quantity == 0 ? 0 : 1 }}" readonly 
                        data-max="{{ $product->stock_quantity }}" style="width: 50px; background: transparent; color: white; border: none; outline: none;">
                    
                    <button type="button" id="btn-plus" class="btn-qty" {{ $product->stock_quantity == 0 ? 'disabled' : '' }}>+</button>
                </div>
                
                <!-- Render trạng thái kho hàng -->
                @if($product->stock_quantity > 0 && $product->stock_quantity <= 5)
                    <span class="text-warning fw-bold" style="font-size: 0.85rem;">Only {{ $product->stock_quantity }} left</span>
                @elseif($product->stock_quantity == 0)
                    <span class="text-danger fw-bold" style="font-size: 0.85rem;">Out of Stock</span>
                @else
                    <span class="text-success fw-bold" style="font-size: 0.85rem;">In Stock</span>
                @endif
            </div>

            <!-- Nút Action -->
            <div class="d-flex gap-3 mb-5">
                <button class="btn btn-outline-secondary w-50 py-2 text-white border-secondary d-flex justify-content-center align-items-center gap-2" 
                        {{ $product->stock_quantity == 0 ? 'disabled' : '' }}>
                    <i class="bi bi-cart-plus fs-5"></i> ADD TO CART
                </button>
                <button class="btn bg-cyan w-50 py-2 fw-bold text-dark" 
                        {{ $product->stock_quantity == 0 ? 'disabled' : '' }}
                        style="{{ $product->stock_quantity == 0 ? 'background-color: #4b5563 !important; cursor: not-allowed;' : '' }}">
                    {{ $product->stock_quantity == 0 ? 'SOLD OUT' : 'BUY NOW' }}
                </button>
            </div>

            <!-- ==============================
                 ACCORDION (Mô tả chi tiết)
            =============================== -->
            <div class="accordion custom-accordion" id="productDetails">
                <!-- Tab Description -->
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button" type="button" data-bs-toggle="collapse" data-bs-target="#desc">
                            Description
                        </button>
                    </h2>
                    <div id="desc" class="accordion-collapse collapse show" data-bs-parent="#productDetails">
                        <div class="accordion-body">
                            {!! nl2br(e($product->description)) !!}
                        </div>
                    </div>
                </div>

                <!-- Tab Specifications -->
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#specs">
                            Specifications
                        </button>
                    </h2>
                    <div id="specs" class="accordion-collapse collapse" data-bs-parent="#productDetails">
                        <div class="accordion-body">
                            {!! nl2br(e($product->specifications)) !!}
                        </div>
                    </div>
                </div>

                <!-- Tab Shipping -->
                <div class="accordion-item">
                    <h2 class="accordion-header">
                        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#shipping">
                            Shipping & Returns
                        </button>
                    </h2>
                    <div id="shipping" class="accordion-collapse collapse" data-bs-parent="#productDetails">
                        <div class="accordion-body">
                            {!! nl2br(e($product->shipping_returns)) !!}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- ==============================
         SIMILAR COLLECTIBLES
    =============================== -->
    @if($similarProducts->count() > 0)
    <div class="mt-5 pt-5 border-top" style="border-color: #1F2937 !important;">
        <h3 class="fw-bold mb-4">Similar Collectibles</h3>
        <div class="row g-4">
            @foreach($similarProducts as $similar)
                <div class="col-12 col-md-6 col-lg-3">
                    <div class="product-card h-100 p-3 position-relative">
                        <div class="position-absolute top-0 start-0 p-3 z-3">
                            <span class="badge bg-dark border border-secondary mb-1">
                                {{ strtoupper($similar->series_name ?? 'COLLECTION') }}
                            </span><br>
                            <span class="badge-crm">
                                <i class="bi bi-database me-1"></i>+{{ $similar->reward_points }} Pts
                            </span>
                        </div>
                        
                        <a href="{{ route('product.show', $similar->slug) }}">
                            <img src="{{ \Illuminate\Support\Str::startsWith($similar->image_url, 'http') ? $similar->image_url : asset('storage/' . $similar->image_url) }}" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;" alt="{{ $similar->name }}">
                        </a>
                        
                        <div class="d-flex justify-content-between align-items-end">
                            <div>
                                <h6 class="text-white fw-bold mb-1">
                                    <a href="{{ route('product.show', $similar->slug) }}" class="text-white text-decoration-none">{{ \Illuminate\Support\Str::limit($similar->name, 20) }}</a>
                                </h6>
                                <span class="text-secondary">${{ number_format($similar->price, 2) }}</span>
                            </div>
                            <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                        </div>
                    </div>
                </div>
            @endforeach
        </div>
    </div>
    @endif
</div>
@endsection
@push('scripts')
    <!-- Gọi file xử lý logic số lượng sản phẩm -->
    <script src="{{ asset('js/product-quantity.js') }}"></script>
@endpush