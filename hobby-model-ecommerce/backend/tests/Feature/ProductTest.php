<?php

namespace Tests\Feature;

use App\Models\Brand;
use App\Models\Category;
use App\Models\Product;
use App\Models\Tag;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class ProductTest extends TestCase
{
    use RefreshDatabase;

    public function test_catalog_supports_pc_search_filters_and_localized_page(): void
    {
        [$target] = $this->catalog();

        $this->getJson('/api/products?search=7600')->assertOk()->assertJsonPath('total', 1)->assertJsonPath('data.0.id', $target->id);
        $this->getJson('/api/search?keyword=7600')->assertOk()->assertJsonCount(1)
            ->assertJsonPath('0.name', 'Vi xử lý Ryzen 5 7600')
            ->assertJsonPath('0.url', route('products.show', $target->slug))
            ->assertJsonPath('0.meta', 'AMD · AM5 · DDR5');
        $this->getJson('/api/products?search=vi xử lý Ryzen')->assertOk()->assertJsonPath('total', 2);
        $this->getJson('/api/products?brand=amd&socket=AM5&memory_type=DDR5&in_stock=1')->assertOk()->assertJsonPath('total', 2);
        $this->withSession(['locale' => 'en'])->get('/products/'.$target->slug)->assertOk()->assertSee('AMD Ryzen 5 7600')->assertSee('AM5');
    }

    public function test_pc_recommendation_is_scored_and_excludes_current_product(): void
    {
        [$target, $other] = $this->catalog();
        $response = $this->getJson('/api/products/'.$target->id.'/recommendations')->assertOk();

        $this->assertSame($other->id, $response->json('data.0.id'));
        $this->assertNotContains($target->id, collect($response->json('data'))->pluck('id'));
        $this->assertGreaterThanOrEqual(10, $response->json('data.0.recommendation_score'));
    }

    private function catalog(): array
    {
        $category = Category::create(['name' => 'CPU', 'name_vi' => 'CPU', 'name_en' => 'Processors', 'slug' => 'cpu', 'status' => 'ACTIVE']);
        $brand = Brand::create(['name' => 'AMD', 'slug' => 'amd', 'status' => 'ACTIVE']);
        $tag = Tag::create(['name' => 'gaming', 'slug' => 'gaming']);
        $target = $this->product($category->id, $brand->id, 'ryzen-5-7600', 'Vi xử lý Ryzen 5 7600', 'AMD Ryzen 5 7600');
        $other = $this->product($category->id, $brand->id, 'ryzen-7-7700', 'Vi xử lý Ryzen 7 7700', 'AMD Ryzen 7 7700');
        $target->tags()->attach($tag);
        $other->tags()->attach($tag);

        return [$target, $other];
    }

    private function product(int $category, int $brand, string $slug, string $vi, string $en): Product
    {
        return Product::create([
            'category_id' => $category, 'brand_id' => $brand, 'name' => $en, 'name_vi' => $vi, 'name_en' => $en,
            'slug' => $slug, 'sku' => strtoupper($slug), 'component_type' => 'cpu', 'socket' => 'AM5', 'memory_type' => 'DDR5',
            'image_url' => 'https://example.com/'.$slug.'.jpg', 'price' => 5000000, 'stock_quantity' => 5,
            'description' => $en, 'description_vi' => $vi, 'description_en' => $en,
            'technical_specs' => ['cores' => 6], 'warranty_months' => 36, 'status' => 'available', 'catalog_status' => 'ACTIVE',
        ]);
    }
}
