<?php

namespace App\Http\Controllers;

use App\Models\Category;
use App\Models\Product;

class HomeController extends Controller
{
    public function index()
    {
        $active = fn ($query) => $query->where('catalog_status', 'ACTIVE')->with(['brand', 'category']);
        return view('home', [
            'categories' => Category::where('status', 'ACTIVE')->withCount('products')->take(6)->get(),
            'recommendedProducts' => $active(Product::query())->where('is_recommended', true)->take(4)->get(),
            'availableProducts' => $active(Product::query())->where('stock_quantity', '>', 0)->latest()->take(8)->get(),
            'preOrderProducts' => $active(Product::query())->where('status', 'pre_order')->take(4)->get(),
        ]);
    }
}
