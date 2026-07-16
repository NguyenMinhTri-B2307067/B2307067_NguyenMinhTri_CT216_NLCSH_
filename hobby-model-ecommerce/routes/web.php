<?php
use Illuminate\Support\Facades\Route;

Route::get('/', function () {
    return view('home'); // Gọi file giao diện home.blade.php
});