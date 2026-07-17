<?php

namespace App\Http\Controllers;

use App\Models\Product;
use App\Models\Category;
use Illuminate\Http\Request;

class HomeController extends Controller
{
    public function index()
    {
         $categories = Category::all();
        
        // 1. Sản phẩm gợi ý 
        $recommendedProducts = Product::where('is_recommended', true)->take(4)->get();
        
        // 2. Sản phẩm Available 
        $availableProducts = Product::where('status', 'available')->take(8)->get();
        
        // 3. Sản phẩm Pre-order 
        $preOrderProducts = Product::where('status', 'pre_order')->take(4)->get();

        return view('home', compact('categories', 'recommendedProducts', 'availableProducts', 'preOrderProducts'));
    }
}
