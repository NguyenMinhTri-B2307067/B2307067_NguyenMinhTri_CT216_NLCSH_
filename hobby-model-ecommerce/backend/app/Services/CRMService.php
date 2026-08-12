<?php

namespace App\Services;

use App\Models\User;

class CRMService
{
    public function customer360(User $customer): array
    {
        $completed = $customer->orders()->where('status', 'COMPLETED')->with('items.product.category', 'items.product.brand')->get();
        $allOrders = $customer->orders()->latest()->with('items')->get();
        $spending = (float) $completed->sum('total');
        $lastOrder = $completed->sortByDesc('created_at')->first();
        $recency = $lastOrder ? (int) $lastOrder->created_at->startOfDay()->diffInDays(now()->startOfDay()) : null;
        $categoryCounts = [];
        $brandCounts = [];
        foreach ($completed as $order) {
            foreach ($order->items as $item) {
                $category = $item->product?->category?->localized_name;
                $brand = $item->product?->brand?->name;
                if ($category) $categoryCounts[$category] = ($categoryCounts[$category] ?? 0) + $item->quantity;
                if ($brand) $brandCounts[$brand] = ($brandCounts[$brand] ?? 0) + $item->quantity;
            }
        }
        arsort($categoryCounts);
        arsort($brandCounts);
        $count = $completed->count();

        return [
            'total_spending' => $spending,
            'completed_orders' => $count,
            'total_orders' => $allOrders->count(),
            'average_order_value' => $count ? $spending / $count : 0,
            'last_order_date' => $lastOrder?->created_at,
            'loyalty_points' => $customer->loyalty_points,
            'favorite_category' => array_key_first($categoryCounts),
            'favorite_brand' => array_key_first($brandCounts),
            'recency' => $recency,
            'frequency' => $count,
            'monetary' => $spending,
            'segment' => $this->segment($count, $spending, $recency),
            'orders' => $allOrders,
            'points' => $customer->pointTransactions()->latest()->get(),
        ];
    }

    public function segment(int $completedOrders, float $spending, ?int $recency): string
    {
        if ($recency !== null && $recency > 90) return 'INACTIVE';
        if ($spending >= (float) config('shop.high_value_threshold', 20000000)) return 'HIGH_VALUE';
        if ($completedOrders >= 5) return 'LOYAL';
        if ($completedOrders >= 2) return 'ACTIVE';
        return 'NEW';
    }
}
