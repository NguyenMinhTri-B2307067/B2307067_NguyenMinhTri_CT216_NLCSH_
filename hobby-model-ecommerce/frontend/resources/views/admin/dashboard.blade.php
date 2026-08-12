@extends('layouts.admin')

@php
    use App\Support\Format;
@endphp

@section('title', __('messages.admin.dashboard'))

@section('content')
<div class="admin-page-head">
    <div>
        <h1>{{ __('messages.admin.dashboard') }}</h1>
        <p>{{ __('messages.admin.dashboard_copy') }}</p>
    </div>

    <a class="btn btn-primary" href="{{ route('admin.products.create') }}">
        <i class="bi bi-plus-lg me-1"></i>
        {{ __('messages.admin.add_product') }}
    </a>
</div>

<div class="row g-3">
    <div class="col-sm-6 col-xl-3">
        <x-stat-card
            :label="__('messages.admin.revenue')"
            :value="Format::currency($metrics['revenue'])"
            icon="bi-cash-stack"
            tone="green"
        />
    </div>

    <div class="col-sm-6 col-xl-3">
        <x-stat-card
            :label="__('messages.admin.total_orders')"
            :value="$metrics['orders']"
            icon="bi-receipt"
            tone="blue"
            data-metric-orders
        />
    </div>

    <div class="col-sm-6 col-xl-3">
        <x-stat-card
            :label="__('messages.admin.total_customers')"
            :value="$metrics['customers']"
            icon="bi-people"
            tone="purple"
        />
    </div>

    <div class="col-sm-6 col-xl-3">
        <x-stat-card
            :label="__('messages.admin.active_products')"
            :value="$metrics['products']"
            icon="bi-box-seam"
            tone="orange"
        />
    </div>
</div>

<section class="mt-4">
    <div class="section-head mb-3">
        <div>
            <h2 class="h5 mb-1">
                {{ __('messages.admin.recent_orders') }}
            </h2>

            <p class="section-copy mt-0">
                {{ __('messages.admin.recent_orders_copy') }}
            </p>
        </div>

        <a class="section-link" href="{{ route('admin.orders.index') }}">
            {{ __('messages.home.view_all') }}
            <i class="bi bi-arrow-right"></i>
        </a>
    </div>

    {{-- Trạng thái chưa có đơn hàng --}}
    <div
        class="{{ $recentOrders->isEmpty() ? '' : 'd-none' }}"
        data-recent-orders-empty
    >
        <x-empty-state :title="__('messages.orders.empty')" />
    </div>

    {{-- Bảng đơn hàng luôn tồn tại để JavaScript có thể thêm đơn mới --}}
    <div
        class="surface table-card table-responsive {{ $recentOrders->isEmpty() ? 'd-none' : '' }}"
        data-recent-orders-table
    >
        <table class="table">
            <thead>
            <tr>
                <th>{{ __('messages.orders.code') }}</th>
                <th>{{ __('messages.admin.customer') }}</th>
                <th>{{ __('messages.common.status') }}</th>
                <th>{{ __('messages.common.total') }}</th>

                <th>
                    <span class="visually-hidden">
                        {{ __('messages.common.actions') }}
                    </span>
                </th>
            </tr>
            </thead>

            <tbody data-recent-orders>
            @foreach($recentOrders as $order)
                <tr data-order-id="{{ $order->id }}">
                    <td>
                        <strong>{{ $order->order_code }}</strong>
                    </td>

                    <td>
                        {{ $order->user->name }}

                        <small class="d-block text-secondary">
                            {{ $order->user->email }}
                        </small>
                    </td>

                    <td>
                        <span
                            class="status-pill status-{{ $order->status }}"
                            data-order-status
                        >
                            {{ __('messages.status.'.$order->status) }}
                        </span>
                    </td>

                    <td>
                        {{ Format::currency($order->total) }}
                    </td>

                    <td class="text-end">
                        <a
                            class="btn btn-ghost btn-sm"
                            href="{{ route('admin.orders.show', $order) }}"
                        >
                            {{ __('messages.common.view') }}
                        </a>
                    </td>
                </tr>
            @endforeach
            </tbody>
        </table>
    </div>

    {{-- Mẫu HTML để app.js tạo dòng đơn hàng realtime --}}
    <template id="recent-order-row-template">
        <tr data-order-id="">
            <td>
                <strong data-new-order-code></strong>
            </td>

            <td>
                <span data-new-order-customer></span>

                <small
                    class="d-block text-secondary"
                    data-new-order-email
                ></small>
            </td>

            <td>
                <span
                    class="status-pill"
                    data-order-status
                ></span>
            </td>

            <td data-new-order-total></td>

            <td class="text-end">
                <a
                    class="btn btn-ghost btn-sm"
                    href="#"
                    data-new-order-link
                >
                    {{ __('messages.common.view') }}
                </a>
            </td>
        </tr>
    </template>
</section>
@endsection