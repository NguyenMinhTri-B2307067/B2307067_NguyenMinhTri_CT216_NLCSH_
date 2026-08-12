<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class PaymentWebhookTransaction extends Model
{
    protected $guarded = [];

    protected $casts = [
        'amount' => 'decimal:2',
        'payload' => 'array',
    ];

    public function order()
    {
        return $this->belongsTo(Order::class);
    }
}
