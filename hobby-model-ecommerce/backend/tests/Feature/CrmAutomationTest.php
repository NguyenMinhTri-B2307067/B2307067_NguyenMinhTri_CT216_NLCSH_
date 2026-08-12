<?php

namespace Tests\Feature;

use App\Models\Brand;
use App\Models\Cart;
use App\Models\Category;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use App\Services\CRMService;
use App\Services\MarketingAutomationService;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Mail;
use Tests\TestCase;

class CrmAutomationTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void { parent::setUp(); Mail::fake(); }

    public function test_customer_360_calculates_spending_aov_rfm_and_segment(): void
    {
        $customer = User::factory()->create(['role' => 'CUSTOMER', 'loyalty_points' => 450]);
        foreach ([3000000, 5000000] as $index => $total) {
            Order::create(['user_id' => $customer->id, 'order_code' => 'CRM-'.$index, 'subtotal' => $total, 'shipping_fee' => 0, 'discount' => 0, 'total' => $total, 'payment_method' => 'COD', 'payment_status' => 'PAID', 'status' => 'COMPLETED', 'points_awarded' => true, 'shipping_name' => 'A', 'shipping_phone' => '1', 'shipping_email' => 'a@example.com', 'shipping_address' => 'Can Tho', 'created_at' => now()->subDays(10 - $index)]);
        }
        $metrics = app(CRMService::class)->customer360($customer);
        $this->assertSame(8000000.0, $metrics['total_spending']);
        $this->assertSame(4000000.0, $metrics['average_order_value']);
        $this->assertSame(2, $metrics['frequency']);
        $this->assertSame('ACTIVE', $metrics['segment']);
    }

    public function test_abandoned_cart_detection_antispam_and_language_logging(): void
    {
        $user = User::factory()->create(['role' => 'CUSTOMER', 'preferred_language' => 'en']);
        $category = Category::create(['name' => 'Anime', 'name_vi' => 'Anime', 'slug' => 'anime', 'status' => 'ACTIVE']);
        $brand = Brand::create(['name' => 'Bandai', 'slug' => 'bandai', 'status' => 'ACTIVE']);
        $product = Product::create(['category_id' => $category->id, 'brand_id' => $brand->id, 'name' => 'Figure', 'name_vi' => 'Mô hình', 'name_en' => 'Figure', 'slug' => 'figure', 'sku' => 'AUTO-1', 'image_url' => 'https://example.com/a.jpg', 'price' => 1000000, 'stock_quantity' => 5, 'description' => 'Figure', 'status' => 'available', 'catalog_status' => 'ACTIVE']);
        $cart = Cart::create(['user_id' => $user->id]);
        $cart->items()->create(['product_id' => $product->id, 'quantity' => 1]);
        $cart->update(['updated_at' => now()->subHours(25)]);
        $service = app(MarketingAutomationService::class);
        $this->assertSame(['success' => 1, 'failed' => 0, 'skipped' => 0], $service->runAbandonedCart());
        $this->assertDatabaseHas('marketing_automation_logs', ['cart_id' => $cart->id, 'status' => 'SUCCESS', 'language' => 'en']);
        $this->assertSame(['success' => 0, 'failed' => 0, 'skipped' => 1], $service->runAbandonedCart());
        $cart->update(['updated_at' => now()->subHours(25)->addMinute()]);
        $this->assertSame(1, $service->runAbandonedCart()['success']);
    }
}
