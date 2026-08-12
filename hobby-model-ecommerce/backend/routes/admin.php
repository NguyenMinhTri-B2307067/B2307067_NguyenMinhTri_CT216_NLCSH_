<?php

use App\Http\Controllers\Admin\AutomationController;
use App\Http\Controllers\Admin\CatalogController;
use App\Http\Controllers\Admin\CustomerController;
use App\Http\Controllers\Admin\DashboardController;
use App\Http\Controllers\Admin\OrderController;
use App\Http\Controllers\Admin\ProductController;
use Illuminate\Support\Facades\Route;

/*
|--------------------------------------------------------------------------
| Admin routes
|--------------------------------------------------------------------------
|
| Toàn bộ khu vực quản trị có chung tiền tố /admin, tên route admin.* và
| bắt buộc người dùng đã đăng nhập có quyền quản trị.
|
*/

Route::prefix('admin')->name('admin.')->middleware(['auth', 'admin'])->group(function () {
    Route::get('/', [DashboardController::class, 'index'])->name('dashboard');
    Route::resource('products', ProductController::class)->except('show');
    Route::get('/catalog', [CatalogController::class, 'index'])->name('catalog.index');
    Route::post('/categories', [CatalogController::class, 'category'])->name('categories.store');
    Route::put('/categories/{category}', [CatalogController::class, 'category'])->name('categories.update');
    Route::delete('/categories/{category}', [CatalogController::class, 'deleteCategory'])->name('categories.destroy');
    Route::post('/brands', [CatalogController::class, 'brand'])->name('brands.store');
    Route::put('/brands/{brand}', [CatalogController::class, 'brand'])->name('brands.update');
    Route::delete('/brands/{brand}', [CatalogController::class, 'deleteBrand'])->name('brands.destroy');
    Route::get('/orders', [OrderController::class, 'index'])->name('orders.index');
    Route::get('/orders/{order}', [OrderController::class, 'show'])->name('orders.show');
    Route::patch('/orders/{order}/status', [OrderController::class, 'status'])->name('orders.status');
    Route::patch('/orders/{order}/payment', [OrderController::class, 'payment'])->name('orders.payment');
    Route::get('/customers', [CustomerController::class, 'index'])->name('customers.index');
    Route::get('/customers/{customer}', [CustomerController::class, 'show'])->name('customers.show');
    Route::get('/automation', [AutomationController::class, 'index'])->name('automation.index');
    Route::post('/automation/abandoned-cart/run', [AutomationController::class, 'run'])->name('automation.run');
});
