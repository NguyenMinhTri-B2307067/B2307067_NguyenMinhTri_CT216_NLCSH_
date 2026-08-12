@extends('layouts.app')
@php use App\Support\Format; @endphp
@section('title', __('messages.orders.title'))
@section('content')
<header class="page-hero"><div class="container-xl"><div class="eyebrow">{{ __('messages.orders.eyebrow') }}</div><h1 class="section-title">{{ __('messages.orders.title') }}</h1><p class="section-copy">{{ __('messages.orders.subtitle') }}</p></div></header>
<section class="section-sm"><div class="container-xl">
    @if($orders->isEmpty())
        <x-empty-state icon="bi-receipt" :title="__('messages.orders.empty')" :message="__('messages.orders.empty_hint')" :action="__('messages.home.shop')" :href="route('products.index')" />
    @else
        <div class="surface table-card table-responsive">
            <table class="table"><thead><tr><th>{{ __('messages.orders.code') }}</th><th>{{ __('messages.orders.placed_at') }}</th><th>{{ __('messages.common.status') }}</th><th>{{ __('messages.common.total') }}</th><th><span class="visually-hidden">{{ __('messages.common.actions') }}</span></th></tr></thead><tbody>
                @foreach($orders as $order)<tr><td><strong>{{ $order->order_code }}</strong></td><td>{{ Format::date($order->created_at, true) }}</td><td><span class="status-pill status-{{ $order->status }}">{{ __('messages.status.'.$order->status) }}</span></td><td class="price">{{ Format::currency($order->total) }}</td><td class="text-end"><a class="btn btn-ghost btn-sm" href="{{ route('orders.show', $order) }}">{{ __('messages.common.view') }} <i class="bi bi-arrow-right ms-1" aria-hidden="true"></i></a></td></tr>@endforeach
            </tbody></table>
        </div>
        <div class="mt-4">{{ $orders->links() }}</div>
    @endif
</div></section>
@endsection
