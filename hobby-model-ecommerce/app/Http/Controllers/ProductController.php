<?php

namespace App\Http\Controllers;

use App\Models\Product;
use Illuminate\Http\Request;

class ProductController extends Controller
{
    public function show($slug)
    {
        // Tìm sản phẩm theo slug, nếu không có thì báo lỗi 404
        $product = Product::with(['brand', 'scale', 'material'])->where('slug', $slug)->firstOrFail();
        
        // Lấy 4 sản phẩm cùng danh mục để hiển thị ở phần "Similar Collectibles"
        $similarProducts = Product::where('category_id', $product->category_id)
                                  ->where('id', '!=', $product->id)
                                  ->inRandomOrder()
                                  ->take(4)
                                  ->get();

        return view('products.show', compact('product', 'similarProducts'));
    }
}
