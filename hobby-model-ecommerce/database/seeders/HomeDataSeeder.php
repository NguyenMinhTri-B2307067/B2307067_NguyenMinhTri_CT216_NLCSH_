<?php

namespace Database\Seeders;

use Illuminate\Database\Seeder;
use App\Models\Product;
use App\Models\Brand;
use App\Models\Scale;
use App\Models\Material;
use App\Models\Category;

class HomeDataSeeder extends Seeder
{
    public function run(): void
    {
        // 1. TẠO CATEGORY THEO TÊN SERIES (MARVEL, ONE PIECE, DRAGON BALL)
        $categoryData = [
            ['name' => 'MARVEL', 'slug' => 'marvel'],
            ['name' => 'ONE PIECE', 'slug' => 'one-piece'],
            ['name' => 'DRAGON BALL', 'slug' => 'dragon-ball'],
        ];

        $categories = [];
        foreach ($categoryData as $data) {
            $categories[$data['slug']] = Category::firstOrCreate(
                ['slug' => $data['slug']],
                ['name' => $data['name']]
            );
        }

        // 2. TẠO DANH SÁCH HÃNG SẢN XUẤT (BRANDS)
        $brandData = [
            ['name' => 'Hot Toys', 'slug' => 'hot-toys'],
            ['name' => 'MegaHouse', 'slug' => 'megahouse'],
            ['name' => 'Bandai', 'slug' => 'bandai'],
            ['name' => 'Iron Studios', 'slug' => 'iron-studios'],
        ];

        foreach ($brandData as $data) {
            Brand::firstOrCreate(
                ['slug' => $data['slug']],
                ['name' => $data['name']]
            );
        }

        // 3. LẤY IDs ĐỂ LIÊN KẾT KHÓA NGOẠI
        $hotToys = Brand::where('name', 'Hot Toys')->value('id');
        $megaHouse = Brand::where('name', 'MegaHouse')->value('id');
        $bandai = Brand::where('name', 'Bandai')->value('id');
        $ironStudios = Brand::where('name', 'Iron Studios')->value('id');

        $scale16 = Scale::where('name', '1/6')->value('id');
        $scale14 = Scale::where('name', '1/4')->value('id');
        $scale112 = Scale::where('name', '1/12')->value('id');
        $scaleNon = Scale::where('name', 'Non-scale')->value('id');

        $pvcAbs = Material::where('name', 'PVC/ABS')->value('id');
        $polystone = Material::where('name', 'Polystone')->value('id');
        $diecast = Material::where('name', 'Diecast')->value('id');

        // --- 4. TẠO SẢN PHẨM ---

        // 4.1 MARVEL: SPIDER-MAN
        Product::updateOrCreate(
            ['slug' => 'spider-man-advanced-suit'],
            [
                'category_id' => $categories['marvel']->id, // Trỏ về Category MARVEL
                'brand_id' => $hotToys,
                'scale_id' => $scale16,
                'material_id' => $pvcAbs,
                'name' => 'Spider-Man (Advanced Suit 2.0)',
                'series_name' => 'MARVEL',
                'image_url' => 'https://ae01.alicdn.com/kf/S43e91a5cce294f39b13a234e99e7ec44A.jpg',
                'price' => 320.00,
                'stock_quantity' => 4,
                'reward_points' => 95,
                'is_recommended' => true,
                'description' => "Designed closely to his appearance in Marvel's Spider-Man. This 1/6 scale figure brings ultra-sharp details to the newly crafted Advanced Suit 2.0. The highly flexible stretch fabric allows for dynamic aerial posing without wrinkling or damaging the material.",
                'specifications' => "- Height: 30cm\n- Over 30 points of articulation\n- Accessories: Web Wings, spider web effects, and an alternate Peter Parker head sculpt",
                'shipping_returns' => "Standard packaging with an outer protective carton box (shipper box). 7-day return policy for manufacturer defects.",
                'status' => 'available'
            ]
        );

        // 4.2 ONE PIECE: LUFFY
        Product::updateOrCreate(
            ['slug' => 'luffy-gear-5-maximum'],
            [
                'category_id' => $categories['one-piece']->id, // Trỏ về Category ONE PIECE
                'brand_id' => $megaHouse,
                'scale_id' => $scaleNon,
                'material_id' => $pvcAbs,
                'name' => 'Monkey D. Luffy - Gear 5 (Maximum)',
                'series_name' => 'ONE PIECE',
                'image_url' => 'https://ae01.alicdn.com/kf/S43e91a5cce294f39b13a234e99e7ec44A.jpg',
                'price' => 280.00,
                'stock_quantity' => 10,
                'reward_points' => 80,
                'is_recommended' => true,
                'description' => "Recreates the explosive moment of the Emperor awakening the power of the Sun God Nika. The lightning and smoke effects are meticulously sculpted, and Luffy's signature free-spirited smile is perfectly captured in the prestigious P.O.P Maximum line.",
                'specifications' => "- Height: 23cm\n- Width: 22cm\n- Premium matte finish with seamless gradient paint application",
                'shipping_returns' => "In stock. Express inner-city delivery within 2 hours.",
                'status' => 'available'
            ]
        );

        // 4.3 DRAGON BALL: GOKU
        Product::updateOrCreate(
            ['slug' => 'goku-ultra-instinct-shf'],
            [
                'category_id' => $categories['dragon-ball']->id, // Trỏ về Category DRAGON BALL
                'brand_id' => $bandai,
                'scale_id' => $scale112,
                'material_id' => $pvcAbs,
                'name' => 'Son Goku - Ultra Instinct (Toyotarou Edition)',
                'series_name' => 'DRAGON BALL',
                'image_url' => 'https://ae01.alicdn.com/kf/S43e91a5cce294f39b13a234e99e7ec44A.jpg',
                'price' => 85.00,
                'stock_quantity' => 25,
                'reward_points' => 20,
                'is_recommended' => false,
                'description' => "The S.H.Figuarts Ultra Instinct (Perfected) edition, supervised directly by manga artist Toyotarou. This figure features highly detailed metallic silver hair and battle-damaged torn clothing for an incredibly dynamic and authentic look.",
                'specifications' => "- Height: 14.5cm\n- Features the latest generation butterfly joints\n- Includes an exclusive V-Jump artbook",
                'shipping_returns' => "Nationwide delivery in 3-5 days. 30-day warranty for loose joints.",
                'status' => 'available'
            ]
        );

        // 4.4 MARVEL: IRON MAN
        Product::updateOrCreate(
            ['slug' => 'iron-man-mark-85-diecast'],
            [
                'category_id' => $categories['marvel']->id, // Trỏ về Category MARVEL
                'brand_id' => $hotToys,
                'scale_id' => $scale16,
                'material_id' => $diecast,
                'name' => 'Iron Man Mark LXXXV (Diecast)',
                'series_name' => 'MARVEL',
                'image_url' => 'https://ae01.alicdn.com/kf/S43e91a5cce294f39b13a234e99e7ec44A.jpg',
                'price' => 450.00,
                'stock_quantity' => 0,
                'reward_points' => 120,
                'is_recommended' => true,
                'description' => "Tony Stark's ultimate armor from Avengers: Endgame. Crafted with Diecast material for a premium, heavy feel. This figure features 16 LED light-up points across the body and includes the Nano Lightning Refocuser.",
                'specifications' => "- Height: 32.5cm\n- Diecast material ratio: ~60%\n- LED lighting integrated into the eyes, chest reactor, and repulsor palms",
                'shipping_returns' => "Pre-order item. A 30% non-refundable deposit is required to secure your order.",
                'status' => 'pre_order'
            ]
        );
    }
}