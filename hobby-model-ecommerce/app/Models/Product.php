<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Product extends Model
{
    use HasFactory;

    protected $fillable = [
       'category_id',
        'name',
        'slug', 
        'description',
        'price',
        'image_url',
        'series_name',
        'reward_points',
        'is_recommended',
        'status',
    ];

    public function category()
    {
        return $this->belongsTo(Category::class);
    }
}