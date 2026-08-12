<?php

namespace App\Http\Controllers;

use App\Services\CartService;
use App\Services\PcBuilderService;
use Illuminate\Http\Request;

class PcBuilderController extends Controller
{
    public function index(Request $request, PcBuilderService $builder)
    {
        $componentIds = collect(array_keys(PcBuilderService::COMPONENTS))
            ->mapWithKeys(fn (string $type) => [$type => $request->integer($type) ?: null])
            ->all();
        $selected = $builder->selectedProducts($componentIds);
        $analysis = $builder->analyse($selected);

        if ($request->wantsJson()) {
            return response()->json(['selected' => $selected->values(), 'analysis' => $analysis]);
        }

        return view('pc-builder.index', [
            'componentTypes' => PcBuilderService::COMPONENTS,
            'components' => $builder->availableComponents(),
            'selected' => $selected,
            'analysis' => $analysis,
        ]);
    }

    public function addToCart(Request $request, PcBuilderService $builder, CartService $cartService)
    {
        $data = $request->validate([
            'components' => ['required', 'array'],
            'components.*' => ['nullable', 'integer', 'exists:products,id'],
        ]);
        $builder->addBuildToCart($request->user(), $data['components'], $cartService);

        if ($request->wantsJson()) {
            return response()->json(['message' => __('messages.builder.added')]);
        }

        return redirect()->route('cart.index')->with('success', __('messages.builder.added'));
    }
}
