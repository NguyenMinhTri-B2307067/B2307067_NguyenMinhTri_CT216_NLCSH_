<?php

namespace App\Http\Controllers;

use App\Models\Category;

class CategoryController extends Controller
{
    public function show(string $slug)
    {
        $category = Category::where('slug', $slug)->where('status', 'ACTIVE')->firstOrFail();
        return redirect()->route('products.index', ['category' => $category->slug]);
    }
}
