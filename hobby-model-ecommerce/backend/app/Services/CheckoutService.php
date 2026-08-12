<?php

namespace App\Services;

use App\Events\OrderCreated;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Str;
use Illuminate\Validation\ValidationException;

class CheckoutService
{
    public function __construct(private CartService $carts, private EmailService $emails) {}

    public function checkout(User $user, array $shipping): Order
    {
        $order = DB::transaction(function () use ($user, $shipping) {
            $cart = $this->carts->getForUser($user);
            if ($cart->items->isEmpty()) {
                throw ValidationException::withMessages(['cart' => __('messages.cart.empty')]);
            }

            $locked = Product::query()->whereIn('id', $cart->items->pluck('product_id'))->lockForUpdate()->get()->keyBy('id');
            $subtotal = 0;
            foreach ($cart->items as $item) {
                $product = $locked->get($item->product_id);
                if (! $product || $product->catalog_status !== 'ACTIVE' || $product->stock_quantity < $item->quantity) {
                    throw ValidationException::withMessages(['cart' => __('messages.cart.stock_changed')]);
                }
                $subtotal += $product->current_price * $item->quantity;
            }

            $shippingFee = $subtotal >= 1000000 ? 0 : 30000;
            $order = Order::create([
                'user_id' => $user->id,
                'order_code' => 'EC-'.now()->format('ymd').'-'.strtoupper(Str::random(6)),
                'subtotal' => $subtotal,
                'shipping_fee' => $shippingFee,
                'discount' => 0,
                'total' => $subtotal + $shippingFee,
                'payment_method' => $shipping['payment_method'] ?? 'COD',
                'payment_status' => 'UNPAID',
                'status' => 'PENDING',
                'shipping_name' => $shipping['shipping_name'],
                'shipping_phone' => $shipping['shipping_phone'],
                'shipping_email' => $shipping['shipping_email'],
                'shipping_address' => $shipping['shipping_address'],
                'note' => $shipping['note'] ?? null,
            ]);

            foreach ($cart->items as $item) {
                $product = $locked->get($item->product_id);
                $price = $product->current_price;
                $order->items()->create([
                    'product_id' => $product->id,
                    'product_name_vi' => $product->name_vi ?: $product->name,
                    'product_name_en' => $product->name_en,
                    'sku' => $product->sku,
                    'unit_price' => $price,
                    'quantity' => $item->quantity,
                    'line_total' => $price * $item->quantity,
                ]);
                $product->decrement('stock_quantity', $item->quantity);
            }
            $order->statusHistory()->create(['old_status' => null, 'new_status' => 'PENDING', 'changed_by' => $user->id]);
            $cart->items()->delete();
            $cart->touch();

            return $order->load('items');
        });

        OrderCreated::dispatch($order);
        $this->emails->sendOrderConfirmation($order);

        return $order;
    }
}
