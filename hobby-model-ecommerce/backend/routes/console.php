<?php

use Illuminate\Foundation\Inspiring;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\Schedule;
use App\Services\MarketingAutomationService;

Artisan::command('inspire', function () {
    $this->comment(Inspiring::quote());
})->purpose('Display an inspiring quote');

Schedule::call(fn () => app(MarketingAutomationService::class)->runAbandonedCart())
    ->name('abandoned-cart-reminders')->dailyAt('08:00')->withoutOverlapping();
