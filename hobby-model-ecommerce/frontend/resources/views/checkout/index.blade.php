@extends('layouts.app')
@php use App\Support\Format; $shipping = $subtotal >= 1000000 ? 0 : 30000; @endphp
@section('title', __('messages.checkout.title'))
@section('content')
<header class="page-hero"><div class="container-xl"><div class="eyebrow">{{ __('messages.checkout.secure') }}</div><h1 class="section-title">{{ __('messages.checkout.title') }}</h1><p class="section-copy">{{ __('messages.checkout.subtitle') }}</p></div></header>
<section class="section-sm"><div class="container-xl">
    <form action="{{ route('checkout.store') }}" method="post" data-loading>
        @csrf
        <div class="row g-4">
            <div class="col-lg-7">
                <div class="surface p-4 p-lg-5">
                    <div class="checkout-step"><span>1</span><h2>{{ __('messages.checkout.shipping') }}</h2></div>
                    <div class="row g-3">
                        <div class="col-md-6"><label class="form-label" for="shipping-name">{{ __('messages.checkout.name') }}</label><input id="shipping-name" class="form-control" name="shipping_name" value="{{ old('shipping_name', auth()->user()->name) }}" autocomplete="name" required></div>
                        <div class="col-md-6"><label class="form-label" for="shipping-phone">{{ __('messages.checkout.phone') }}</label><input id="shipping-phone" class="form-control" name="shipping_phone" value="{{ old('shipping_phone', auth()->user()->phone) }}" autocomplete="tel" required></div>
                        <div class="col-12"><label class="form-label" for="shipping-email">{{ __('messages.checkout.email') }}</label><input id="shipping-email" class="form-control" type="email" name="shipping_email" value="{{ old('shipping_email', auth()->user()->email) }}" autocomplete="email" required></div>
                        <div class="col-12"><label class="form-label" for="shipping-address">{{ __('messages.checkout.address') }}</label><textarea id="shipping-address" class="form-control" name="shipping_address" rows="3" autocomplete="street-address" required>{{ old('shipping_address', auth()->user()->address) }}</textarea></div>
                    </div>
                    <div class="checkout-step mt-5"><span>2</span><h2>{{ __('messages.checkout.payment') }}</h2></div>
                    <div class="payment-options">
                        <div class="payment-option"><input id="payment-cod" type="radio" name="payment_method" value="COD" @checked(old('payment_method', 'COD') === 'COD')><label for="payment-cod"><i class="bi bi-cash-coin" aria-hidden="true"></i><span><strong class="d-block">{{ __('messages.checkout.cod') }}</strong><small class="text-secondary">{{ __('messages.checkout.cod_hint') }}</small></span></label></div>
                        @if($bankTransferEnabled)
                            <div class="payment-option"><input id="payment-bank" type="radio" name="payment_method" value="BANK_TRANSFER" @checked(old('payment_method') === 'BANK_TRANSFER')><label for="payment-bank"><i class="bi bi-qr-code" aria-hidden="true"></i><span><strong class="d-block">{{ __('messages.checkout.bank') }}</strong><small class="text-secondary">{{ __('messages.checkout.bank_hint') }}</small></span></label></div>
                        @endif
                    </div>
                    <div class="mt-4"><label class="form-label" for="order-note">{{ __('messages.checkout.note') }}</label><textarea id="order-note" class="form-control" name="note" rows="2" placeholder="{{ __('messages.checkout.note_hint') }}">{{ old('note') }}</textarea></div>
                </div>
            </div>
            <div class="col-lg-5">
                <aside class="surface order-summary">
                    <h2 class="h5 mb-3">{{ __('messages.checkout.summary') }}</h2>
                    @foreach($cart->items as $item)<div class="checkout-item"><img src="{{ $item->product->image_url }}" alt=""><span class="flex-grow-1">{{ $item->product->localized_name }} <small class="d-block text-secondary">× {{ $item->quantity }}</small></span><strong>{{ Format::currency($item->product->current_price * $item->quantity) }}</strong></div>@endforeach
                    <div class="summary-line mt-2"><span>{{ __('messages.cart.subtotal') }}</span><strong>{{ Format::currency($subtotal) }}</strong></div>
                    <div class="summary-line"><span>{{ __('messages.checkout.shipping_fee') }}</span><strong>{{ $shipping ? Format::currency($shipping) : __('messages.checkout.free') }}</strong></div>
                    <div class="summary-line total"><span>{{ __('messages.common.total') }}</span><strong>{{ Format::currency($subtotal + $shipping) }}</strong></div>
                    <button class="btn btn-primary w-100 mt-3" type="submit"><i class="bi bi-shield-check me-2" aria-hidden="true"></i>{{ __('messages.checkout.place_order') }}</button>
                    <p class="input-help text-center mt-3"><i class="bi bi-lock me-1" aria-hidden="true"></i>{{ __('messages.checkout.safe_hint') }}</p>
                </aside>
            </div>
        </div>
    </form>
</div></section>
@endsection
