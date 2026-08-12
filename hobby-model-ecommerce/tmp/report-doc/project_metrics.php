<?php

use Illuminate\Contracts\Console\Kernel;

require __DIR__.'/../../backend/vendor/autoload.php';
$app = require __DIR__.'/../../backend/bootstrap/app.php';
$app->make(Kernel::class)->bootstrap();

$metrics = [
    'users' => App\Models\User::count(),
    'categories' => App\Models\Category::count(),
    'brands' => App\Models\Brand::count(),
    'products' => App\Models\Product::count(),
    'orders' => App\Models\Order::count(),
    'order_items' => App\Models\OrderItem::count(),
    'carts' => App\Models\Cart::count(),
    'all_product_prices' => App\Models\Product::query()->distinct()->pluck('price')->all(),
    'bank_transfer_orders' => App\Models\Order::query()
        ->where('payment_method', 'BANK_TRANSFER')
        ->latest('id')
        ->limit(5)
        ->get(['id', 'user_id', 'order_code', 'total', 'payment_status'])
        ->toArray(),
];

echo json_encode($metrics, JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE).PHP_EOL;
