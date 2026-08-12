<?php

namespace App\Events;

use App\Models\Order;
use Illuminate\Broadcasting\InteractsWithSockets;
use Illuminate\Broadcasting\PrivateChannel;
use Illuminate\Contracts\Broadcasting\ShouldBroadcast;
use Illuminate\Contracts\Events\ShouldDispatchAfterCommit;
use Illuminate\Foundation\Events\Dispatchable;
use Illuminate\Queue\SerializesModels;

class OrderPaymentUpdated implements ShouldBroadcast, ShouldDispatchAfterCommit
{
    use Dispatchable, InteractsWithSockets, SerializesModels;

    public function __construct(public Order $order) {}

    public function broadcastOn(): array
    {
        return [
            new PrivateChannel("orders.{$this->order->id}"),
            new PrivateChannel('admins'),
        ];
    }

    public function broadcastAs(): string
    {
        return 'order.payment.updated';
    }

    public function broadcastWith(): array
    {
        return [
            'id' => $this->order->id,
            'order_code' => $this->order->order_code,
            'payment_status' => $this->order->payment_status,
            'paid_at' => $this->order->paid_at?->toIso8601String(),
            'admin_url' => route('admin.orders.show', $this->order),
        ];
    }
}
