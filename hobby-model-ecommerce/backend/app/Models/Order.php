<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Order extends Model
{
    public const STATUSES = ['PENDING', 'CONFIRMED', 'PROCESSING', 'SHIPPING', 'COMPLETED', 'CANCELLED'];

    protected $guarded = [];
    protected $casts = [
        'subtotal' => 'decimal:2', 'shipping_fee' => 'decimal:2', 'discount' => 'decimal:2',
        'total' => 'decimal:2', 'points_awarded' => 'boolean', 'paid_at' => 'datetime',
    ];

    public function user() { return $this->belongsTo(User::class); }
    public function items() { return $this->hasMany(OrderItem::class); }
    public function statusHistory() { return $this->hasMany(OrderStatusHistory::class)->orderBy('created_at'); }
    public function paymentWebhookTransactions() { return $this->hasMany(PaymentWebhookTransaction::class); }
}
