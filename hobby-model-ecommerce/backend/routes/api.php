<?php

use App\Http\Controllers\Admin\AutomationController as AdminAutomationController;
use App\Http\Controllers\Admin\CatalogController as AdminCatalogController;
use App\Http\Controllers\Admin\CustomerController as AdminCustomerController;
use App\Http\Controllers\Admin\DashboardController as AdminDashboardController;
use App\Http\Controllers\Admin\OrderController as AdminOrderController;
use App\Http\Controllers\Admin\ProductController as AdminProductController;
use App\Http\Controllers\AuthController;
use App\Http\Controllers\CartController;
use App\Http\Controllers\CheckoutController;
use App\Http\Controllers\OrderController;
use App\Http\Controllers\PcBuilderController;
use App\Http\Controllers\ProductController;
use App\Http\Controllers\ProfileController;
use Illuminate\Support\Facades\Route;

/*
|--------------------------------------------------------------------------
| Session-backed API routes
|--------------------------------------------------------------------------
|
| API hiện dùng session/cookie của Laravel nên tệp này được nạp từ web.php.
| Khi triển khai frontend ở domain riêng, có thể chuyển sang Sanctum mà không
| phải trộn lại route Storefront hoặc Admin.
|
*/

Route::prefix('api')->group(function () {
    Route::post('/auth/register', [AuthController::class, 'register'])->middleware('guest');
    Route::post('/auth/login', [AuthController::class, 'login'])->middleware(['guest', 'throttle:5,1']);
    Route::post('/auth/forgot-password', [AuthController::class, 'forgot'])->middleware('throttle:3,1');
    Route::post('/auth/reset-password', [AuthController::class, 'reset']);
    Route::get('/products', [ProductController::class, 'index']);
    Route::get('/products/slug/{slug}', [ProductController::class, 'show']);
    Route::get('/products/{product}/recommendations', [ProductController::class, 'recommendations']);
    Route::get('/products/{product}', [ProductController::class, 'byId']);
    Route::get('/pc-builder/validate', [PcBuilderController::class, 'index']);

    Route::middleware('auth')->group(function () {
        Route::post('/auth/logout', [AuthController::class, 'logout']);
        Route::get('/auth/me', [AuthController::class, 'me']);
        Route::get('/profile', [ProfileController::class, 'show']);
        Route::put('/profile', [ProfileController::class, 'update']);
        Route::patch('/profile/password', [ProfileController::class, 'password']);
        Route::patch('/profile/language', [ProfileController::class, 'language']);
        Route::get('/cart', [CartController::class, 'index']);
        Route::post('/cart/items', [CartController::class, 'store']);
        Route::post('/pc-builder/cart', [PcBuilderController::class, 'addToCart']);
        Route::patch('/cart/items/{item}', [CartController::class, 'update']);
        Route::delete('/cart/items/{item}', [CartController::class, 'destroy']);
        Route::post('/checkout', [CheckoutController::class, 'store']);
        Route::get('/orders', [OrderController::class, 'index']);
        Route::get('/orders/{order}', [OrderController::class, 'show']);
    });

    Route::prefix('admin')->middleware(['auth', 'admin'])->group(function () {
        Route::get('/dashboard', [AdminDashboardController::class, 'index']);
        Route::apiResource('products', AdminProductController::class)->names([
            'index' => 'api.admin.products.index',
            'store' => 'api.admin.products.store',
            'show' => 'api.admin.products.show',
            'update' => 'api.admin.products.update',
            'destroy' => 'api.admin.products.destroy',
        ]);
        Route::get('/categories', [AdminCatalogController::class, 'categories']);
        Route::post('/categories', [AdminCatalogController::class, 'category']);
        Route::put('/categories/{category}', [AdminCatalogController::class, 'category']);
        Route::delete('/categories/{category}', [AdminCatalogController::class, 'deleteCategory']);
        Route::get('/brands', [AdminCatalogController::class, 'brands']);
        Route::post('/brands', [AdminCatalogController::class, 'brand']);
        Route::put('/brands/{brand}', [AdminCatalogController::class, 'brand']);
        Route::delete('/brands/{brand}', [AdminCatalogController::class, 'deleteBrand']);
        Route::get('/orders', [AdminOrderController::class, 'index']);
        Route::get('/orders/{order}', [AdminOrderController::class, 'show']);
        Route::patch('/orders/{order}/status', [AdminOrderController::class, 'status']);
        Route::get('/customers', [AdminCustomerController::class, 'index']);
        Route::get('/customers/{customer}', [AdminCustomerController::class, 'show']);
        Route::get('/customers/{customer}/orders', [AdminCustomerController::class, 'orders']);
        Route::get('/customers/{customer}/points', [AdminCustomerController::class, 'points']);
        Route::get('/automation/logs', [AdminAutomationController::class, 'index']);
        Route::post('/automation/abandoned-cart/run', [AdminAutomationController::class, 'run']);
    });
});
