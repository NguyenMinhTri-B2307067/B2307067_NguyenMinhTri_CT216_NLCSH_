<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        $addColumn = function (string $tableName, string $columnName, callable $definition): void {
            if (! Schema::hasColumn($tableName, $columnName)) {
                Schema::table($tableName, $definition);
            }
        };

        $addColumn('users', 'phone', fn (Blueprint $table) => $table->string('phone', 30)->nullable()->after('email'));
        $addColumn('users', 'address', fn (Blueprint $table) => $table->text('address')->nullable()->after('password'));
        $addColumn('users', 'preferred_language', fn (Blueprint $table) => $table->string('preferred_language', 2)->default('vi')->index());
        $addColumn('users', 'loyalty_points', fn (Blueprint $table) => $table->unsignedInteger('loyalty_points')->default(0));

        $addColumn('categories', 'name_vi', fn (Blueprint $table) => $table->string('name_vi')->nullable());
        $addColumn('categories', 'name_en', fn (Blueprint $table) => $table->string('name_en')->nullable());
        $addColumn('categories', 'description_vi', fn (Blueprint $table) => $table->text('description_vi')->nullable());
        $addColumn('categories', 'description_en', fn (Blueprint $table) => $table->text('description_en')->nullable());
        $addColumn('categories', 'image_url', fn (Blueprint $table) => $table->string('image_url')->nullable());
        $addColumn('categories', 'status', fn (Blueprint $table) => $table->string('status', 20)->default('ACTIVE')->index());

        $addColumn('brands', 'description', fn (Blueprint $table) => $table->text('description')->nullable());
        $addColumn('brands', 'logo_url', fn (Blueprint $table) => $table->string('logo_url')->nullable());
        $addColumn('brands', 'status', fn (Blueprint $table) => $table->string('status', 20)->default('ACTIVE')->index());

        $addColumn('products', 'name_vi', fn (Blueprint $table) => $table->string('name_vi')->nullable()->index());
        $addColumn('products', 'name_en', fn (Blueprint $table) => $table->string('name_en')->nullable()->index());
        $addColumn('products', 'sku', fn (Blueprint $table) => $table->string('sku')->nullable()->unique());
        $addColumn('products', 'short_description_vi', fn (Blueprint $table) => $table->text('short_description_vi')->nullable());
        $addColumn('products', 'short_description_en', fn (Blueprint $table) => $table->text('short_description_en')->nullable());
        $addColumn('products', 'description_vi', fn (Blueprint $table) => $table->longText('description_vi')->nullable());
        $addColumn('products', 'description_en', fn (Blueprint $table) => $table->longText('description_en')->nullable());
        $addColumn('products', 'character_name', fn (Blueprint $table) => $table->string('character_name')->nullable()->index());
        $addColumn('products', 'sale_price', fn (Blueprint $table) => $table->decimal('sale_price', 15, 2)->nullable());
        $addColumn('products', 'catalog_status', fn (Blueprint $table) => $table->string('catalog_status', 20)->default('ACTIVE')->index());
        $addColumn('products', 'deleted_at', fn (Blueprint $table) => $table->softDeletes());

        if (! Schema::hasTable('product_images')) {
            Schema::create('product_images', function (Blueprint $table) {
                $table->id();
                $table->foreignId('product_id')->constrained()->cascadeOnDelete();
                $table->string('image_url');
                $table->boolean('is_primary')->default(false);
                $table->unsignedInteger('sort_order')->default(0);
                $table->timestamps();
                $table->index(['product_id', 'is_primary']);
            });
        }

        if (! Schema::hasTable('tags')) {
            Schema::create('tags', function (Blueprint $table) {
                $table->id();
                $table->string('name')->unique();
                $table->string('slug')->unique();
                $table->timestamps();
            });
        }

        if (! Schema::hasTable('product_tag')) {
            Schema::create('product_tag', function (Blueprint $table) {
                $table->foreignId('product_id')->constrained()->cascadeOnDelete();
                $table->foreignId('tag_id')->constrained()->cascadeOnDelete();
                $table->primary(['product_id', 'tag_id']);
            });
        }

        if (! Schema::hasTable('carts')) {
            Schema::create('carts', function (Blueprint $table) {
                $table->id();
                $table->foreignId('user_id')->unique()->constrained()->cascadeOnDelete();
                $table->timestamps();
            });
        }

        if (! Schema::hasTable('cart_items')) {
            Schema::create('cart_items', function (Blueprint $table) {
                $table->id();
                $table->foreignId('cart_id')->constrained()->cascadeOnDelete();
                $table->foreignId('product_id')->constrained()->cascadeOnDelete();
                $table->unsignedInteger('quantity');
                $table->timestamps();
                $table->unique(['cart_id', 'product_id']);
            });
        }

        if (! Schema::hasTable('orders')) {
            Schema::create('orders', function (Blueprint $table) {
                $table->id();
                $table->foreignId('user_id')->constrained()->restrictOnDelete();
                $table->string('order_code')->unique();
                $table->decimal('subtotal', 15, 2);
                $table->decimal('shipping_fee', 15, 2)->default(0);
                $table->decimal('discount', 15, 2)->default(0);
                $table->decimal('total', 15, 2);
                $table->string('payment_method', 30)->default('COD');
                $table->string('payment_status', 30)->default('UNPAID')->index();
                $table->string('status', 30)->default('PENDING')->index();
                $table->boolean('points_awarded')->default(false);
                $table->string('shipping_name');
                $table->string('shipping_phone', 30);
                $table->string('shipping_email');
                $table->text('shipping_address');
                $table->text('note')->nullable();
                $table->timestamps();
                $table->index(['user_id', 'created_at']);
            });
        }

        if (! Schema::hasTable('order_items')) {
            Schema::create('order_items', function (Blueprint $table) {
                $table->id();
                $table->foreignId('order_id')->constrained()->cascadeOnDelete();
                $table->foreignId('product_id')->nullable()->constrained()->nullOnDelete();
                $table->string('product_name_vi');
                $table->string('product_name_en')->nullable();
                $table->string('sku')->nullable();
                $table->decimal('unit_price', 15, 2);
                $table->unsignedInteger('quantity');
                $table->decimal('line_total', 15, 2);
                $table->timestamps();
            });
        }

        if (! Schema::hasTable('order_status_history')) {
            Schema::create('order_status_history', function (Blueprint $table) {
                $table->id();
                $table->foreignId('order_id')->constrained()->cascadeOnDelete();
                $table->string('old_status', 30)->nullable();
                $table->string('new_status', 30);
                $table->foreignId('changed_by')->nullable()->constrained('users')->nullOnDelete();
                $table->timestamp('created_at')->useCurrent();
                $table->index(['order_id', 'created_at']);
            });
        }

        if (! Schema::hasTable('point_transactions')) {
            Schema::create('point_transactions', function (Blueprint $table) {
                $table->id();
                $table->foreignId('user_id')->constrained()->cascadeOnDelete();
                $table->foreignId('order_id')->nullable()->unique()->constrained()->nullOnDelete();
                $table->string('type', 20)->default('EARN');
                $table->integer('points');
                $table->string('description')->nullable();
                $table->timestamps();
                $table->index(['user_id', 'created_at']);
            });
        }

        if (! Schema::hasTable('marketing_automation_logs')) {
            Schema::create('marketing_automation_logs', function (Blueprint $table) {
                $table->id();
                $table->string('automation_type', 40)->default('ABANDONED_CART')->index();
                $table->foreignId('user_id')->nullable()->constrained()->nullOnDelete();
                $table->foreignId('cart_id')->nullable()->constrained()->nullOnDelete();
                $table->string('recipient_email');
                $table->string('language', 2)->default('vi');
                $table->string('status', 20)->index();
                $table->timestamp('cart_updated_at')->nullable();
                $table->timestamp('sent_at')->nullable();
                $table->text('error_message')->nullable();
                $table->timestamps();
                $table->index(['cart_id', 'cart_updated_at']);
            });
        }

        if (! Schema::hasTable('product_views')) {
            Schema::create('product_views', function (Blueprint $table) {
                $table->id();
                $table->foreignId('product_id')->constrained()->cascadeOnDelete();
                $table->foreignId('user_id')->nullable()->constrained()->nullOnDelete();
                $table->string('session_id')->nullable();
                $table->string('ip_hash', 64)->nullable();
                $table->timestamps();
                $table->index(['product_id', 'created_at']);
            });
        }
    }

    public function down(): void
    {
        Schema::dropIfExists('product_views');
        Schema::dropIfExists('marketing_automation_logs');
        Schema::dropIfExists('point_transactions');
        Schema::dropIfExists('order_status_history');
        Schema::dropIfExists('order_items');
        Schema::dropIfExists('orders');
        Schema::dropIfExists('cart_items');
        Schema::dropIfExists('carts');
        Schema::dropIfExists('product_tag');
        Schema::dropIfExists('tags');
        Schema::dropIfExists('product_images');

        Schema::table('products', function (Blueprint $table) {
            $table->dropColumn(['name_vi', 'name_en', 'sku', 'short_description_vi', 'short_description_en', 'description_vi', 'description_en', 'character_name', 'sale_price', 'catalog_status', 'deleted_at']);
        });
        Schema::table('brands', fn (Blueprint $table) => $table->dropColumn(['description', 'logo_url', 'status']));
        Schema::table('categories', fn (Blueprint $table) => $table->dropColumn(['name_vi', 'name_en', 'description_vi', 'description_en', 'image_url', 'status']));
        Schema::table('users', fn (Blueprint $table) => $table->dropColumn(['phone', 'address', 'preferred_language', 'loyalty_points']));
    }
};
