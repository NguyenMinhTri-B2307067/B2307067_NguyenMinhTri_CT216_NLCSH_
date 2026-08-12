<?php

namespace Database\Seeders;

use App\Models\Brand;
use App\Models\Cart;
use App\Models\Category;
use App\Models\MarketingAutomationLog;
use App\Models\Order;
use App\Models\PointTransaction;
use App\Models\Product;
use App\Models\Tag;
use App\Models\User;
use Illuminate\Database\Seeder;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Str;

class HomeDataSeeder extends Seeder
{
    public function run(): void
    {
        Category::query()->update(['status' => 'INACTIVE']);
        Product::query()->update(['catalog_status' => 'INACTIVE']);

        $categoryData = [
            ['CPU', 'Processors', 'cpu'], ['Mainboard', 'Motherboards', 'motherboard'],
            ['RAM', 'Memory', 'ram'], ['Card đồ họa', 'Graphics Cards', 'gpu'],
            ['Ổ cứng', 'Storage', 'storage'], ['Nguồn máy tính', 'Power Supplies', 'psu'],
            ['Vỏ case', 'PC Cases', 'case'], ['Tản nhiệt', 'CPU Coolers', 'cooler'],
        ];
        $categoryImages = [
            'cpu' => 'https://images.unsplash.com/photo-1591799264318-7e6ef8ddb7ea?auto=format&fit=crop&w=900&q=80',
            'motherboard' => 'https://images.unsplash.com/photo-1555617981-dac3880eac6e?auto=format&fit=crop&w=900&q=80',
            'ram' => 'https://images.unsplash.com/photo-1562976540-1502c2145186?auto=format&fit=crop&w=900&q=80',
            'gpu' => 'https://images.unsplash.com/photo-1591488320449-011701bb6704?auto=format&fit=crop&w=900&q=80',
            'storage' => 'https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=900&q=80',
            'psu' => 'https://images.unsplash.com/photo-1587202372775-e229f172b9d7?auto=format&fit=crop&w=900&q=80',
            'case' => 'https://images.unsplash.com/photo-1593640408182-31c70c8268f5?auto=format&fit=crop&w=900&q=80',
            'cooler' => 'https://images.unsplash.com/photo-1587202372616-b43abea06c2a?auto=format&fit=crop&w=900&q=80',
        ];
        $categories = collect($categoryData)->mapWithKeys(function (array $data) use ($categoryImages) {
            [$vi, $en, $slug] = $data;

            return [$slug => Category::updateOrCreate(['slug' => $slug], [
                'name' => $vi, 'name_vi' => $vi, 'name_en' => $en,
                'description_vi' => "Linh kiện {$vi} chính hãng, đầy đủ thông số kỹ thuật.",
                'description_en' => "Authentic {$en} with complete technical specifications.",
                'image_url' => $categoryImages[$slug], 'status' => 'ACTIVE',
            ])];
        });

        $brandNames = ['AMD', 'Intel', 'ASUS', 'MSI', 'Gigabyte', 'Kingston', 'Corsair', 'G.Skill', 'NVIDIA', 'Sapphire', 'Samsung', 'Western Digital', 'Crucial', 'Cooler Master', 'Seasonic', 'NZXT', 'Thermalright', 'DeepCool', 'Noctua'];
        $brands = collect($brandNames)->mapWithKeys(fn (string $name) => [Str::slug($name) => Brand::updateOrCreate(
            ['slug' => Str::slug($name)],
            ['name' => $name, 'description' => 'PC hardware manufacturer', 'status' => 'ACTIVE']
        )]);
        $tags = collect(['gaming', 'creator', 'performance', 'value', 'rgb', 'quiet', 'compact', 'premium'])
            ->mapWithKeys(fn (string $name) => [$name => Tag::firstOrCreate(['slug' => $name], ['name' => $name])]);

        $catalog = [
            ['PC-CPU-001', 'AMD Ryzen 5 7600', 'AMD Ryzen 5 7600', 'cpu', 'amd', 5390000, ['socket' => 'AM5', 'memory_type' => 'DDR5', 'tdp_wattage' => 65, 'technical_specs' => ['cores' => 6, 'threads' => 12, 'boost_clock' => '5.1 GHz'], 'tags' => ['gaming', 'value']]],
            ['PC-CPU-002', 'AMD Ryzen 7 7800X3D', 'AMD Ryzen 7 7800X3D', 'cpu', 'amd', 10990000, ['socket' => 'AM5', 'memory_type' => 'DDR5', 'tdp_wattage' => 120, 'technical_specs' => ['cores' => 8, 'threads' => 16, 'boost_clock' => '5.0 GHz', 'cache' => '104 MB'], 'tags' => ['gaming', 'premium']]],
            ['PC-CPU-003', 'Intel Core i5-14600K', 'Intel Core i5-14600K', 'cpu', 'intel', 7890000, ['socket' => 'LGA1700', 'memory_type' => 'DDR5', 'tdp_wattage' => 125, 'technical_specs' => ['cores' => 14, 'threads' => 20, 'boost_clock' => '5.3 GHz'], 'tags' => ['gaming', 'creator']]],

            ['PC-MB-001', 'ASUS TUF Gaming B650-PLUS WiFi', 'ASUS TUF Gaming B650-PLUS WiFi', 'motherboard', 'asus', 5290000, ['socket' => 'AM5', 'memory_type' => 'DDR5', 'form_factor' => 'ATX', 'technical_specs' => ['chipset' => 'AMD B650', 'memory_slots' => 4, 'wifi' => 'Wi-Fi 6'], 'tags' => ['gaming', 'performance']]],
            ['PC-MB-002', 'MSI MAG B650M Mortar WiFi', 'MSI MAG B650M Mortar WiFi', 'motherboard', 'msi', 4890000, ['socket' => 'AM5', 'memory_type' => 'DDR5', 'form_factor' => 'Micro-ATX', 'technical_specs' => ['chipset' => 'AMD B650', 'memory_slots' => 4, 'wifi' => 'Wi-Fi 6E'], 'tags' => ['compact', 'gaming']]],
            ['PC-MB-003', 'Gigabyte B760 Gaming X AX', 'Gigabyte B760 Gaming X AX', 'motherboard', 'gigabyte', 4590000, ['socket' => 'LGA1700', 'memory_type' => 'DDR5', 'form_factor' => 'ATX', 'technical_specs' => ['chipset' => 'Intel B760', 'memory_slots' => 4, 'wifi' => 'Wi-Fi 6E'], 'tags' => ['gaming', 'value']]],

            ['PC-RAM-001', 'Kingston Fury Beast 32GB DDR5-6000', 'Kingston Fury Beast 32GB DDR5-6000', 'ram', 'kingston', 2890000, ['memory_type' => 'DDR5', 'technical_specs' => ['capacity' => '32 GB (2x16 GB)', 'speed' => '6000 MT/s', 'latency' => 'CL36'], 'tags' => ['gaming', 'value']]],
            ['PC-RAM-002', 'Corsair Vengeance RGB 32GB DDR5-6000', 'Corsair Vengeance RGB 32GB DDR5-6000', 'ram', 'corsair', 3390000, ['memory_type' => 'DDR5', 'technical_specs' => ['capacity' => '32 GB (2x16 GB)', 'speed' => '6000 MT/s', 'latency' => 'CL36'], 'tags' => ['rgb', 'performance']]],
            ['PC-RAM-003', 'G.Skill Ripjaws V 32GB DDR4-3600', 'G.Skill Ripjaws V 32GB DDR4-3600', 'ram', 'gskill', 1890000, ['memory_type' => 'DDR4', 'technical_specs' => ['capacity' => '32 GB (2x16 GB)', 'speed' => '3600 MT/s', 'latency' => 'CL18'], 'tags' => ['value']]],

            ['PC-GPU-001', 'NVIDIA GeForce RTX 4060 8GB', 'NVIDIA GeForce RTX 4060 8GB', 'gpu', 'nvidia', 8290000, ['tdp_wattage' => 115, 'recommended_psu_wattage' => 550, 'length_mm' => 227, 'technical_specs' => ['vram' => '8 GB GDDR6', 'output' => 'HDMI 2.1, DisplayPort 1.4a'], 'tags' => ['gaming', 'value']]],
            ['PC-GPU-002', 'ASUS Dual GeForce RTX 4070 SUPER 12GB', 'ASUS Dual GeForce RTX 4070 SUPER 12GB', 'gpu', 'asus', 17990000, ['tdp_wattage' => 220, 'recommended_psu_wattage' => 650, 'length_mm' => 267, 'technical_specs' => ['vram' => '12 GB GDDR6X', 'slots' => '2.56-slot'], 'tags' => ['gaming', 'performance']]],
            ['PC-GPU-003', 'Sapphire Pulse Radeon RX 7800 XT 16GB', 'Sapphire Pulse Radeon RX 7800 XT 16GB', 'gpu', 'sapphire', 14990000, ['tdp_wattage' => 263, 'recommended_psu_wattage' => 700, 'length_mm' => 280, 'technical_specs' => ['vram' => '16 GB GDDR6', 'slots' => '2.5-slot'], 'tags' => ['gaming', 'creator']]],

            ['PC-SSD-001', 'Samsung 990 EVO Plus 1TB NVMe', 'Samsung 990 EVO Plus 1TB NVMe', 'storage', 'samsung', 2390000, ['technical_specs' => ['capacity' => '1 TB', 'interface' => 'PCIe 4.0 x4 NVMe', 'read_speed' => '7,150 MB/s'], 'tags' => ['performance']]],
            ['PC-SSD-002', 'WD Black SN770 1TB NVMe', 'WD Black SN770 1TB NVMe', 'storage', 'western-digital', 1990000, ['technical_specs' => ['capacity' => '1 TB', 'interface' => 'PCIe 4.0 x4 NVMe', 'read_speed' => '5,150 MB/s'], 'tags' => ['gaming', 'value']]],
            ['PC-SSD-003', 'Crucial P3 Plus 2TB NVMe', 'Crucial P3 Plus 2TB NVMe', 'storage', 'crucial', 3190000, ['technical_specs' => ['capacity' => '2 TB', 'interface' => 'PCIe 4.0 x4 NVMe', 'read_speed' => '5,000 MB/s'], 'tags' => ['creator', 'value']]],

            ['PC-PSU-001', 'Cooler Master MWE Gold 650 V2', 'Cooler Master MWE Gold 650 V2', 'psu', 'cooler-master', 1990000, ['wattage' => 650, 'technical_specs' => ['efficiency' => '80 Plus Gold', 'modular' => 'Full modular'], 'tags' => ['value']]],
            ['PC-PSU-002', 'Corsair RM750e 750W ATX 3.0', 'Corsair RM750e 750W ATX 3.0', 'psu', 'corsair', 2890000, ['wattage' => 750, 'technical_specs' => ['efficiency' => '80 Plus Gold', 'standard' => 'ATX 3.0', 'modular' => 'Full modular'], 'tags' => ['quiet', 'performance']]],
            ['PC-PSU-003', 'Seasonic Focus GX-850 ATX 3.0', 'Seasonic Focus GX-850 ATX 3.0', 'psu', 'seasonic', 3790000, ['wattage' => 850, 'technical_specs' => ['efficiency' => '80 Plus Gold', 'standard' => 'ATX 3.0', 'modular' => 'Full modular'], 'tags' => ['premium', 'quiet']]],

            ['PC-CASE-001', 'NZXT H5 Flow', 'NZXT H5 Flow', 'case', 'nzxt', 2290000, ['form_factor' => 'ATX', 'max_gpu_length_mm' => 365, 'technical_specs' => ['supported_form_factors' => ['ATX', 'Micro-ATX'], 'included_fans' => 2], 'tags' => ['gaming']]],
            ['PC-CASE-002', 'Corsair 4000D Airflow', 'Corsair 4000D Airflow', 'case', 'corsair', 2490000, ['form_factor' => 'ATX', 'max_gpu_length_mm' => 360, 'technical_specs' => ['supported_form_factors' => ['ATX', 'Micro-ATX'], 'included_fans' => 2], 'tags' => ['performance']]],
            ['PC-CASE-003', 'Cooler Master MasterBox NR400', 'Cooler Master MasterBox NR400', 'case', 'cooler-master', 1690000, ['form_factor' => 'Micro-ATX', 'max_gpu_length_mm' => 346, 'technical_specs' => ['supported_form_factors' => ['Micro-ATX'], 'included_fans' => 2], 'tags' => ['compact', 'value']]],

            ['PC-COOL-001', 'Thermalright Peerless Assassin 120 SE', 'Thermalright Peerless Assassin 120 SE', 'cooler', 'thermalright', 1090000, ['technical_specs' => ['supported_sockets' => ['AM5', 'AM4', 'LGA1700'], 'height' => '155 mm', 'fans' => 2], 'tags' => ['performance', 'value']]],
            ['PC-COOL-002', 'DeepCool AK400 Digital', 'DeepCool AK400 Digital', 'cooler', 'deepcool', 1190000, ['technical_specs' => ['supported_sockets' => ['AM5', 'AM4', 'LGA1700'], 'height' => '156 mm', 'display' => 'Temperature LED'], 'tags' => ['quiet']]],
            ['PC-COOL-003', 'Noctua NH-U12S redux', 'Noctua NH-U12S redux', 'cooler', 'noctua', 1590000, ['technical_specs' => ['supported_sockets' => ['AM5', 'AM4', 'LGA1700'], 'height' => '158 mm', 'fans' => 1], 'tags' => ['quiet', 'premium']]],
        ];

        $seededProducts = collect();
        foreach ($catalog as $index => [$sku, $vi, $en, $type, $brandSlug, $price, $specs]) {
            $price = 2000;
            $productTags = $specs['tags'] ?? [];
            unset($specs['tags']);
            $product = Product::updateOrCreate(['sku' => $sku], [
                'category_id' => $categories[$type]->id, 'brand_id' => $brands[$brandSlug]->id,
                'name' => $en, 'name_vi' => $vi, 'name_en' => $en, 'slug' => Str::slug($en),
                'series_name' => $brands[$brandSlug]->name, 'image_url' => $categoryImages[$type],
                'price' => $price, 'sale_price' => null,
                'stock_quantity' => 5 + ($index % 15), 'reward_points' => (int) floor($price / 10000),
                'is_recommended' => in_array($index, [1, 3, 7, 10, 16, 19], true),
                'short_description_vi' => "Linh kiện {$vi} chính hãng, bảo hành đầy đủ.",
                'short_description_en' => "Authentic {$en} with official warranty.",
                'description' => "Authentic PC component: {$en}.",
                'description_vi' => "{$vi} là lựa chọn đáng tin cậy cho cấu hình PC hiện đại. Sản phẩm có thông số minh bạch, được kiểm tra trước khi đóng gói và hỗ trợ bảo hành chính hãng.",
                'description_en' => "{$en} is a reliable choice for a modern PC build, with clear specifications, pre-shipping inspection, and official warranty support.",
                'component_type' => $type, 'warranty_months' => 36,
                'specifications' => 'Authentic PC component', 'shipping_returns' => 'Secure packaging · Official warranty',
                'status' => 'available', 'catalog_status' => 'ACTIVE', ...$specs,
            ]);
            $product->tags()->sync(collect($productTags)->map(fn (string $tag) => $tags[$tag]->id));
            $product->images()->updateOrCreate(['sort_order' => 0], ['image_url' => $product->image_url, 'is_primary' => true]);
            $seededProducts->push($product);
        }

        $admin = User::updateOrCreate(['email' => 'admin@example.com'], ['name' => 'Nguyễn Minh Trí', 'phone' => '0900000001', 'password' => Hash::make('Admin@123'), 'role' => 'ADMIN', 'preferred_language' => 'vi', 'address' => 'Cần Thơ']);
        $customers = collect(range(1, 12))->map(fn (int $number) => User::updateOrCreate(
            ['email' => $number === 1 ? 'customer@example.com' : "customer{$number}@example.com"],
            ['name' => $number === 1 ? 'Trần Gia Huy' : "Khách hàng {$number}", 'phone' => '0912'.str_pad((string) $number, 6, '0', STR_PAD_LEFT), 'password' => Hash::make('Customer@123'), 'role' => 'CUSTOMER', 'preferred_language' => $number % 3 === 0 ? 'en' : 'vi', 'address' => 'Quận Ninh Kiều, Cần Thơ']
        ));

        $products = $seededProducts->values();
        foreach (range(1, 24) as $index) {
            $customer = $customers[($index - 1) % $customers->count()];
            $status = $index <= 9 ? 'COMPLETED' : ['PENDING', 'CONFIRMED', 'PROCESSING', 'SHIPPING', 'CANCELLED'][$index % 5];
            $product = $products[($index * 3) % $products->count()];
            $quantity = 1 + ($index % 2);
            $subtotal = $product->current_price * $quantity;
            $total = $subtotal + ($subtotal >= 1000000 ? 0 : 30000);
            $order = Order::updateOrCreate(['order_code' => 'DEMO-'.str_pad((string) $index, 4, '0', STR_PAD_LEFT)], [
                'user_id' => $customer->id, 'subtotal' => $subtotal, 'shipping_fee' => $total - $subtotal, 'discount' => 0, 'total' => $total,
                'payment_method' => 'COD', 'payment_status' => $status === 'COMPLETED' ? 'PAID' : 'UNPAID', 'status' => $status,
                'points_awarded' => $status === 'COMPLETED', 'shipping_name' => $customer->name, 'shipping_phone' => $customer->phone,
                'shipping_email' => $customer->email, 'shipping_address' => $customer->address, 'created_at' => now()->subDays(110 - ($index * 4)),
            ]);
            $order->items()->delete();
            $order->items()->create(['product_id' => $product->id, 'product_name_vi' => $product->name_vi, 'product_name_en' => $product->name_en, 'sku' => $product->sku, 'unit_price' => $product->current_price, 'quantity' => $quantity, 'line_total' => $subtotal]);
            $order->statusHistory()->firstOrCreate(['new_status' => $status], ['old_status' => $status === 'PENDING' ? null : 'PENDING', 'changed_by' => $admin->id, 'created_at' => $order->created_at]);
            if ($status === 'COMPLETED') {
                $points = (int) floor($total / 10000);
                PointTransaction::updateOrCreate(
                    ['order_id' => $order->id],
                    ['user_id' => $customer->id, 'type' => 'EARN', 'points' => $points, 'description' => 'Points earned from '.$order->order_code]
                );
            }
        }
        foreach ($customers as $customer) {
            $customer->update(['loyalty_points' => $customer->pointTransactions()->sum('points')]);
        }

        foreach ($customers->take(2) as $offset => $customer) {
            $cart = Cart::firstOrCreate(['user_id' => $customer->id]);
            $product = $products[20 + $offset];
            $cart->items()->updateOrCreate(['product_id' => $product->id], ['quantity' => 1]);
            $cart->update(['updated_at' => now()->subHours(30 + $offset)]);
            if ($offset === 0) {
                MarketingAutomationLog::firstOrCreate(['cart_id' => $cart->id, 'cart_updated_at' => now()->subDays(5)], ['automation_type' => 'ABANDONED_CART', 'user_id' => $customer->id, 'recipient_email' => $customer->email, 'language' => $customer->preferred_language, 'status' => 'SUCCESS', 'sent_at' => now()->subDays(4)]);
            }
        }
    }
}
