<?php

namespace App\Http\Middleware;

use Closure;
use Illuminate\Http\Request;

class SetLocale
{
    public function handle(Request $request, Closure $next)
    {
        $locale = $request->user()?->preferred_language ?: $request->session()->get('locale', 'vi');
        app()->setLocale(in_array($locale, ['vi', 'en'], true) ? $locale : 'vi');
        return $next($request);
    }
}
