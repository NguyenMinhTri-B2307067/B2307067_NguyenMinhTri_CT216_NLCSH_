<?php

namespace Tests\Feature;

use App\Events\OrderCreated;
use App\Models\Brand;
use App\Models\Category;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Event;
use Illuminate\Support\Facades\Mail;
use Tests\TestCase;

class VietQrPaymentTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void
    {
        parent::setUp();

        Mail::fake();
        config([
            'services.vietqr.enabled' => true,
            'services.vietqr.image_url' => 'https://img.vietqr.io/image',
            'services.vietqr.bank_id' => '970436',
            'services.vietqr.account_no' => '1234567890',
            'services.vietqr.account_name' => 'NGUYEN VAN A',
            'services.vietqr.template' => 'compact2',
            'services.vietqr.transfer_prefix' => 'ELITEPC',
        ]);
    }

    public function test_bank_transfer_checkout_returns_order_specific_vietqr_payment(): void
    {
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $product = $this->product(1500000, 2);
        $this->actingAs($customer)->postJson('/api/cart/items', [
            'product_id' => $product->id,
            'quantity' => 1,
        ])->assertCreated();

        Event::fake([OrderCreated::class]);
        $response = $this->actingAs($customer)->postJson('/api/checkout', [
            'shipping_name' => 'Minh Tri',
            'shipping_phone' => '0909000000',
            'shipping_email' => 'tri@example.com',
            'shipping_address' => 'Can Tho',
            'payment_method' => 'BANK_TRANSFER',
        ])->assertCreated()
            ->assertJsonPath('payment.provider', 'VietQR')
            ->assertJsonPath('payment.amount', 1500000)
            ->assertJsonPath('payment.account_no', '1234567890')
            ->assertJsonPath('payment.requires_manual_confirmation', true);

        $order = Order::findOrFail($response->json('order.id'));
        $this->assertSame('BANK_TRANSFER', $order->payment_method);
        $this->assertSame('UNPAID', $order->payment_status);

        $qrUrl = $response->json('payment.qr_url');
        $this->assertStringStartsWith('https://img.vietqr.io/image/970436-1234567890-compact2.png?', $qrUrl);
        parse_str((string) parse_url($qrUrl, PHP_URL_QUERY), $query);
        $this->assertSame('1500000', $query['amount']);
        $this->assertStringContainsString($order->order_code, $query['addInfo']);

        $this->actingAs($customer)->getJson('/api/orders/'.$order->id)
            ->assertOk()
            ->assertJsonPath('payment.transfer_content', $response->json('payment.transfer_content'));

        $this->actingAs($customer)->get('/orders/'.$order->id)
            ->assertOk()
            ->assertSee('qr-payment-card', false)
            ->assertSee($response->json('payment.transfer_content'));
    }

    public function test_bank_transfer_is_rejected_until_vietqr_is_configured(): void
    {
        config(['services.vietqr.enabled' => false]);
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $product = $this->product(800000, 1);
        $this->actingAs($customer)->postJson('/api/cart/items', [
            'product_id' => $product->id,
            'quantity' => 1,
        ])->assertCreated();

        $this->postJson('/api/checkout', [
            'shipping_name' => 'Minh Tri',
            'shipping_phone' => '0909000000',
            'shipping_email' => 'tri@example.com',
            'shipping_address' => 'Can Tho',
            'payment_method' => 'BANK_TRANSFER',
        ])->assertUnprocessable()->assertJsonValidationErrors('payment_method');
    }

    public function test_admin_can_confirm_a_bank_transfer_payment(): void
    {
        $admin = User::factory()->create(['role' => 'ADMIN']);
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $order = Order::create([
            'user_id' => $customer->id,
            'order_code' => 'QR-TEST-001',
            'subtotal' => 1500000,
            'shipping_fee' => 0,
            'discount' => 0,
            'total' => 1500000,
            'payment_method' => 'BANK_TRANSFER',
            'payment_status' => 'UNPAID',
            'status' => 'PENDING',
            'shipping_name' => 'A',
            'shipping_phone' => '0909000000',
            'shipping_email' => 'a@example.com',
            'shipping_address' => 'Can Tho',
        ]);

        $this->actingAs($admin)->patch('/admin/orders/'.$order->id.'/payment', [
            'payment_status' => 'PAID',
        ])->assertRedirect()->assertSessionHas('success');

        $this->assertSame('PAID', $order->fresh()->payment_status);
    }

    private function product(int $price, int $stock): Product
    {
        $category = Category::create(['name' => 'CPU', 'name_vi' => 'CPU', 'slug' => 'cpu', 'status' => 'ACTIVE']);
        $brand = Brand::create(['name' => 'AMD', 'slug' => 'amd', 'status' => 'ACTIVE']);

        return Product::create([
            'category_id' => $category->id,
            'brand_id' => $brand->id,
            'name' => 'AMD Ryzen',
            'name_vi' => 'AMD Ryzen',
            'name_en' => 'AMD Ryzen',
            'slug' => 'amd-ryzen-payment-test',
            'sku' => 'CPU-PAY-1',
            'component_type' => 'cpu',
            'image_url' => 'https://example.com/cpu.jpg',
            'price' => $price,
            'stock_quantity' => $stock,
            'description' => 'PC component',
            'status' => 'available',
            'catalog_status' => 'ACTIVE',
        ]);
    }
}
