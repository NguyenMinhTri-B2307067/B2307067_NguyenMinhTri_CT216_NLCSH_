<?php

namespace App\Support;

use Carbon\CarbonInterface;

class Format
{
    public static function currency(float|int|string|null $value): string
    {
        $amount = (float) $value;
        return app()->getLocale() === 'en'
            ? 'VND '.number_format($amount, 0, '.', ',')
            : number_format($amount, 0, ',', '.').' ₫';
    }

    public static function date(?CarbonInterface $date, bool $withTime = false): string
    {
        if (!$date) return '—';
        if (app()->getLocale() === 'en') return $date->locale('en')->translatedFormat($withTime ? 'F j, Y H:i' : 'F j, Y');
        return $date->format($withTime ? 'd/m/Y H:i' : 'd/m/Y');
    }
}
