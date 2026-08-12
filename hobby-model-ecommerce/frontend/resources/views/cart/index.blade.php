@extends('layouts.app')
@php use App\Support\Format; $shipping = $subtotal >= 1000000 ? 0 : 30000; @endphp
@section('title', __('messages.cart.title'))
@section('content')
<header class="page-hero"><div class="container-xl"><div class="eyebrow">{{ __('messages.cart.eyebrow') }}</div><h1 class="section-title">{{ __('messages.cart.title') }}</h1><p class="section-copy">{{ __('messages.cart.subtitle') }}</p></div></header>
<section class="section-sm"><div class="container-xl">
    @if($cart->items->isEmpty())
        <x-empty-state icon="bi-bag" :title="__('messages.cart.empty')" :message="__('messages.cart.empty_hint')" :action="__('messages.home.shop')" :href="route('products.index')" />
    @else
        <div class="row g-4">
            <div class="col-lg-8">
                <div class="surface overflow-hidden">
                    @foreach($cart->items as $item)
                        <article class="cart-item">
                            <a href="{{ route('products.show', $item->product->slug) }}"><img class="cart-image" src="{{ $item->product->image_url }}" alt="{{ $item->product->localized_name }}"></a>
                            <div>
                                <a class="cart-product-name" href="{{ route('products.show', $item->product->slug) }}">{{ $item->product->localized_name }}</a>
                                <small class="d-block text-secondary mt-1">{{ $item->product->sku }}</small>
                                <div class="price mt-2">{{ Format::currency($item->product->current_price) }}</div>
                            </div>
                            <div class="cart-controls">
                                <form action="{{ route('cart.update', $item) }}" method="post" class="d-flex align-items-center gap-2" data-loading>
                                    @csrf @method('PATCH')
                                    <label class="visually-hidden" for="quantity-{{ $item->id }}">{{ __('messages.cart.quantity') }}</label>
                                    <input id="quantity-{{ $item->id }}" class="form-control" type="number" name="quantity" min="0" max="{{ $item->product->stock_quantity }}" value="{{ $item->quantity }}">
                                    <button class="btn btn-ghost btn-sm" type="submit" aria-label="{{ __('messages.cart.update_item') }}"><i class="bi bi-arrow-clockwise" aria-hidden="true"></i></button>
                                </form>
                                <strong>{{ Format::currency($item->quantity * $item->product->current_price) }}</strong>
                                <form action="{{ route('cart.destroy', $item) }}" method="post">@csrf @method('DELETE')<button class="btn btn-danger-soft btn-sm" type="submit" aria-label="{{ __('messages.cart.remove_item') }} — {{ $item->product->localized_name }}"><i class="bi bi-trash" aria-hidden="true"></i></button></form>
                            </div>
                        </article>
                    @endforeach
                </div>
            </div>
            <div class="col-lg-4">
                <aside class="surface order-summary">
                    <h2 class="h5 mb-3">{{ __('messages.checkout.summary') }}</h2>
                    <div class="summary-line"><span>{{ __('messages.cart.subtotal') }}</span><strong>{{ Format::currency($subtotal) }}</strong></div>
                    <div class="summary-line"><span>{{ __('messages.checkout.shipping_fee') }}</span><strong>{{ $shipping ? Format::currency($shipping) : __('messages.checkout.free') }}</strong></div>
                    <p class="input-help">{{ __('messages.cart.shipping_hint') }}</p>
                    <div class="summary-line total"><span>{{ __('messages.common.total') }}</span><strong>{{ Format::currency($subtotal + $shipping) }}</strong></div>
                    <a class="btn btn-primary w-100 mt-3" href="{{ route('checkout.form') }}">{{ __('messages.cart.checkout') }} <i class="bi bi-arrow-right ms-1" aria-hidden="true"></i></a>
                    <a class="btn btn-ghost w-100 mt-2" href="{{ route('products.index') }}">{{ __('messages.cart.continue') }}</a>
                </aside>
            </div>
        </div>
    @endif
</div></section>
@endsection
