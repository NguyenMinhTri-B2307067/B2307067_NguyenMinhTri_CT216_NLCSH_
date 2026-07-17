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
        $categories = ['Marvel', 'Dragon Ball', 'One Piece', 'Gunpla'];
        $catIds = [];
        
        foreach ($categories as $catName) {
            $category = Category::create([
                'name' => $catName,
                'slug' => Str::slug($catName)
            ]);
            $catIds[$catName] = $category->id;
        }

        // 2. Tạo danh sách sản phẩm giả lập cho cả 3 Section trên trang chủ
        $products = [
            // --- MỤC 1: RECOMMENDED FOR YOU (is_recommended = true) ---
            [
                'category_id' => $catIds['Marvel'],
                'name' => 'Shadow Strider Mk-II',
                'series_name' => 'CYBER SERIES',
                'price' => 299.99,
                'reward_points' => 150,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => true,
                'status' => 'available',
            ],
            [
                'category_id' => $catIds['Dragon Ball'],
                'name' => 'Aegis Titan Premium',
                'series_name' => 'MECHA CORE',
                'price' => 899.99,
                'reward_points' => 450,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => true,
                'status' => 'available',
            ],
            [
                'category_id' => $catIds['One Piece'],
                'name' => 'Valkyrie Commander',
                'series_name' => 'FANTASY REALM',
                'price' => 249.99,
                'reward_points' => 120,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => true,
                'status' => 'available',
            ],
            [
                'category_id' => $catIds['One Piece'],
                'name' => 'Monkey D. Luffy Gear 5',
                'series_name' => 'ANIME LEGENDS',
                'price' => 189.99,
                'reward_points' => 200,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => true,
                'status' => 'available',
            ],

            // --- MỤC 2: AVAILABLE NOW (is_recommended = false, status = available) ---
            [
                'category_id' => $catIds['Gunpla'],
                'name' => 'Perfect Grade Unleashed RX-78-2',
                'series_name' => 'BANDAI PREMIUM',
                'price' => 350.00,
                'reward_points' => 500,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => false,
                'status' => 'available',
            ],
            [
                'category_id' => $catIds['Marvel'],
                'name' => 'Spider-Man Advanced Suit 1/6',
                'series_name' => 'HOT TOYS',
                'price' => 275.00,
                'reward_points' => 250,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => false,
                'status' => 'available',
            ],

            // --- MỤC 3: PRE-ORDER (is_recommended = false, status = pre_order) ---
            [
                'category_id' => $catIds['One Piece'],
                'name' => 'Roronoa Zoro Ashura Resin Statue',
                'series_name' => 'ELITE STUDIO',
                'price' => 1200.00,
                'reward_points' => 1500,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => false,
                'status' => 'pre_order',
            ],
            [
                'category_id' => $catIds['Gunpla'],
                'name' => 'MGEX Strike Freedom',
                'series_name' => 'BANDAI MASTER GRADE',
                'price' => 180.00,
                'reward_points' => 200,
                'image_url' => 'https://images.wallpapersden.com/image/download/one-piece-egghead_bmZubW2UmZqaraWkpJRmbmdlrWZoamU.jpg',
                'is_recommended' => false,
                'status' => 'pre_order',
            ]
        ];

        // 3. Vòng lặp Insert dữ liệu vào Database
        foreach ($products as $item) {
            Product::create([
                'category_id' => $item['category_id'],
                'name' => $item['name'],
                'slug' => Str::slug($item['name']),
                'series_name' => $item['series_name'],
                'price' => $item['price'],
                'reward_points' => $item['reward_points'],
                'image_url' => $item['image_url'],
                'is_recommended' => $item['is_recommended'],
                'status' => $item['status'], // Chèn đúng trạng thái vào bảng
            ]);
        }
    }
}