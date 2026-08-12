<?php

namespace Tests\Feature;

use App\Models\Category;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class PcBuilderTest extends TestCase
{
    use RefreshDatabase;

    public function test_builder_detects_compatible_and_incompatible_components(): void
    {
        $build = $this->compatibleBuild();
        $query = http_build_query(collect($build)->mapWithKeys(fn (Product $product, string $type) => [$type => $product->id])->all());

        $this->getJson('/api/pc-builder/validate?'.$query)
            ->assertOk()->assertJsonPath('analysis.complete', true)
            ->assertJsonPath('analysis.compatible', true)
            ->assertJsonPath('analysis.required_wattage', 650);

        $intelBoard = $this->createComponent('motherboard', ['socket' => 'LGA1700', 'memory_type' => 'DDR5', 'form_factor' => 'ATX']);
        $this->getJson('/api/pc-builder/validate?cpu='.$build['cpu']->id.'&motherboard='.$intelBoard->id)
            ->assertOk()->assertJsonPath('analysis.compatible', false)
            ->assertJsonPath('analysis.issues.0.code', 'socket_mismatch');
    }

    public function test_customer_can_add_a_complete_build_to_cart_in_one_action(): void
    {
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $build = $this->compatibleBuild();

        $this->actingAs($customer)->post('/pc-builder/cart', [
            'components' => collect($build)->map(fn (Product $product) => $product->id)->all(),
        ])->assertRedirect('/cart');

        $this->assertDatabaseCount('cart_items', 7);
        foreach ($build as $product) {
            $this->assertDatabaseHas('cart_items', ['product_id' => $product->id, 'quantity' => 1]);
        }
    }

    public function test_incompatible_build_is_not_added_to_cart(): void
    {
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $build = $this->compatibleBuild();
        $build['motherboard']->update(['socket' => 'LGA1700']);

        $this->actingAs($customer)->from('/pc-builder')->post('/pc-builder/cart', [
            'components' => collect($build)->map(fn (Product $product) => $product->id)->all(),
        ])->assertRedirect('/pc-builder')->assertSessionHasErrors('components');

        $this->assertDatabaseCount('cart_items', 0);
    }

    private function compatibleBuild(): array
    {
        return [
            'cpu' => $this->createComponent('cpu', ['socket' => 'AM5', 'memory_type' => 'DDR5', 'tdp_wattage' => 65]),
            'motherboard' => $this->createComponent('motherboard', ['socket' => 'AM5', 'memory_type' => 'DDR5', 'form_factor' => 'ATX']),
            'ram' => $this->createComponent('ram', ['memory_type' => 'DDR5']),
            'gpu' => $this->createComponent('gpu', ['recommended_psu_wattage' => 650, 'length_mm' => 267, 'tdp_wattage' => 220]),
            'storage' => $this->createComponent('storage'),
            'psu' => $this->createComponent('psu', ['wattage' => 750]),
            'case' => $this->createComponent('case', ['max_gpu_length_mm' => 360, 'technical_specs' => ['supported_form_factors' => ['ATX', 'Micro-ATX']]]),
        ];
    }

    private function createComponent(string $type, array $attributes = []): Product
    {
        $category = Category::firstOrCreate(['slug' => $type], ['name' => strtoupper($type), 'name_vi' => strtoupper($type), 'name_en' => strtoupper($type), 'status' => 'ACTIVE']);
        $suffix = Product::withTrashed()->count() + 1;

        return Product::create([
            'category_id' => $category->id, 'name' => strtoupper($type).' '.$suffix,
            'name_vi' => strtoupper($type).' '.$suffix, 'name_en' => strtoupper($type).' '.$suffix,
            'slug' => $type.'-'.$suffix, 'sku' => 'TEST-'.$suffix, 'component_type' => $type,
            'image_url' => 'https://example.com/'.$type.'.jpg', 'price' => 1000000,
            'stock_quantity' => 5, 'description' => 'PC component', 'status' => 'available',
            'catalog_status' => 'ACTIVE', 'warranty_months' => 36, ...$attributes,
        ]);
    }
}
