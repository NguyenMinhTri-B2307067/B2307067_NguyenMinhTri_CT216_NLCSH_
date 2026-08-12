<?php

namespace App\Http\Controllers;

use App\Models\Order;
use App\Services\VietQrService;
use Illuminate\Http\Request;

class OrderController extends Controller
{
    public function index(Request $request)
    {
        $orders = $request->user()->orders()->with('items')->latest()->paginate(10);

        return $request->wantsJson() ? response()->json($orders) : view('orders.index', compact('orders'));
    }

    public function show(Request $request, Order $order, VietQrService $vietQr)
    {
        abort_unless($order->user_id === $request->user()->id || $request->user()->isAdmin(), 403);
        $order->load('items', 'statusHistory');
        $payment = $vietQr->paymentFor($order);

        return $request->wantsJson()
            ? response()->json(['order' => $order, 'payment' => $payment])
            : view('orders.show', compact('order', 'payment'));
    }
}
