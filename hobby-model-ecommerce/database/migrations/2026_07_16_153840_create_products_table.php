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
        Schema::create('products', function (Blueprint $table) {
            $table->id();
            $table->foreignId('category_id')->constrained()->onDelete('cascade'); // Khóa ngoại
            $table->string('name'); // Shadow Strider M...
            $table->string('slug')->unique();
            $table->string('series_name')->nullable(); // Nhãn góc trái (CYBER SERIES, MECHA CORE)
            $table->string('image_url'); // Đường dẫn ảnh
            $table->decimal('price', 10, 2); // Lưu giá tiền đô la Mỹ (VD: 299.99)
            $table->integer('reward_points')->default(0); // Điểm CRM (+150 Pts)
            $table->boolean('is_recommended')->default(false); // Check xem có hiển thị ra trang chủ không
            $table->text('description')->nullable(); // Chi tiết
            $table->enum('status', ['available', 'pre_order', 'out_of_stock'])->default('available');
            $table->timestamps();
    });
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        Schema::dropIfExists('products');
    }
};
