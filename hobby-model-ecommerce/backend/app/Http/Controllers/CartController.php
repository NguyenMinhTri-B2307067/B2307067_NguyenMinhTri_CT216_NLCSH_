<?php

namespace App\Http\Controllers;

use App\Models\Product;
use App\Services\CartService;
use Illuminate\Http\Request;

class CartController extends Controller
{
    public function __construct(private CartService $carts) {}

    public function index(Request $request)
    {
        $cart = $this->carts->getForUser($request->user());
        $subtotal = $this->carts->subtotal($cart);
        return $request->wantsJson() ? response()->json(compact('cart', 'subtotal')) : view('cart.index', compact('cart', 'subtotal'));
    }

    public function store(Request $request)
    {
        $data = $request->validate(['product_id' => ['required', 'exists:products,id'], 'quantity' => ['required', 'integer', 'min:1', 'max:99']]);
        $cart = $this->carts->add($request->user(), Product::findOrFail($data['product_id']), $data['quantity']);
        return $request->wantsJson() ? response()->json(['cart' => $cart], 201) : back()->with('success', __('messages.cart.added'));
    }

    public function update(Request $request, int $item)
    {
        $data = $request->validate(['quantity' => ['required', 'integer', 'min:0', 'max:99']]);
        $cart = $this->carts->update($request->user(), $item, $data['quantity']);
        return $request->wantsJson() ? response()->json(['cart' => $cart]) : back()->with('success', __('messages.cart.updated'));
    }

    public function destroy(Request $request, int $item)
    {
        $cart = $this->carts->remove($request->user(), $item);
        return $request->wantsJson() ? response()->json(['cart' => $cart]) : back()->with('success', __('messages.cart.removed'));
    }
}
