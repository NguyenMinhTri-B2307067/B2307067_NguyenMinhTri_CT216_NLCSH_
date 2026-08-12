@extends('layouts.app')
@php use App\Support\Format; @endphp
@section('title', $order->order_code)
@section('content')
<header class="page-hero" data-order-id="{{ $order->id }}"><div class="container-xl"><div class="eyebrow">{{ __('messages.orders.detail') }}</div><div class="d-flex flex-wrap align-items-center gap-3"><h1 class="section-title">{{ $order->order_code }}</h1><span class="status-pill status-{{ $order->status }}" data-order-status>{{ __('messages.status.'.$order->status) }}</span></div><p class="section-copy">{{ __('messages.orders.placed_on', ['date' => Format::date($order->created_at, true)]) }}</p></div></header>
<section class="section-sm" data-realtime-order="{{ $order->id }}"><div class="container-xl">
    @if(session('success'))<div class="loyalty-banner mb-4"><div class="d-flex align-items-start gap-3"><span class="empty-icon"><i class="bi bi-check2"></i></span><div><h2 class="h4 mb-1">{{ __('messages.orders.success_title') }}</h2><p class="section-copy">{{ __('messages.orders.success_copy', ['code' => $order->order_code]) }}</p></div></div></div>@endif
    <div class="row g-4">
        <div class="col-lg-8">
            <div class="surface table-card table-responsive"><table class="table"><thead><tr><th>{{ __('messages.orders.items') }}</th><th>{{ __('messages.cart.quantity') }}</th><th>{{ __('messages.cart.price') }}</th><th>{{ __('messages.common.total') }}</th></tr></thead><tbody>@foreach($order->items as $item)<tr><td><strong>{{ app()->getLocale() === 'en' ? ($item->product_name_en ?: $item->product_name_vi) : $item->product_name_vi }}</strong></td><td>{{ $item->quantity }}</td><td>{{ Format::currency($item->unit_price) }}</td><td>{{ Format::currency($item->line_total) }}</td></tr>@endforeach</tbody></table></div>
            <div class="surface p-4 mt-4"><h2 class="h5 mb-3">{{ __('messages.orders.shipping') }}</h2><p class="mb-1"><strong>{{ $order->shipping_name }}</strong> · {{ $order->shipping_phone }}</p><p class="mb-0 text-secondary">{{ $order->shipping_address }}</p></div>
        </div>
        <div class="col-lg-4">
            <div class="surface p-4"><h2 class="h5 mb-3">{{ __('messages.checkout.summary') }}</h2><div class="summary-line"><span>{{ __('messages.cart.subtotal') }}</span><strong>{{ Format::currency($order->subtotal) }}</strong></div><div class="summary-line"><span>{{ __('messages.checkout.shipping_fee') }}</span><strong>{{ Format::currency($order->shipping_fee) }}</strong></div>@if($order->discount > 0)<div class="summary-line"><span>{{ __('messages.orders.discount') }}</span><strong>-{{ Format::currency($order->discount) }}</strong></div>@endif<div class="summary-line total"><span>{{ __('messages.common.total') }}</span><strong>{{ Format::currency($order->total) }}</strong></div><div class="input-help mt-3">{{ __('messages.checkout.payment') }}: {{ $order->payment_method === 'COD' ? __('messages.checkout.cod') : __('messages.checkout.bank') }}</div><div class="payment-status-row mt-3"><span>{{ __('messages.payment.status') }}</span><span class="payment-status payment-status-{{ strtolower($order->payment_status) }}">{{ __('messages.payment.'.strtolower($order->payment_status)) }}</span></div></div>
            @if($payment && $order->payment_status === 'UNPAID' && $order->status !== 'CANCELLED')
                <div class="surface qr-payment-card mt-4">
                    <div class="qr-payment-heading"><span class="qr-payment-icon"><i class="bi bi-qr-code-scan" aria-hidden="true"></i></span><div><h2 class="h5 mb-1">{{ __('messages.payment.scan_title') }}</h2><p class="input-help mb-0">{{ __('messages.payment.scan_hint') }}</p></div></div>
                    <img class="qr-payment-image" src="{{ $payment['qr_url'] }}" alt="{{ __('messages.payment.qr_alt', ['order' => $order->order_code]) }}" loading="eager" referrerpolicy="no-referrer">
                    <dl class="qr-payment-details">
                        <div><dt>{{ __('messages.payment.account_name') }}</dt><dd>{{ $payment['account_name'] }}</dd></div>
                        <div><dt>{{ __('messages.payment.account_no') }}</dt><dd>{{ $payment['account_no'] }}</dd></div>
                        <div><dt>{{ __('messages.payment.amount') }}</dt><dd>{{ Format::currency($payment['amount']) }}</dd></div>
                        <div><dt>{{ __('messages.payment.transfer_content') }}</dt><dd><code>{{ $payment['transfer_content'] }}</code></dd></div>
                    </dl>
                    <p class="qr-payment-note"><i class="bi bi-info-circle" aria-hidden="true"></i>{{ __('messages.payment.manual_confirmation') }}</p>
                </div>
            @elseif($order->payment_method === 'BANK_TRANSFER' && $order->payment_status === 'PAID')
                <div class="surface payment-confirmed-card mt-4"><i class="bi bi-check-circle-fill" aria-hidden="true"></i><div><strong>{{ __('messages.payment.confirmed_title') }}</strong><p class="input-help mb-0">{{ __('messages.payment.confirmed_hint') }}</p></div></div>
            @endif
            <div class="surface p-4 mt-4"><h2 class="h5 mb-4">{{ __('messages.orders.timeline') }}</h2><div class="timeline" data-order-id="{{ $order->id }}" data-order-timeline>@foreach($order->statusHistory as $history)<div class="timeline-item" data-timeline-status="{{ $history->new_status }}"><strong>{{ __('messages.status.'.$history->new_status) }}</strong><small class="d-block text-secondary">{{ Format::date($history->created_at, true) }}</small></div>@endforeach</div></div>
        </div>
    </div>
</div></section>
@endsection
