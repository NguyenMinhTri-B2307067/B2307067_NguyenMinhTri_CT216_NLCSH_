<?php
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\HomeController;
use App\Http\Controllers\ProductController;
use App\Http\Controllers\CategoryController;

Route::get('/', [HomeController::class, 'index'])->name('home');
Route::get('/product/{slug}', [ProductController::class, 'show'])->name('product.show');
Route::get('/category/{slug}', [CategoryController::class, 'show'])->name('category.show');

// Route dành cho Live Search
Route::get('/api/search', [ProductController::class, 'liveSearch'])->name('api.search');
// Route dành cho trang kết quả tìm kiếm
Route::get('/search', [ProductController::class, 'search'])->name('search.results');