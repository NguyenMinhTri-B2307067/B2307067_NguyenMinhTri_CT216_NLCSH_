<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Product;
use App\Models\Category;


class HomeController extends Controller
{
    public function index()
    {
        $categories = Category::all();
        // 1. Lấy sản phẩm Recommended (Eager load thêm brand để tránh N+1 query)
        $recommendedProducts = Product::with('brand')
                                      ->where('is_recommended', true)
                                      ->take(4)
                                      ->get();

        // 2. Lấy sản phẩm Available Now
        $availableProducts = Product::with('brand')
                                    ->where('status', 'available')
                                    ->orderBy('created_at', 'desc')
                                    ->take(4)
                                    ->get();

        // 3. Lấy sản phẩm Pre-Order
        $preOrderProducts = Product::with('brand')
                                   ->where('status', 'pre_order')
                                   ->take(4)
                                   ->get();

        return view('home', compact('categories', 'recommendedProducts', 'availableProducts', 'preOrderProducts'));
    }
}
