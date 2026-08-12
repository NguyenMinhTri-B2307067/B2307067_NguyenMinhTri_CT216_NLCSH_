<?php

namespace App\Services;

use App\Models\Order;
use Illuminate\Support\Facades\DB;

class LoyaltyService
{
    public function awardPoints(Order $order): int
    {
        return DB::transaction(function () use ($order) {
            $locked = Order::query()->lockForUpdate()->findOrFail($order->id);
            if ($locked->status !== 'COMPLETED' || $locked->points_awarded) {
                return 0;
            }
            $points = (int) floor(((float) $locked->total) / 10000);
            if ($points > 0) {
                $locked->user()->lockForUpdate()->first()->increment('loyalty_points', $points);
                $locked->user->pointTransactions()->create([
                    'order_id' => $locked->id,
                    'type' => 'EARN',
                    'points' => $points,
                    'description' => 'Points earned from '.$locked->order_code,
                ]);
            }
            $locked->update(['points_awarded' => true]);
            return $points;
        });
    }
}
