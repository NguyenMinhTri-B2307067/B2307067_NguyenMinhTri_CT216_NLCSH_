<?php

namespace App\Services;

use App\Models\Order;
use Illuminate\Support\Str;

class VietQrService
{
    public function isConfigured(): bool
    {
        return (bool) config('services.vietqr.enabled')
            && filled(config('services.vietqr.bank_id'))
            && filled(config('services.vietqr.account_no'))
            && filled(config('services.vietqr.account_name'));
    }

    public function paymentFor(Order $order): ?array
    {
        if (! $this->isConfigured() || $order->payment_method !== 'BANK_TRANSFER') {
            return null;
        }

        $bankId = trim((string) config('services.vietqr.bank_id'));
        $accountNo = trim((string) config('services.vietqr.account_no'));
        $accountName = trim((string) config('services.vietqr.account_name'));
        $template = trim((string) config('services.vietqr.template', 'compact2')) ?: 'compact2';
        $amount = (int) round((float) $order->total);
        $transferContent = $this->transferContent($order);

        $path = implode('-', array_map('rawurlencode', [$bankId, $accountNo, $template])).'.png';
        $query = http_build_query([
            'amount' => $amount,
            'addInfo' => $transferContent,
            'accountName' => $accountName,
        ], '', '&', PHP_QUERY_RFC3986);

        return [
            'provider' => 'VietQR',
            'qr_url' => rtrim((string) config('services.vietqr.image_url'), '/').'/'.$path.'?'.$query,
            'bank_id' => $bankId,
            'account_no' => $accountNo,
            'account_name' => $accountName,
            'amount' => $amount,
            'transfer_content' => $transferContent,
            'requires_manual_confirmation' => true,
        ];
    }

    private function transferContent(Order $order): string
    {
        $prefix = trim((string) config('services.vietqr.transfer_prefix', 'ELITEPC'));
        $content = Str::ascii(trim($prefix.' '.$order->order_code));
        $content = preg_replace('/[^A-Za-z0-9 ._-]/', '', $content) ?: $order->order_code;

        return Str::limit(preg_replace('/\s+/', ' ', $content) ?: $order->order_code, 50, '');
    }
}
