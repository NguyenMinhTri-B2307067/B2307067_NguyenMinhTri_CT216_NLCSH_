@if($products->count() > 0)
    @foreach($products as $product)
        <a href="{{ route('product.show', $product->slug) }}" 
           class="text-decoration-none text-white d-flex justify-content-between align-items-center p-3 search-item-hover border-dotted" 
           style="transition: 0.2s;">
            
            <!-- Bên trái: Tên sản phẩm và Giá tiền -->
            <div class="pe-3">
                <h6 class="mb-2 text-light" style="font-size: 0.95rem; font-weight: normal; line-height: 1.4;">
                    {{ \Illuminate\Support\Str::limit($product->name, 60) }}
                </h6>
                <strong class="text-white fs-6">
                    <!-- Trả lại đúng định dạng giá của hệ thống giống như trang chủ -->
                    ${{ number_format($product->price, 2) }}
                </strong>
            </div>

            <!-- Bên phải: Hình ảnh sản phẩm -->
            <img src="{{ \Illuminate\Support\Str::startsWith($product->image_url ?? '', 'http') ? $product->image_url : asset('storage/' . ($product->image_url ?? 'default.jpg')) }}" 
                 alt="{{ $product->name }}" 
                 style="width: 60px; height: 60px; object-fit: cover; flex-shrink: 0;" 
                 class="rounded-1 shadow-sm">
        </a>
    @endforeach
    
    <div class="text-center p-2 bg-dark" style="border-top: 1px solid #374151;">
        <span class="text-secondary" style="font-size: 0.8rem;">Press Enter to see all results</span>
    </div>
@else
    <div class="p-4 text-center text-secondary">
        <i class="bi bi-search d-block mb-2 fs-4"></i>
        No figures found for this keyword.
    </div>
@endif