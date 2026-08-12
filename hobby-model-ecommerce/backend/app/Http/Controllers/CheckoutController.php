<?php

namespace App\Http\Controllers;

use App\Services\CartService;
use App\Services\CheckoutService;
use App\Services\VietQrService;
use Illuminate\Http\Request;
use Illuminate\Validation\Rule;

class CheckoutController extends Controller
{
    public function form(Request $request, CartService $carts, VietQrService $vietQr)
    {
        $cart = $carts->getForUser($request->user());
        abort_if($cart->items->isEmpty(), 422, __('messages.cart.empty'));

        return view('checkout.index', [
            'cart' => $cart,
            'subtotal' => $carts->subtotal($cart),
            'bankTransferEnabled' => $vietQr->isConfigured(),
        ]);
    }

    public function store(Request $request, CheckoutService $checkout, VietQrService $vietQr)
    {
        $paymentMethods = ['COD'];
        if ($vietQr->isConfigured()) {
            $paymentMethods[] = 'BANK_TRANSFER';
        }

        $data = $request->validate([
            'shipping_name' => ['required', 'string', 'max:100'], 'shipping_phone' => ['required', 'string', 'max:30'],
            'shipping_email' => ['required', 'email'], 'shipping_address' => ['required', 'string', 'max:1000'],
            'payment_method' => ['required', Rule::in($paymentMethods)], 'note' => ['nullable', 'string', 'max:1000'],
        ]);
        $order = $checkout->checkout($request->user(), $data);

        return $request->wantsJson()
            ? response()->json(['order' => $order, 'payment' => $vietQr->paymentFor($order)], 201)
            : redirect()->route('orders.show', $order)->with('success', __('messages.checkout.success'));
    }
}
