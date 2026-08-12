<?php

namespace App\Events;

use App\Models\Order;
use Illuminate\Broadcasting\InteractsWithSockets;
use Illuminate\Broadcasting\PrivateChannel;
use Illuminate\Contracts\Broadcasting\ShouldBroadcast;
use Illuminate\Contracts\Events\ShouldDispatchAfterCommit;
use Illuminate\Foundation\Events\Dispatchable;
use Illuminate\Queue\SerializesModels;

class OrderCreated implements ShouldBroadcast, ShouldDispatchAfterCommit
{
    use Dispatchable, InteractsWithSockets, SerializesModels;

    public function __construct(public Order $order) {}

    public function broadcastOn(): array
    {
        return [new PrivateChannel('admins')];
    }

    public function broadcastAs(): string
    {
        return 'order.created';
    }

    public function broadcastWith(): array
    {
        $order = $this->order->loadMissing('user');

        return [
            'id' => $order->id,
            'order_code' => $order->order_code,
            'customer_name' => $order->user?->name,
            'customer_email' => $order->user?->email,
            'total' => (float) $order->total,
            'status' => $order->status,
            'created_at' => $order->created_at?->toIso8601String(),
            'admin_url' => route('admin.orders.show', $order),
        ];
    }
}
