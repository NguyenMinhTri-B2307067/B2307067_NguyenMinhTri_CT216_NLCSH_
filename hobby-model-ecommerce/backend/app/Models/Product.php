<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\SoftDeletes;

class Product extends Model
{
    use HasFactory, SoftDeletes;

    protected $fillable = [
        'category_id',
        'brand_id',
        'scale_id',
        'material_id',
        'name',
        'name_vi',
        'name_en',
        'slug',
        'sku',
        'series_name',
        'character_name',
        'image_url',
        'price',
        'sale_price',
        'stock_quantity',
        'reward_points',
        'is_recommended',
        'description',
        'short_description_vi',
        'short_description_en',
        'description_vi',
        'description_en',
        'specifications',
        'shipping_returns',
        'status',
        'catalog_status',
        'component_type',
        'socket',
        'memory_type',
        'form_factor',
        'wattage',
        'recommended_psu_wattage',
        'tdp_wattage',
        'length_mm',
        'max_gpu_length_mm',
        'warranty_months',
        'technical_specs',
    ];

    protected function casts(): array
    {
        return [
            'technical_specs' => 'array',
            'is_recommended' => 'boolean',
            'price' => 'decimal:2',
            'sale_price' => 'decimal:2',
            'wattage' => 'integer',
            'recommended_psu_wattage' => 'integer',
            'tdp_wattage' => 'integer',
            'length_mm' => 'integer',
            'max_gpu_length_mm' => 'integer',
            'warranty_months' => 'integer',
        ];
    }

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

    public function images()
    {
        return $this->hasMany(ProductImage::class)->orderBy('sort_order');
    }

    public function tags()
    {
        return $this->belongsToMany(Tag::class);
    }

    public function orderItems()
    {
        return $this->hasMany(OrderItem::class);
    }

    public function getLocalizedNameAttribute(): string
    {
        $locale = app()->getLocale();

        return (string) (($locale === 'en' ? $this->name_en : $this->name_vi) ?: $this->name_vi ?: $this->name);
    }

    public function getLocalizedDescriptionAttribute(): string
    {
        $locale = app()->getLocale();

        return (string) (($locale === 'en' ? $this->description_en : $this->description_vi) ?: $this->description_vi ?: $this->description);
    }

    public function getCurrentPriceAttribute(): float
    {
        return (float) ($this->sale_price ?: $this->price);
    }

    public function getTechnicalSpec(string $key, mixed $default = null): mixed
    {
        return data_get($this->technical_specs ?? [], $key, $default);
    }
}
