@extends('layouts.app')

@push('styles')
<style>
    /* Tuỳ chỉnh màu cho Phân trang (Pagination) để hợp với Dark Mode */
    .pagination {
        --bs-pagination-bg: transparent;
        --bs-pagination-border-color: #374151;
        --bs-pagination-color: #A0AAB2;
        --bs-pagination-hover-bg: #1F2937;
        --bs-pagination-hover-color: #66E8E8;
        --bs-pagination-focus-bg: transparent;
        --bs-pagination-active-bg: #66E8E8;
        --bs-pagination-active-border-color: #66E8E8;
        --bs-pagination-active-color: #111827;
    }
    .page-link {
        border-radius: 8px;
        margin: 0 4px;
    }
</style>
@endpush

@section('content')
<div class="container mt-4 pb-5">
    
    <!-- ==========================================
         BREADCRUMB & BACK BUTTON
    =========================================== -->
    <div class="d-flex flex-column mb-4">
        
        <!-- Back Button (Nằm phía trên) -->
        <div class="mb-3">
            <a href="{{ url()->previous() !== url()->current() ? url()->previous() : url('/') }}" 
               class="btn btn-outline-secondary rounded-pill px-4 py-2 d-inline-flex align-items-center gap-2 text-white" 
               style="border-color: #374151;">
                <i class="bi bi-arrow-left"></i> Go Back
            </a>
        </div>

        <!-- Breadcrumb Navigation (Nằm phía dưới) -->
        <div class="breadcrumb-container d-flex align-items-center" style="font-size: 0.9rem;">
            <a href="{{ url('/') }}" class="text-secondary text-decoration-none hover-cyan">Home</a> 
            <span class="text-secondary mx-2">&rsaquo;</span>
            <span class="text-secondary">Collections</span>
            <span class="text-secondary mx-2">&rsaquo;</span>
            <span class="text-white fw-bold">{{ $category->name }}</span>
        </div>
        
    </div>

    <!-- ==========================================
         CATEGORY HEADER
    =========================================== -->
    <div class="mb-5 border-bottom border-secondary pb-4">
        <h1 class="text-white fw-bold text-uppercase display-5">
            <span style="color: #B5F5F5;">{{ $category->name }}</span> COLLECTION
        </h1>
        <p class="text-secondary fs-5">
            Explore premium figures and exclusive statues from the {{ $category->name }} universe. Curated for true collectors.
        </p>
    </div>

    <!-- ==========================================
         PRODUCT GRID
    =========================================== -->
    <div class="row g-4 mb-5">
        @forelse($products as $product)
            <div class="col-12 col-md-6 col-lg-3">
                <div class="product-card h-100 p-3 position-relative">
                    <div class="position-absolute top-0 start-0 p-3 z-3">
                        <span class="badge bg-dark border border-secondary mb-1">
                            {{ strtoupper($product->series_name ?? 'COLLECTION') }}
                        </span><br>
                        <span class="badge-crm">
                            <i class="bi bi-database me-1"></i>+{{ $product->reward_points }} Pts
                        </span>
                    </div>
                    
                    <a href="{{ route('product.show', $product->slug) }}">
                        <img src="{{ \Illuminate\Support\Str::startsWith($product->image_url, 'http') ? $product->image_url : asset('storage/' . $product->image_url) }}" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;" alt="{{ $product->name }}">
                    </a>
                    
                    <div class="d-flex justify-content-between align-items-end">
                        <div>
                            <h6 class="fw-bold mb-1">
                                <a href="{{ route('product.show', $product->slug) }}" class="text-white text-decoration-none hover-cyan">
                                    {{ \Illuminate\Support\Str::limit($product->name, 20) }}
                                </a>
                            </h6>
                            <span class="text-secondary">${{ number_format($product->price, 2) }}</span>
                        </div>
                        <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                    </div>
                </div>
            </div>
        @empty
            <!-- EMPTY STATE -->
            <div class="col-12 text-center py-5">
                <i class="bi bi-box-seam fs-1 text-secondary mb-3 d-block"></i>
                <h4 class="text-white">No products found in this collection yet.</h4>
                <p class="text-secondary mb-4">Please check back later for new arrivals and exclusive items.</p>
                <a href="{{ url('/') }}" class="btn bg-cyan fw-bold text-dark rounded-pill px-5 py-2">
                    Back to Home
                </a>
            </div>
        @endforelse
    </div>

    <!-- ==========================================
         PAGINATION
    =========================================== -->
    @if($products->hasPages())
        <div class="d-flex justify-content-center mt-5 border-top border-secondary pt-5">
            {{ $products->links('pagination::bootstrap-5') }}
        </div>
    @endif

</div>
@endsection