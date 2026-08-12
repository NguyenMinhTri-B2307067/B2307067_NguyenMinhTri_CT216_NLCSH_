<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class PointTransaction extends Model
{
    protected $guarded = [];
    public function order() { return $this->belongsTo(Order::class); }

    public function getDescriptionAttribute(?string $value): string
    {
        if (($this->attributes['type'] ?? null) === 'EARN' && $this->order_id) {
            return __('messages.profile.points_from', ['order' => $this->order?->order_code]);
        }
        return (string) $value;
    }
}
