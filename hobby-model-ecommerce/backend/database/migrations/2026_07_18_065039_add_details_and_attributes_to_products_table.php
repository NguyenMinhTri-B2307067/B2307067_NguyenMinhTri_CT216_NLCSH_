<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        Schema::table('products', function (Blueprint $table) {
            // 1. Thêm các khóa ngoại (đặt ngay sau category_id cho chuẩn form)
            $table->foreignId('brand_id')->nullable()->after('category_id')->constrained('brands')->nullOnDelete();
            $table->foreignId('scale_id')->nullable()->after('brand_id')->constrained('scales')->nullOnDelete();
            $table->foreignId('material_id')->nullable()->after('scale_id')->constrained('materials')->nullOnDelete();

            // 2. Thêm cột tồn kho (đặt sau price)
            $table->integer('stock_quantity')->default(0)->after('price');

            // 3. Thêm các cột nội dung Accordion (đặt sau description)
            $table->text('specifications')->nullable()->after('description');
            $table->text('shipping_returns')->nullable()->after('specifications');
        });
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::table('products', function (Blueprint $table) {
            // Phải xóa foreign key trước khi xóa cột để tránh lỗi SQL
            $table->dropForeign(['brand_id']);
            $table->dropForeign(['scale_id']);
            $table->dropForeign(['material_id']);
            
            // Xóa các cột vừa thêm
            $table->dropColumn([
                'brand_id', 
                'scale_id', 
                'material_id',
                'stock_quantity', 
                'specifications', 
                'shipping_returns'
            ]);
        });
    }
};
