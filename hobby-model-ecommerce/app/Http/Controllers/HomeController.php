<?php

namespace App\Http\Controllers;

use App\Models\Product;
use App\Models\Category;
use Illuminate\Http\Request;

class HomeController extends Controller
{
    public function index()
    {
        // Lấy tất cả danh mục
        $categories = Category::all();
        
        // Lấy các sản phẩm được đánh dấu "is_recommended"
        $products = Product::where('is_recommended', true)->get();

        return view('home', compact('products', 'categories'));
    }
}
