<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use App\Models\Brand;
use App\Models\Scale;
use App\Models\Material;
use Illuminate\Support\Str;

class AttributeSeeder extends Seeder
{
    public function run(): void
    {
        // Brands for Marvel, DBZ, One Piece
        $brands = ['Hot Toys', 'MegaHouse', 'Bandai', 'Iron Studios'];
        foreach ($brands as $brand) {
            Brand::firstOrCreate(['name' => $brand, 'slug' => Str::slug($brand)]);
        }

        // Standard Scales
        $scales = ['1/4', '1/6', '1/8', '1/12', 'Non-scale'];
        foreach ($scales as $scale) {
            Scale::firstOrCreate(['name' => $scale, 'slug' => Str::slug($scale)]);
        }

        // Materials
        $materials = ['PVC/ABS', 'Polystone', 'Diecast', 'Resin'];
        foreach ($materials as $material) {
            Material::firstOrCreate(['name' => $material, 'slug' => Str::slug($material)]);
        }
    }
}