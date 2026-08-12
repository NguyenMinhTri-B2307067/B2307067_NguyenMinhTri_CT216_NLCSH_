<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Category;
use App\Models\Product;

class CategoryController extends Controller
{
    public function show($slug)
    {
        $category = Category::where('slug', $slug)->firstOrFail();

        // Đổi từ get() sang paginate(12) để mỗi trang hiển thị 12 sản phẩm
        $products = Product::where('category_id', $category->id)->paginate(12);

        return view('category.show', compact('category', 'products'));
    }
}
