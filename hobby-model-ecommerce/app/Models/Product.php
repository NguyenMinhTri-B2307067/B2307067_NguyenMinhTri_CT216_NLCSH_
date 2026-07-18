<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;

class Product extends Model
{
    use HasFactory;

    protected $fillable = [
       'category_id',
        'brand_id',           
        'scale_id',           
        'material_id',        
        'name',
        'slug',
        'series_name',
        'image_url',
        'price',
        'stock_quantity',     
        'reward_points',
        'is_recommended',
        'description',
        'specifications',     
        'shipping_returns',   
        'status',
    ];

    public function category()
    {
        return $this->belongsTo(Category::class);
    }

    public function brand()
    {
        return $this->belongsTo(Brand::class);
    }

    // 1 Sản phẩm có 1 Tỉ lệ
    public function scale()
    {
        return $this->belongsTo(Scale::class);
    }

    // 1 Sản phẩm làm từ 1 Chất liệu chính
    public function material()
    {
        return $this->belongsTo(Material::class);
    }
}