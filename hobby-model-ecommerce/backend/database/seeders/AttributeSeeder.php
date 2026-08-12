<?php

namespace Database\Seeders;

use App\Models\Brand;
use App\Models\Material;
use App\Models\Scale;
use Illuminate\Database\Seeder;
use Illuminate\Support\Str;

class AttributeSeeder extends Seeder
{
    public function run(): void
    {
        $brands = ['AMD', 'Intel', 'ASUS', 'MSI', 'Gigabyte', 'Kingston', 'Corsair', 'G.Skill', 'NVIDIA', 'Sapphire', 'Samsung', 'Western Digital', 'Crucial', 'Cooler Master', 'Seasonic', 'NZXT', 'Thermalright', 'DeepCool', 'Noctua'];
        foreach ($brands as $brand) {
            Brand::firstOrCreate(['name' => $brand, 'slug' => Str::slug($brand)]);
        }

        // Legacy attributes are retained for backward-compatible migrations.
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
