<?php

namespace Tests\Feature;

use App\Models\Product;
use Database\Seeders\HomeDataSeeder;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class PcCatalogSeederTest extends TestCase
{
    use RefreshDatabase;

    public function test_pc_catalog_seeder_creates_a_complete_builder_catalog(): void
    {
        $this->seed(HomeDataSeeder::class);
        $this->seed(HomeDataSeeder::class);

        $this->assertSame(24, Product::where('catalog_status', 'ACTIVE')->count());
        foreach (['cpu', 'motherboard', 'ram', 'gpu', 'storage', 'psu', 'case', 'cooler'] as $type) {
            $this->assertSame(3, Product::where('component_type', $type)->where('catalog_status', 'ACTIVE')->count());
        }
        $this->assertDatabaseHas('products', ['sku' => 'PC-CPU-001', 'socket' => 'AM5']);
        $this->assertDatabaseHas('products', ['sku' => 'PC-PSU-002', 'wattage' => 750]);
    }
}
