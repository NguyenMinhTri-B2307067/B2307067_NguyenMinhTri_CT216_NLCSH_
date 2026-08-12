@php use App\Support\Format; @endphp
<article class="product-card">
    <a class="product-image" href="{{ route('products.show', $product->slug) }}">
        <img src="{{ $product->image_url }}" alt="{{ $product->localized_name }}" loading="lazy" width="520" height="520">
        @if($product->sale_price)<span class="product-badge">{{ __('messages.products.sale') }}</span>@endif
        <span class="stock-badge {{ $product->stock_quantity < 1 ? 'out' : '' }}">{{ $product->stock_quantity > 0 ? __('messages.products.in_stock') : __('messages.products.out_of_stock') }}</span>
    </a>
    <div class="product-body">
        <div class="product-meta">{{ $product->brand?->name ?? $product->series_name ?? __('messages.brand') }}</div>
        <h3 class="product-title"><a href="{{ route('products.show', $product->slug) }}">{{ $product->localized_name }}</a></h3>
        <div class="product-price-row">
            <span class="price">{{ Format::currency($product->current_price) }}</span>
            @if($product->sale_price)<span class="old-price">{{ Format::currency($product->price) }}</span>@endif
        </div>
        <div class="quick-action">
            @auth
                <form method="post" action="{{ route('cart.store') }}" data-loading>
                    @csrf
                    <input type="hidden" name="product_id" value="{{ $product->id }}">
                    <input type="hidden" name="quantity" value="1">
                    <button class="btn btn-ghost" type="submit" @disabled($product->stock_quantity < 1) aria-label="{{ __('messages.products.add_cart') }} — {{ $product->localized_name }}"><i class="bi bi-bag-plus me-1" aria-hidden="true"></i>{{ __('messages.products.add_cart') }}</button>
                </form>
            @else
                <a class="btn btn-ghost" href="{{ route('login') }}" aria-label="{{ __('messages.products.add_cart') }} — {{ $product->localized_name }}"><i class="bi bi-bag-plus me-1" aria-hidden="true"></i>{{ __('messages.products.add_cart') }}</a>
            @endauth
        </div>
    </div>
</article>
