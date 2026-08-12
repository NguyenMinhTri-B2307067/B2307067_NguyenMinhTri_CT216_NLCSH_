@extends('layouts.app')
@php use App\Support\Format; @endphp
@section('title', $product->localized_name.' — '.__('messages.brand'))
@section('content')
<section class="section-sm">
    <div class="container-xl">
        <nav aria-label="{{ __('messages.common.breadcrumb') }}"><ol class="breadcrumb"><li class="breadcrumb-item"><a href="{{ route('home') }}">{{ __('messages.nav.home') }}</a></li><li class="breadcrumb-item"><a href="{{ route('products.index') }}">{{ __('messages.nav.products') }}</a></li><li class="breadcrumb-item active" aria-current="page">{{ $product->localized_name }}</li></ol></nav>
        <div class="row align-items-start g-4 g-lg-5">
            <div class="col-lg-6"><div class="detail-gallery"><img src="{{ $product->image_url }}" alt="{{ $product->localized_name }}" width="700" height="700"></div></div>
            <div class="col-lg-6">
                <div class="detail-info">
                    <div class="product-meta">{{ $product->brand?->name }} @if($product->component_type) · {{ __('messages.builder.components.'.$product->component_type) }} @endif</div>
                    <h1 class="detail-title mt-2">{{ $product->localized_name }}</h1>
                    <div class="chips my-3">@if($product->category)<span class="chip">{{ $product->category->localized_name }}</span>@endif @if($product->socket)<span class="chip"><i class="bi bi-cpu me-1"></i>{{ $product->socket }}</span>@endif @if($product->memory_type)<span class="chip">{{ $product->memory_type }}</span>@endif @if($product->form_factor)<span class="chip">{{ $product->form_factor }}</span>@endif @foreach($product->tags as $tag)<span class="chip">#{{ $tag->name }}</span>@endforeach</div>
                    <div class="detail-price price">{{ Format::currency($product->current_price) }} @if($product->sale_price)<span class="old-price">{{ Format::currency($product->price) }}</span>@endif</div>
                    <p class="section-copy mt-3">{{ Str::limit($product->localized_description, 260) }}</p>
                    <div class="loyalty-panel my-4"><i class="bi bi-gem me-2" aria-hidden="true"></i>{{ __('messages.home.loyalty_text') }}</div>
                    <div class="mb-4 {{ $product->stock_quantity > 0 ? 'stock-ok' : 'stock-out' }}"><span class="stock-dot" aria-hidden="true"></span>{{ $product->stock_quantity > 0 ? __('messages.products.available', ['count' => $product->stock_quantity]) : __('messages.products.out_of_stock') }}</div>
                    @auth
                        <form action="{{ route('cart.store') }}" method="post" class="d-flex gap-2" data-loading>
                            @csrf<input type="hidden" name="product_id" value="{{ $product->id }}">
                            <label class="visually-hidden" for="product-quantity">{{ __('messages.products.quantity') }}</label>
                            <input id="product-quantity" class="form-control quantity-input" type="number" name="quantity" value="1" min="1" max="{{ $product->stock_quantity }}">
                            <button class="btn btn-primary flex-grow-1" type="submit" @disabled($product->stock_quantity < 1)><i class="bi bi-bag-plus me-2" aria-hidden="true"></i>{{ __('messages.products.add_cart') }}</button>
                        </form>
                    @else<a class="btn btn-primary btn-lg w-100" href="{{ route('login') }}"><i class="bi bi-person me-2" aria-hidden="true"></i>{{ __('messages.products.login_to_buy') }}</a>@endauth
                    @if($product->component_type)
                        <a class="btn btn-ghost w-100 mt-2" href="{{ route('pc-builder.index', [$product->component_type => $product->id]) }}"><i class="bi bi-pc-display-horizontal me-2"></i>{{ __('messages.products.add_to_build') }}</a>
                    @endif
                    <div class="trust-list">
                        <div class="trust-item"><i class="bi bi-patch-check"></i><span>{{ __('messages.home.benefit_authentic') }}</span></div>
                        <div class="trust-item"><i class="bi bi-box-seam"></i><span>{{ __('messages.products.secure_shipping') }}</span></div>
                        <div class="trust-item"><i class="bi bi-arrow-counterclockwise"></i><span>{{ __('messages.products.support') }}</span></div>
                    </div>
                </div>
            </div>
        </div>
        <div class="row g-4 mt-4">
            <div class="col-lg-7"><div class="surface description-card h-100"><h2 class="h4">{{ __('messages.products.description') }}</h2><div class="section-copy mt-3">{!! nl2br(e($product->localized_description)) !!}</div></div></div>
            <div class="col-lg-5"><div class="surface description-card h-100"><h2 class="h4">{{ __('messages.products.technical_specs') }}</h2><dl class="spec-table mt-3">
                @if($product->socket)<div><dt>{{ __('messages.products.socket') }}</dt><dd>{{ $product->socket }}</dd></div>@endif
                @if($product->memory_type)<div><dt>{{ __('messages.products.memory_type') }}</dt><dd>{{ $product->memory_type }}</dd></div>@endif
                @if($product->form_factor)<div><dt>{{ __('messages.products.form_factor') }}</dt><dd>{{ $product->form_factor }}</dd></div>@endif
                @if($product->wattage)<div><dt>Wattage</dt><dd>{{ $product->wattage }}W</dd></div>@endif
                @if($product->tdp_wattage)<div><dt>TDP</dt><dd>{{ $product->tdp_wattage }}W</dd></div>@endif
                @if($product->length_mm)<div><dt>Length</dt><dd>{{ $product->length_mm }} mm</dd></div>@endif
                @foreach($product->technical_specs ?? [] as $key => $value)
                    @continue(in_array($key, ['supported_form_factors', 'supported_sockets']))
                    <div><dt>{{ str($key)->replace('_', ' ')->title() }}</dt><dd>{{ is_array($value) ? implode(', ', $value) : $value }}</dd></div>
                @endforeach
                <div><dt>Warranty</dt><dd>{{ __('messages.products.warranty', ['months' => $product->warranty_months]) }}</dd></div>
            </dl></div></div>
        </div>
    </div>
</section>
@if($similarProducts->isNotEmpty())<section class="section pt-0"><div class="container-xl"><x-section-header :title="__('messages.products.recommendations')" :description="__('messages.products.recommendations_copy')" /><div class="row g-3 g-lg-4">@foreach($similarProducts as $similar)<div class="col-6 col-lg-3"><x-product-card :product="$similar" /></div>@endforeach</div></div></section>@endif
@endsection
