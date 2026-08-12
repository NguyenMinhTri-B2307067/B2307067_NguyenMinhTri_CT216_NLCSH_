<?php

namespace App\Services;

use App\Events\OrderStatusUpdated;
use App\Models\Order;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Validation\ValidationException;

class OrderService
{
    private const TRANSITIONS = [
        'PENDING' => ['CONFIRMED', 'CANCELLED'],
        'CONFIRMED' => ['PROCESSING', 'CANCELLED'],
        'PROCESSING' => ['SHIPPING', 'CANCELLED'],
        'SHIPPING' => ['COMPLETED'],
        'COMPLETED' => [],
        'CANCELLED' => [],
    ];

    public function __construct(private LoyaltyService $loyalty) {}

    public function updateStatus(Order $order, string $newStatus, User $admin): Order
    {
        $updatedOrder = DB::transaction(function () use ($order, $newStatus, $admin) {
            $order = Order::query()->lockForUpdate()->findOrFail($order->id);
            $oldStatus = $order->status;
            if (! in_array($newStatus, self::TRANSITIONS[$oldStatus] ?? [], true)) {
                throw ValidationException::withMessages(['status' => __('messages.admin.invalid_transition')]);
            }
            $order->update(['status' => $newStatus, 'payment_status' => $newStatus === 'COMPLETED' ? 'PAID' : $order->payment_status]);
            $order->statusHistory()->create(['old_status' => $oldStatus, 'new_status' => $newStatus, 'changed_by' => $admin->id]);
            if ($oldStatus !== 'COMPLETED' && $newStatus === 'COMPLETED') {
                $this->loyalty->awardPoints($order->fresh());
            }

            return $order->fresh(['items', 'statusHistory']);
        });

        OrderStatusUpdated::dispatch($updatedOrder);

        return $updatedOrder;
    }

    public function updatePaymentStatus(Order $order, string $paymentStatus): Order
    {
        return DB::transaction(function () use ($order, $paymentStatus) {
            $order = Order::query()->lockForUpdate()->findOrFail($order->id);

            if ($order->payment_method !== 'BANK_TRANSFER') {
                throw ValidationException::withMessages(['payment_status' => __('messages.payment.bank_only')]);
            }

            if ($order->status === 'CANCELLED' && $paymentStatus === 'PAID') {
                throw ValidationException::withMessages(['payment_status' => __('messages.payment.cancelled_order')]);
            }

            $order->update(['payment_status' => $paymentStatus]);

            return $order->fresh(['items', 'statusHistory']);
        });
    }
}
