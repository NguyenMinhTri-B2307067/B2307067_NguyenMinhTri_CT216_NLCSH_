<?php

namespace App\Services;

use App\Models\Product;
use Illuminate\Support\Collection;

class RecommendationService
{
    public function getSimilarProducts(Product|int $product, int $limit = 6): Collection
    {
        $product = $product instanceof Product ? $product : Product::findOrFail($product);
        $product->loadMissing('tags');
        $tagIds = $product->tags->pluck('id');

        return Product::query()
            ->with(['category', 'brand', 'tags'])
            ->whereKeyNot($product->id)
            ->where('catalog_status', 'ACTIVE')
            ->where('stock_quantity', '>', 0)
            ->get()
            ->map(function (Product $candidate) use ($product, $tagIds) {
                $score = 0;
                $score += $candidate->component_type && $candidate->component_type === $product->component_type ? 5 : 0;
                $score += $candidate->category_id === $product->category_id ? 3 : 0;
                $score += $candidate->brand_id && $candidate->brand_id === $product->brand_id ? 2 : 0;
                $score += $candidate->socket && $candidate->socket === $product->socket ? 3 : 0;
                $score += $candidate->memory_type && $candidate->memory_type === $product->memory_type ? 2 : 0;
                $score += $candidate->form_factor && $candidate->form_factor === $product->form_factor ? 2 : 0;
                $score += abs($candidate->current_price - $product->current_price) <= ($product->current_price * .25) ? 1 : 0;
                $score += $candidate->tags->pluck('id')->intersect($tagIds)->count();
                $candidate->recommendation_score = $score;

                return $candidate;
            })
            ->filter(fn (Product $candidate) => $candidate->recommendation_score > 0)
            ->sortByDesc(fn (Product $candidate) => sprintf('%05d-%010d', $candidate->recommendation_score, $candidate->id))
            ->take($limit)
            ->values();
    }
}
