<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        $addColumn = function (string $columnName, callable $definition): void {
            if (! Schema::hasColumn('products', $columnName)) {
                Schema::table('products', $definition);
            }
        };

        $addColumn('component_type', fn (Blueprint $table) => $table->string('component_type', 40)->nullable()->index()->after('catalog_status'));
        $addColumn('socket', fn (Blueprint $table) => $table->string('socket', 40)->nullable()->index()->after('component_type'));
        $addColumn('memory_type', fn (Blueprint $table) => $table->string('memory_type', 40)->nullable()->index()->after('socket'));
        $addColumn('form_factor', fn (Blueprint $table) => $table->string('form_factor', 40)->nullable()->index()->after('memory_type'));
        $addColumn('wattage', fn (Blueprint $table) => $table->unsignedSmallInteger('wattage')->nullable()->after('form_factor'));
        $addColumn('recommended_psu_wattage', fn (Blueprint $table) => $table->unsignedSmallInteger('recommended_psu_wattage')->nullable()->after('wattage'));
        $addColumn('tdp_wattage', fn (Blueprint $table) => $table->unsignedSmallInteger('tdp_wattage')->nullable()->after('recommended_psu_wattage'));
        $addColumn('length_mm', fn (Blueprint $table) => $table->unsignedSmallInteger('length_mm')->nullable()->after('tdp_wattage'));
        $addColumn('max_gpu_length_mm', fn (Blueprint $table) => $table->unsignedSmallInteger('max_gpu_length_mm')->nullable()->after('length_mm'));
        $addColumn('warranty_months', fn (Blueprint $table) => $table->unsignedSmallInteger('warranty_months')->default(12)->after('max_gpu_length_mm'));
        $addColumn('technical_specs', fn (Blueprint $table) => $table->json('technical_specs')->nullable()->after('specifications'));
    }

    public function down(): void
    {
        Schema::table('products', function (Blueprint $table) {
            $table->dropColumn([
                'component_type', 'socket', 'memory_type', 'form_factor', 'wattage',
                'recommended_psu_wattage', 'tdp_wattage', 'length_mm',
                'max_gpu_length_mm', 'warranty_months', 'technical_specs',
            ]);
        });
    }
};
