<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class MarketingAutomationLog extends Model
{
    protected $guarded = [];
    protected $casts = ['cart_updated_at' => 'datetime', 'sent_at' => 'datetime'];
    public function user() { return $this->belongsTo(User::class); }
    public function cart() { return $this->belongsTo(Cart::class); }
}
