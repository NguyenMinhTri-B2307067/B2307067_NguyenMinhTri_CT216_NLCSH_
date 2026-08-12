@extends('layouts.admin')

@php
    use App\Support\Format;
@endphp

@section('title', __('messages.admin.orders'))

@section('content')
<div
    data-admin-orders-list
    data-current-page="{{ $orders->currentPage() }}"
    data-page-size="{{ $orders->perPage() }}"
    data-current-search="{{ request('search', '') }}"
    data-current-status="{{ request('status', '') }}"
>
    <div class="admin-page-head">
        <div>
            <h1>{{ __('messages.admin.orders') }}</h1>
            <p>{{ __('messages.admin.orders_copy') }}</p>
        </div>
    </div>

    <form class="admin-toolbar surface p-3">
        <div class="admin-search">
            <i class="bi bi-search"></i>
            <label class="visually-hidden" for="order-search">{{ __('messages.common.search') }}</label>
            <input id="order-search" class="form-control" name="search" value="{{ request('search') }}" placeholder="{{ __('messages.admin.search_orders') }}">
        </div>

        <div class="d-flex gap-2">
            <label class="visually-hidden" for="order-status">{{ __('messages.common.status') }}</label>
            <select id="order-status" class="form-select" name="status">
                <option value="">{{ __('messages.common.all') }}</option>
                @foreach(\App\Models\Order::STATUSES as $status)
                    <option value="{{ $status }}" @selected(request('status') === $status)>
                        {{ __('messages.status.'.$status) }}
                    </option>
                @endforeach
            </select>
            <button class="btn btn-primary" type="submit">{{ __('messages.common.filter') }}</button>
        </div>
    </form>

    <div class="{{ $orders->isEmpty() ? '' : 'd-none' }}" data-admin-orders-empty>
        <x-empty-state icon="bi-receipt" :title="__('messages.orders.empty')" />
    </div>

    <div class="surface table-card table-responsive {{ $orders->isEmpty() ? 'd-none' : '' }}" data-admin-orders-table>
        <table class="table">
            <thead>
            <tr>
                <th>{{ __('messages.orders.code') }}</th>
                <th>{{ __('messages.admin.customer') }}</th>
                <th>{{ __('messages.orders.placed_at') }}</th>
                <th>{{ __('messages.common.status') }}</th>
                <th>{{ __('messages.common.total') }}</th>
                <th><span class="visually-hidden">{{ __('messages.common.actions') }}</span></th>
            </tr>
            </thead>
            <tbody data-admin-orders>
            @foreach($orders as $order)
                <tr data-order-id="{{ $order->id }}">
                    <td><strong>{{ $order->order_code }}</strong></td>
                    <td>
                        {{ $order->user->name }}
                        <small class="d-block text-secondary">{{ $order->user->email }}</small>
                    </td>
                    <td>{{ Format::date($order->created_at) }}</td>
                    <td>
                        <span class="status-pill status-{{ $order->status }}" data-order-status>
                            {{ __('messages.status.'.$order->status) }}
                        </span>
                    </td>
                    <td>{{ Format::currency($order->total) }}</td>
                    <td class="text-end">
                        <a class="btn btn-ghost btn-sm" href="{{ route('admin.orders.show', $order) }}">
                            {{ __('messages.common.view') }}
                        </a>
                    </td>
                </tr>
            @endforeach
            </tbody>
        </table>
    </div>

    @if($orders->hasPages())
        <div class="mt-4">{{ $orders->links() }}</div>
    @endif

    <template id="admin-order-row-template">
        <tr data-order-id="">
            <td><strong data-new-order-code></strong></td>
            <td>
                <span data-new-order-customer></span>
                <small class="d-block text-secondary" data-new-order-email></small>
            </td>
            <td data-new-order-date></td>
            <td><span class="status-pill" data-order-status></span></td>
            <td data-new-order-total></td>
            <td class="text-end">
                <a class="btn btn-ghost btn-sm" href="#" data-new-order-link>
                    {{ __('messages.common.view') }}
                </a>
            </td>
        </tr>
    </template>
</div>
@endsection
