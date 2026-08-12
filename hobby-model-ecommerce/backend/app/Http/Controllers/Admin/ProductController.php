<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\Brand;
use App\Models\Category;
use App\Models\Product;
use App\Models\Tag;
use App\Services\PcBuilderService;
use Illuminate\Http\Request;
use Illuminate\Support\Str;

class ProductController extends Controller
{
    public function index(Request $request)
    {
        $query = Product::withTrashed()->with('category', 'brand')->latest();
        if ($request->filled('search')) {
            $query->where(fn ($q) => $q->where('name_vi', 'like', '%'.$request->search.'%')->orWhere('sku', 'like', '%'.$request->search.'%'));
        }
        $products = $query->paginate(15)->withQueryString();

        return $request->wantsJson() ? response()->json($products) : view('admin.products.index', compact('products'));
    }

    public function create()
    {
        return view('admin.products.form', $this->formData(new Product));
    }

    public function edit(Product $product)
    {
        return view('admin.products.form', $this->formData($product));
    }

    public function show(Product $product)
    {
        return response()->json(['product' => $product->load('category', 'brand', 'tags', 'images')]);
    }

    public function store(Request $request)
    {
        $product = Product::create($this->validated($request));
        $product->tags()->sync($request->input('tags', []));

        return $request->wantsJson() ? response()->json(['product' => $product], 201) : redirect()->route('admin.products.index')->with('success', __('messages.admin.saved'));
    }

    public function update(Request $request, Product $product)
    {
        $product->update($this->validated($request, $product));
        $product->tags()->sync($request->input('tags', []));

        return $request->wantsJson() ? response()->json(['product' => $product->fresh()]) : redirect()->route('admin.products.index')->with('success', __('messages.admin.saved'));
    }

    public function destroy(Request $request, Product $product)
    {
        $product->delete();

        return $request->wantsJson() ? response()->noContent() : back()->with('success', __('messages.admin.deleted'));
    }

    private function validated(Request $request, ?Product $product = null): array
    {
        $id = $product?->id;
        $data = $request->validate([
            'category_id' => ['required', 'exists:categories,id'], 'brand_id' => ['nullable', 'exists:brands,id'],
            'name_vi' => ['required', 'string', 'max:255'], 'name_en' => ['nullable', 'string', 'max:255'],
            'slug' => ['nullable', 'string', 'max:255', 'unique:products,slug,'.$id], 'sku' => ['required', 'string', 'max:100', 'unique:products,sku,'.$id],
            'short_description_vi' => ['nullable', 'string'], 'short_description_en' => ['nullable', 'string'],
            'description_vi' => ['nullable', 'string'], 'description_en' => ['nullable', 'string'],
            'series_name' => ['nullable', 'string', 'max:255'], 'character_name' => ['nullable', 'string', 'max:255'],
            'component_type' => ['nullable', 'in:'.implode(',', array_keys(PcBuilderService::COMPONENTS))],
            'socket' => ['nullable', 'string', 'max:40'], 'memory_type' => ['nullable', 'string', 'max:40'],
            'form_factor' => ['nullable', 'string', 'max:40'], 'wattage' => ['nullable', 'integer', 'min:1', 'max:2000'],
            'recommended_psu_wattage' => ['nullable', 'integer', 'min:1', 'max:2000'],
            'tdp_wattage' => ['nullable', 'integer', 'min:1', 'max:2000'], 'length_mm' => ['nullable', 'integer', 'min:1', 'max:1000'],
            'max_gpu_length_mm' => ['nullable', 'integer', 'min:1', 'max:1000'], 'warranty_months' => ['nullable', 'integer', 'min:0', 'max:120'],
            'technical_specs_json' => ['nullable', 'json'],
            'price' => ['required', 'numeric', 'min:0'], 'sale_price' => ['nullable', 'numeric', 'min:0', 'lte:price'],
            'stock_quantity' => ['required', 'integer', 'min:0'], 'image_url' => ['required', 'url'],
            'catalog_status' => ['required', 'in:ACTIVE,INACTIVE'], 'tags' => ['nullable', 'array'], 'tags.*' => ['exists:tags,id'],
        ]);
        $technicalSpecs = filled($data['technical_specs_json'] ?? null) ? json_decode($data['technical_specs_json'], true, 512, JSON_THROW_ON_ERROR) : null;
        unset($data['technical_specs_json']);

        return [...$data, 'technical_specs' => $technicalSpecs, 'name' => $data['name_vi'], 'slug' => $data['slug'] ?: Str::slug($data['name_en'] ?: $data['name_vi']),
            'description' => $data['description_en'] ?: $data['description_vi'], 'status' => $data['stock_quantity'] > 0 ? 'available' : 'out_of_stock'];
    }

    private function formData(Product $product): array
    {
        return ['product' => $product, 'categories' => Category::orderBy('name')->get(), 'brands' => Brand::orderBy('name')->get(), 'tags' => Tag::orderBy('name')->get(), 'componentTypes' => PcBuilderService::COMPONENTS];
    }
}
