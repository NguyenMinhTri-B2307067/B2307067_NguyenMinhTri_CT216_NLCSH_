<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Brand;
use App\Models\Category;
use Illuminate\Http\Request;
use Illuminate\Support\Str;

class CatalogController extends Controller
{
    public function index()
    {
        return view('admin.catalog.index', [
            'categories' => Category::withCount('products')->orderBy('name')->get(),
            'brands' => Brand::withCount('products')->orderBy('name')->get(),
        ]);
    }

    public function categories() { return response()->json(Category::withCount('products')->paginate(25)); }
    public function brands() { return response()->json(Brand::withCount('products')->paginate(25)); }
    public function category(Request $request, ?Category $category = null)
    {
        $data = $request->validate(['name_vi' => ['required'], 'name_en' => ['nullable'], 'description_vi' => ['nullable'], 'description_en' => ['nullable'], 'status' => ['required', 'in:ACTIVE,INACTIVE']]);
        $data['name'] = $data['name_vi']; $data['slug'] = $category?->slug ?: Str::slug($data['name_en'] ?: $data['name_vi']);
        $category ? $category->update($data) : $category = Category::create($data);
        return $request->wantsJson()
            ? response()->json(['category' => $category], $category->wasRecentlyCreated ? 201 : 200)
            : back()->with('success', __('messages.admin.saved'));
    }
    public function brand(Request $request, ?Brand $brand = null)
    {
        $data = $request->validate(['name' => ['required'], 'description' => ['nullable'], 'logo_url' => ['nullable', 'url'], 'status' => ['required', 'in:ACTIVE,INACTIVE']]);
        $data['slug'] = $brand?->slug ?: Str::slug($data['name']);
        $brand ? $brand->update($data) : $brand = Brand::create($data);
        return $request->wantsJson()
            ? response()->json(['brand' => $brand], $brand->wasRecentlyCreated ? 201 : 200)
            : back()->with('success', __('messages.admin.saved'));
    }
    public function deleteCategory(Request $request, Category $category) { abort_if($category->products()->exists(), 422, __('messages.admin.category_in_use')); $category->delete(); return $request->wantsJson() ? response()->noContent() : back()->with('success', __('messages.admin.deleted')); }
    public function deleteBrand(Request $request, Brand $brand) { abort_if($brand->products()->exists(), 422, __('messages.admin.brand_in_use')); $brand->delete(); return $request->wantsJson() ? response()->noContent() : back()->with('success', __('messages.admin.deleted')); }
}
