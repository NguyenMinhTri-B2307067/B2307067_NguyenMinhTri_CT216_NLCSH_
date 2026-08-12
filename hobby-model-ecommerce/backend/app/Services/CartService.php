<?php

namespace App\Services;

use App\Models\Cart;
use App\Models\Product;
use App\Models\User;
use Illuminate\Validation\ValidationException;

class CartService
{
    public function getForUser(User $user): Cart
    {
        return Cart::firstOrCreate(['user_id' => $user->id])->load('items.product.category', 'items.product.brand');
    }

    public function add(User $user, Product $product, int $quantity): Cart
    {
        if ($product->catalog_status !== 'ACTIVE' || $product->stock_quantity < 1) {
            throw ValidationException::withMessages(['product' => __('messages.cart.unavailable')]);
        }
        $cart = $this->getForUser($user);
        $item = $cart->items()->firstOrNew(['product_id' => $product->id]);
        $newQuantity = ($item->exists ? $item->quantity : 0) + $quantity;
        if ($newQuantity > $product->stock_quantity) {
            throw ValidationException::withMessages(['quantity' => __('messages.cart.stock_limit')]);
        }
        $item->quantity = $newQuantity;
        $item->save();
        $cart->touch();
        return $this->getForUser($user);
    }

    public function update(User $user, int $itemId, int $quantity): Cart
    {
        $cart = $this->getForUser($user);
        $item = $cart->items()->whereKey($itemId)->firstOrFail();
        if ($quantity > $item->product->stock_quantity) {
            throw ValidationException::withMessages(['quantity' => __('messages.cart.stock_limit')]);
        }
        $quantity === 0 ? $item->delete() : $item->update(['quantity' => $quantity]);
        $cart->touch();
        return $this->getForUser($user);
    }

    public function remove(User $user, int $itemId): Cart
    {
        return $this->update($user, $itemId, 0);
    }

    public function subtotal(Cart $cart): float
    {
        return (float) $cart->items->sum(fn ($item) => $item->quantity * $item->product->current_price);
    }
}
