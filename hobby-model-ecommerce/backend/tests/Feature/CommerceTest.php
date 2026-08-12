<?php

namespace Tests\Feature;

use App\Events\OrderCreated;
use App\Events\OrderStatusUpdated;
use App\Models\Brand;
use App\Models\Category;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use App\Services\LoyaltyService;
use App\Services\OrderService;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Event;
use Illuminate\Support\Facades\Mail;
use Illuminate\Validation\ValidationException;
use Tests\TestCase;

class CommerceTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void
    {
        parent::setUp();
        Mail::fake();
    }

    public function test_cart_checkout_uses_database_prices_decrements_stock_and_enforces_ownership(): void
    {
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $other = User::factory()->create(['role' => 'CUSTOMER']);
        $product = $this->product(1250000, 3);
        $this->actingAs($customer)->postJson('/api/cart/items', ['product_id' => $product->id, 'quantity' => 2])->assertCreated();
        Event::fake([OrderCreated::class]);
        $response = $this->postJson('/api/checkout', ['shipping_name' => 'Minh Tri', 'shipping_phone' => '0909000000', 'shipping_email' => 'tri@example.com', 'shipping_address' => 'Can Tho', 'payment_method' => 'COD'])->assertCreated();
        $orderId = $response->json('order.id');
        $this->assertDatabaseHas('orders', ['id' => $orderId, 'subtotal' => 2500000, 'status' => 'PENDING']);
        $this->assertSame(1, $product->fresh()->stock_quantity);
        Event::assertDispatched(OrderCreated::class, fn (OrderCreated $event) => $event->order->id === $orderId);
        $this->actingAs($other)->getJson('/api/orders/'.$orderId)->assertForbidden();
    }

    public function test_order_workflow_awards_points_once_and_rejects_invalid_transition(): void
    {
        $admin = User::factory()->create(['role' => 'ADMIN']);
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $order = Order::create(['user_id' => $customer->id, 'order_code' => 'TEST-001', 'subtotal' => 1250000, 'shipping_fee' => 0, 'discount' => 0, 'total' => 1250000, 'payment_method' => 'COD', 'payment_status' => 'UNPAID', 'status' => 'PENDING', 'shipping_name' => 'A', 'shipping_phone' => '1', 'shipping_email' => 'a@example.com', 'shipping_address' => 'Can Tho']);
        Event::fake([OrderStatusUpdated::class]);
        $service = app(OrderService::class);
        foreach (['CONFIRMED', 'PROCESSING', 'SHIPPING', 'COMPLETED'] as $status) {
            $order = $service->updateStatus($order, $status, $admin);
        }
        Event::assertDispatchedTimes(OrderStatusUpdated::class, 4);
        $this->assertSame(125, $customer->fresh()->loyalty_points);
        $this->assertDatabaseCount('point_transactions', 1);
        $this->assertSame(0, app(LoyaltyService::class)->awardPoints($order));
        $this->expectException(ValidationException::class);
        $service->updateStatus($order, 'PENDING', $admin);
    }

    private function product(int $price, int $stock): Product
    {
        $category = Category::create(['name' => 'Anime', 'name_vi' => 'Anime', 'slug' => 'anime', 'status' => 'ACTIVE']);
        $brand = Brand::create(['name' => 'Bandai', 'slug' => 'bandai', 'status' => 'ACTIVE']);

        return Product::create(['category_id' => $category->id, 'brand_id' => $brand->id, 'name' => 'Figure', 'name_vi' => 'Mô hình', 'name_en' => 'Figure', 'slug' => 'figure', 'sku' => 'FIG-1', 'image_url' => 'https://example.com/figure.jpg', 'price' => $price, 'stock_quantity' => $stock, 'description' => 'Figure', 'status' => 'available', 'catalog_status' => 'ACTIVE']);
    }
}
