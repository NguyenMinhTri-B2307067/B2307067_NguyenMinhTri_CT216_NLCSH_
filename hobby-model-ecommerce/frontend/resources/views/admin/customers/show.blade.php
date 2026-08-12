@extends('layouts.admin')
@php use App\Support\Format; @endphp
@section('title', __('messages.admin.customer_360').' — '.$customer->name)
@section('content')
<div class="admin-page-head"><div class="profile-identity"><div class="profile-avatar">{{ mb_strtoupper(mb_substr($customer->name, 0, 1)) }}</div><div><div class="d-flex flex-wrap align-items-center gap-2"><h1>{{ $customer->name }}</h1><span class="status-pill">{{ __('messages.segment.'.$metrics['segment']) }}</span></div><p>{{ $customer->email }} @if($customer->phone) · {{ $customer->phone }} @endif</p></div></div><a class="btn btn-ghost" href="{{ route('admin.customers.index') }}"><i class="bi bi-arrow-left me-1"></i>{{ __('messages.common.back') }}</a></div>
<div class="row g-3">
    <div class="col-sm-6 col-xl-3"><x-stat-card :label="__('messages.admin.spending')" :value="Format::currency($metrics['total_spending'])" icon="bi-wallet2" tone="green" /></div>
    <div class="col-sm-6 col-xl-3"><x-stat-card :label="__('messages.admin.completed_orders')" :value="$metrics['completed_orders']" icon="bi-check2-circle" tone="blue" /></div>
    <div class="col-sm-6 col-xl-3"><x-stat-card :label="__('messages.admin.aov')" :value="Format::currency($metrics['average_order_value'])" icon="bi-graph-up" tone="purple" /></div>
    <div class="col-sm-6 col-xl-3"><x-stat-card :label="__('messages.profile.points')" :value="number_format($metrics['loyalty_points'])" icon="bi-gem" tone="orange" /></div>
</div>
<div class="row g-4 mt-1">
    <div class="col-xl-5">
        <section class="surface p-4"><div class="d-flex justify-content-between align-items-center mb-4"><h2 class="h5 mb-0">{{ __('messages.admin.rfm') }}</h2><span class="status-pill">{{ __('messages.segment.'.$metrics['segment']) }}</span></div><div class="row g-3 text-center"><div class="col-4"><small class="text-secondary">{{ __('messages.admin.recency') }}</small><div class="h3 mt-1">{{ $metrics['recency'] ?? '—' }}</div></div><div class="col-4"><small class="text-secondary">{{ __('messages.admin.frequency') }}</small><div class="h3 mt-1">{{ $metrics['frequency'] }}</div></div><div class="col-4"><small class="text-secondary">{{ __('messages.admin.monetary') }}</small><div class="h6 mt-2">{{ Format::currency($metrics['monetary']) }}</div></div></div></section>
        <section class="surface p-4 mt-4"><h2 class="h5 mb-3">{{ __('messages.admin.preferences') }}</h2><div class="summary-line"><span>{{ __('messages.admin.favorite_category') }}</span><strong>{{ $metrics['favorite_category'] ?: '—' }}</strong></div><div class="summary-line"><span>{{ __('messages.admin.favorite_brand') }}</span><strong>{{ $metrics['favorite_brand'] ?: '—' }}</strong></div><div class="summary-line"><span>{{ __('messages.admin.last_order') }}</span><strong>{{ Format::date($metrics['last_order_date']) }}</strong></div></section>
    </div>
    <div class="col-xl-7">
        <section><h2 class="h5 mb-3">{{ __('messages.admin.purchase_history') }}</h2>@if($metrics['orders']->isEmpty())<x-empty-state :title="__('messages.orders.empty')" />@else<div class="surface table-card table-responsive"><table class="table"><thead><tr><th>{{ __('messages.orders.code') }}</th><th>{{ __('messages.common.status') }}</th><th>{{ __('messages.common.total') }}</th><th>{{ __('messages.common.date') }}</th></tr></thead><tbody>@foreach($metrics['orders'] as $order)<tr><td><a href="{{ route('admin.orders.show', $order) }}"><strong>{{ $order->order_code }}</strong></a></td><td><span class="status-pill status-{{ $order->status }}">{{ __('messages.status.'.$order->status) }}</span></td><td>{{ Format::currency($order->total) }}</td><td>{{ Format::date($order->created_at) }}</td></tr>@endforeach</tbody></table></div>@endif</section>
        <section class="surface p-4 mt-4"><h2 class="h5 mb-3">{{ __('messages.profile.point_history') }}</h2>@forelse($metrics['points'] as $point)<div class="d-flex justify-content-between gap-3 border-bottom py-2"><span>{{ $point->description }}</span><strong class="{{ $point->points >= 0 ? 'text-success' : 'text-danger' }}">{{ $point->points > 0 ? '+' : '' }}{{ $point->points }}</strong></div>@empty<p class="section-copy">{{ __('messages.common.no_data') }}</p>@endforelse</section>
    </div>
</div>
@endsection
