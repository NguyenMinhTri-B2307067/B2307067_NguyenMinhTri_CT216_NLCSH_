<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('orders', function (Blueprint $table) {
            $table->timestamp('paid_at')->nullable()->after('payment_status');
            $table->string('payment_provider', 30)->nullable()->after('paid_at');
            $table->string('payment_reference', 150)->nullable()->after('payment_provider')->index();
        });

        Schema::create('payment_webhook_transactions', function (Blueprint $table) {
            $table->id();
            $table->string('provider', 30);
            $table->string('reference', 150);
            $table->foreignId('order_id')->nullable()->constrained()->nullOnDelete();
            $table->decimal('amount', 15, 2)->default(0);
            $table->string('status', 30)->index();
            $table->string('description')->nullable();
            $table->json('payload');
            $table->timestamps();

            $table->unique(['provider', 'reference']);
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('payment_webhook_transactions');

        Schema::table('orders', function (Blueprint $table) {
            $table->dropIndex(['payment_reference']);
            $table->dropColumn(['paid_at', 'payment_provider', 'payment_reference']);
        });
    }
};
