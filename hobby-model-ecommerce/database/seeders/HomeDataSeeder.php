<?php

namespace Database\Seeders;

use App\Models\Category;
use App\Models\Product;
use Illuminate\Database\Seeder;
use Illuminate\Support\Str;

class HomeDataSeeder extends Seeder
{
    public function run(): void
    {
        // 1. Tạo danh sách Categories theo các nút bấm trên UI
        $categories = ['Marvel', 'DC Comics', 'Anime', '1/6 Scale', 'Mecha', 'Statues'];
        $catIds = [];
        
        foreach ($categories as $catName) {
            $category = Category::create([
                'name' => $catName,
                'slug' => Str::slug($catName)
            ]);
            $catIds[$catName] = $category->id;
        }

        // 2. Tạo 4 sản phẩm mẫu y hệt phần "Recommended For You"
        $products = [
            [
                'category_id' => $catIds['Mecha'], // Phân loại tạm
                'name' => 'Shadow Strider Mk-II',
                'series_name' => 'CYBER SERIES',
                'price' => 299.99,
                'reward_points' => 150,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
            ],
            [
                'category_id' => $catIds['Mecha'],
                'name' => 'Aegis Titan Premium',
                'series_name' => 'MECHA CORE',
                'price' => 899.99,
                'reward_points' => 450,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
            ],
            [
                'category_id' => $catIds['Statues'],
                'name' => 'Valkyrie Commander',
                'series_name' => 'FANTASY REALM',
                'price' => 249.99,
                'reward_points' => 120,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
            ],
            [
                'category_id' => $catIds['Anime'],
                'name' => 'Impact Hero 1/7',
                'series_name' => 'ANIME LEGENDS',
                'price' => 189.99,
                'reward_points' => 200,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
            ]
        ];

        foreach ($products as $item) {
            Product::create([
                'category_id' => $item['category_id'],
                'name' => $item['name'],
                'slug' => Str::slug($item['name']),
                'series_name' => $item['series_name'],
                'price' => $item['price'],
                'reward_points' => $item['reward_points'],
                'image_url' => $item['image_url'],
                'is_recommended' => true,
            ]);
        }
    }
}