<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;

class Category extends Model
{
    protected $guarded = []; 

    public function getLocalizedNameAttribute(): string
    {
        return (string) ((app()->getLocale() === 'en' ? $this->name_en : $this->name_vi) ?: $this->name_vi ?: $this->name);
    }

    public function products(): HasMany
    {
        return $this->hasMany(Product::class);
    }
}
