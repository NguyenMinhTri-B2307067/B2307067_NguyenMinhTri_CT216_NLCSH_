<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class OrderItem extends Model
{
    protected $guarded = [];
    public function order() { return $this->belongsTo(Order::class); }
    public function product() { return $this->belongsTo(Product::class); }

    public function getProductNameViAttribute(?string $value): string
    {
        return app()->getLocale() === 'en' ? (($this->attributes['product_name_en'] ?? null) ?: (string) $value) : (string) $value;
    }
}
