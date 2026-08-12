<?php

namespace App\Http\Controllers;

use App\Models\Brand;
use App\Models\Category;
use App\Models\Product;
use App\Models\ProductView;
use App\Services\RecommendationService;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Http\Request;

class ProductController extends Controller
{
    public function index(Request $request)
    {
        $products = $this->filteredQuery($request)->paginate(min((int) $request->input('limit', 12), 48))->withQueryString();
        if ($request->wantsJson()) {
            return response()->json($products);
        }

        return view('products.index', [
            'products' => $products,
            'categories' => Category::where('status', 'ACTIVE')->orderBy('name')->get(),
            'brands' => Brand::where('status', 'ACTIVE')->orderBy('name')->get(),
            'sockets' => Product::whereNotNull('socket')->distinct()->orderBy('socket')->pluck('socket'),
            'memoryTypes' => Product::whereNotNull('memory_type')->distinct()->orderBy('memory_type')->pluck('memory_type'),
            'formFactors' => Product::whereNotNull('form_factor')->distinct()->orderBy('form_factor')->pluck('form_factor'),
        ]);
    }

    public function show(Request $request, string $slug, RecommendationService $recommendations)
    {
        $product = Product::with(['brand', 'category', 'scale', 'material', 'images', 'tags'])
            ->where('slug', $slug)->where('catalog_status', 'ACTIVE')->firstOrFail();
        $this->recordView($request, $product);
        $similarProducts = $recommendations->getSimilarProducts($product);
        if ($request->wantsJson()) {
            return response()->json(['product' => $product, 'recommendations' => $similarProducts]);
        }

        return view('products.show', compact('product', 'similarProducts'));
    }

    public function byId(Request $request, Product $product, RecommendationService $recommendations)
    {
        return $this->show($request, $product->slug, $recommendations);
    }

    public function recommendations(Product $product, RecommendationService $service)
    {
        return response()->json(['data' => $service->getSimilarProducts($product)]);
    }

    public function liveSearch(Request $request)
    {
        $request->merge(['search' => $request->input('keyword'), 'limit' => 6]);
        $products = $this->filteredQuery($request)->take(6)->get();

        return response()->json($products->map(fn (Product $product) => [
            'name' => $product->localized_name,
            'slug' => $product->slug,
            'url' => route('products.show', $product->slug),
            'price' => $product->current_price,
            'image_url' => $product->image_url,
            'meta' => collect([
                $product->brand?->name,
                $product->socket,
                $product->memory_type,
                $product->form_factor,
            ])->filter()->join(' · '),
        ]));
    }

    private function filteredQuery(Request $request): Builder
    {
        $query = Product::query()->with(['category', 'brand', 'tags'])
            ->where('catalog_status', 'ACTIVE');

        if ($request->filled('category')) {
            $query->whereHas('category', fn ($q) => $q->where('slug', $request->category)->orWhere('id', $request->category));
        }
        if ($request->filled('brand')) {
            $query->whereHas('brand', fn ($q) => $q->where('slug', $request->brand)->orWhere('id', $request->brand));
        }
        if ($request->filled('series')) {
            $query->where('series_name', $request->series);
        }
        if ($request->filled('socket')) {
            $query->where('socket', $request->socket);
        }
        if ($request->filled('memory_type')) {
            $query->where('memory_type', $request->memory_type);
        }
        if ($request->filled('form_factor')) {
            $query->where('form_factor', $request->form_factor);
        }
        if ($request->filled('component_type')) {
            $query->where('component_type', $request->component_type);
        }
        if ($request->filled('price_min')) {
            $query->whereRaw('COALESCE(sale_price, price) >= ?', [(float) $request->price_min]);
        }
        if ($request->filled('price_max')) {
            $query->whereRaw('COALESCE(sale_price, price) <= ?', [(float) $request->price_max]);
        }
        if ($request->boolean('in_stock')) {
            $query->where('stock_quantity', '>', 0);
        }
        if ($request->filled('search')) {
            $term = '%'.str_replace(['%', '_'], ['\\%', '\\_'], $request->search).'%';
            $query->where(function (Builder $q) use ($term) {
                $q->where('name_vi', 'like', $term)->orWhere('name_en', 'like', $term)
                    ->orWhere('description_vi', 'like', $term)->orWhere('description_en', 'like', $term)
                    ->orWhere('series_name', 'like', $term)->orWhere('character_name', 'like', $term)
                    ->orWhere('sku', 'like', $term)->orWhere('socket', 'like', $term)
                    ->orWhere('memory_type', 'like', $term)->orWhere('form_factor', 'like', $term)
                    ->orWhere('technical_specs', 'like', $term)
                    ->orWhereHas('brand', fn ($brand) => $brand->where('name', 'like', $term))
                    ->orWhereHas('tags', fn ($tag) => $tag->where('name', 'like', $term));
            });
        }

        match ($request->input('sort')) {
            'price_asc' => $query->orderByRaw('COALESCE(sale_price, price) ASC'),
            'price_desc' => $query->orderByRaw('COALESCE(sale_price, price) DESC'),
            'best_selling' => $query->withSum('orderItems as sold_quantity', 'quantity')->orderByDesc('sold_quantity'),
            default => $query->latest(),
        };

        return $query;
    }

    private function recordView(Request $request, Product $product): void
    {
        $sessionId = $request->session()->getId();
        $exists = ProductView::where('product_id', $product->id)->where('session_id', $sessionId)
            ->where('created_at', '>=', now()->subMinutes(30))->exists();
        if (! $exists) {
            ProductView::create([
                'product_id' => $product->id, 'user_id' => $request->user()?->id,
                'session_id' => $sessionId, 'ip_hash' => hash('sha256', (string) $request->ip()),
            ]);
        }
    }
}
