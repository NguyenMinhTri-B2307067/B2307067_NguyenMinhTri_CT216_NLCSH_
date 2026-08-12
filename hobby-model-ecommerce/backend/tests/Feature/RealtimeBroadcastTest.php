<?php

namespace Tests\Feature;

use App\Events\OrderCreated;
use App\Events\OrderStatusUpdated;
use App\Models\Order;
use App\Models\User;
use Illuminate\Broadcasting\PrivateChannel;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Broadcast;
use Tests\TestCase;

class RealtimeBroadcastTest extends TestCase
{
    use RefreshDatabase;

    public function test_order_channel_is_private_to_owner_and_admin(): void
    {
        Broadcast::setDefaultDriver('reverb');
        Broadcast::forgetDrivers();
        require base_path('routes/channels.php');

        $owner = User::factory()->create(['role' => 'CUSTOMER']);
        $stranger = User::factory()->create(['role' => 'CUSTOMER']);
        $admin = User::factory()->create(['role' => 'ADMIN']);
        $order = $this->orderFor($owner);
        $payload = ['channel_name' => "private-orders.{$order->id}", 'socket_id' => '1234.5678'];

        $this->actingAs($owner)->postJson('/broadcasting/auth', $payload)->assertOk();
        $this->actingAs($admin)->postJson('/broadcasting/auth', $payload)->assertOk();
        $this->actingAs($stranger)->postJson('/broadcasting/auth', $payload)->assertForbidden();

        $adminPayload = ['channel_name' => 'private-admins', 'socket_id' => '1234.5678'];
        $this->actingAs($admin)->postJson('/broadcasting/auth', $adminPayload)->assertOk();
        $this->actingAs($owner)->postJson('/broadcasting/auth', $adminPayload)->assertForbidden();
    }

    public function test_broadcast_events_expose_only_the_required_realtime_payload(): void
    {
        $customer = User::factory()->create(['role' => 'CUSTOMER']);
        $order = $this->orderFor($customer);

        $created = new OrderCreated($order);
        $this->assertSame('order.created', $created->broadcastAs());
        $this->assertEquals([new PrivateChannel('admins')], $created->broadcastOn());
        $this->assertSame($order->order_code, $created->broadcastWith()['order_code']);

        $updated = new OrderStatusUpdated($order);
        $this->assertSame('order.status.updated', $updated->broadcastAs());
        $this->assertCount(2, $updated->broadcastOn());
        $this->assertSame($order->status, $updated->broadcastWith()['status']);
        $this->assertArrayNotHasKey('shipping_address', $updated->broadcastWith());
    }

    private function orderFor(User $user): Order
    {
        return Order::create([
            'user_id' => $user->id,
            'order_code' => 'REALTIME-'.$user->id,
            'subtotal' => 1250000,
            'shipping_fee' => 0,
            'discount' => 0,
            'total' => 1250000,
            'payment_method' => 'COD',
            'payment_status' => 'UNPAID',
            'status' => 'PENDING',
            'shipping_name' => $user->name,
            'shipping_phone' => '0909000000',
            'shipping_email' => $user->email,
            'shipping_address' => 'Can Tho',
        ]);
    }
}
