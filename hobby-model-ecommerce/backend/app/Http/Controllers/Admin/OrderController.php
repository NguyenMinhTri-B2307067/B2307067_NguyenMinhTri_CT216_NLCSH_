<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Order;
use App\Services\OrderService;
use Illuminate\Http\Request;

class OrderController extends Controller
{
    public function index(Request $request)
    {
        $query = Order::with('user', 'items')->latest();
        if ($request->filled('search')) {
            $query->where(fn ($q) => $q->where('order_code', 'like', '%'.$request->search.'%')->orWhereHas('user', fn ($u) => $u->where('name', 'like', '%'.$request->search.'%')->orWhere('email', 'like', '%'.$request->search.'%')));
        }
        if ($request->filled('status')) {
            $query->where('status', $request->status);
        }
        if ($request->filled('payment')) {
            $query->where('payment_status', $request->payment);
        }
        if ($request->filled('date_from')) {
            $query->whereDate('created_at', '>=', $request->date_from);
        }
        if ($request->filled('date_to')) {
            $query->whereDate('created_at', '<=', $request->date_to);
        }
        $orders = $query->paginate(15)->withQueryString();

        return $request->wantsJson() ? response()->json($orders) : view('admin.orders.index', compact('orders'));
    }

    public function show(Request $request, Order $order)
    {
        $order->load('user', 'items', 'statusHistory');

        return $request->wantsJson() ? response()->json(['order' => $order]) : view('admin.orders.show', compact('order'));
    }

    public function status(Request $request, Order $order, OrderService $service)
    {
        $data = $request->validate(['status' => ['required', 'in:'.implode(',', Order::STATUSES)]]);
        $order = $service->updateStatus($order, $data['status'], $request->user());

        return $request->wantsJson() ? response()->json(['order' => $order]) : back()->with('success', __('messages.admin.status_updated'));
    }

    public function payment(Request $request, Order $order, OrderService $service)
    {
        $data = $request->validate(['payment_status' => ['required', 'in:UNPAID,PAID']]);
        $order = $service->updatePaymentStatus($order, $data['payment_status']);

        return $request->wantsJson()
            ? response()->json(['order' => $order])
            : back()->with('success', __('messages.payment.status_updated'));
    }
}
