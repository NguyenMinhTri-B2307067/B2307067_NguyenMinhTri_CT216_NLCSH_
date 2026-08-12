<?php

use App\Models\Brand;
use App\Models\Cart;
use App\Models\Category;
use App\Models\MarketingAutomationLog;
use App\Models\Order;
use App\Models\OrderItem;
use App\Models\PointTransaction;
use App\Models\Product;
use App\Models\ProductView;
use App\Models\User;
use Illuminate\Contracts\Console\Kernel;

require __DIR__.'/../../backend/vendor/autoload.php';

$app = require __DIR__.'/../../backend/bootstrap/app.php';
$app->make(Kernel::class)->bootstrap();

$counts = [
    'users' => User::count(),
    'products' => Product::count(),
    'active_products' => Product::where('catalog_status', 'ACTIVE')->count(),
    'categories' => Category::count(),
    'brands' => Brand::count(),
    'orders' => Order::count(),
    'order_items' => OrderItem::count(),
    'carts' => Cart::count(),
    'point_transactions' => PointTransaction::count(),
    'automation_logs' => MarketingAutomationLog::count(),
    'product_views' => ProductView::count(),
];

echo json_encode($counts, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;

