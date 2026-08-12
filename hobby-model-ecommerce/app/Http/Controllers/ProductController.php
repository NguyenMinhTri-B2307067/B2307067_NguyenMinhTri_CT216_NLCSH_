<?php

namespace App\Http\Controllers;

use App\Models\Product;
use Illuminate\Http\Request;

class ProductController extends Controller
{
    // Hiển thị chi tiết sản phẩm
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
    // Hàm xử lý Live Search
    public function liveSearch(\Illuminate\Http\Request $request)
    {
        $query = \App\Models\Product::query();

        // 1. Lọc theo danh mục (nếu có chọn và khác 'all')
        if ($request->filled('category_slug') && $request->category_slug !== 'all') {
            $query->whereHas('category', function($q) use ($request) {
                $q->where('slug', $request->category_slug);
            });
        }

        // 2. Lọc theo từ khóa (Tìm trong tên sản phẩm)
        if ($request->filled('keyword')) {
            $query->where('name', 'like', '%' . $request->keyword . '%');
        }

        // Lấy tối đa 5 kết quả để hiển thị nhanh trên dropdown
        $products = $query->take(5)->get();

        // Trả về file HTML phụ (partial view) để Javascript gắn vào màn hình
        return view('partials.search_results', compact('products'))->render();
    }
    // Hàm xử lý trang kết quả tìm kiếm
    public function search(Request $request)
    {
        $keyword = $request->input('keyword');

        // Tạm thời bỏ bộ lọc status đi để test xem có ra đúng con Luffy không
        $products = Product::where('name', 'LIKE', '%' . $keyword . '%')
                           ->paginate(12);

        $products->appends(['keyword' => $keyword]);

        return view('search', compact('products', 'keyword'));
    }
}
