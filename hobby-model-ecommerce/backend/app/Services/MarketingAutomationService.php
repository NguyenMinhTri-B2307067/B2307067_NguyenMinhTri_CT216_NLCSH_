<?php

namespace App\Services;

use App\Models\Cart;
use App\Models\MarketingAutomationLog;
use Throwable;

class MarketingAutomationService
{
    public function __construct(private EmailService $emails) {}

    public function runAbandonedCart(): array
    {
        $summary = ['success' => 0, 'failed' => 0, 'skipped' => 0];
        $carts = Cart::query()->with('user', 'items.product')->has('items')->where('updated_at', '<=', now()->subHours(24))->get();
        foreach ($carts as $cart) {
            $alreadyProcessed = MarketingAutomationLog::query()
                ->where('automation_type', 'ABANDONED_CART')->where('cart_id', $cart->id)
                ->where('status', 'SUCCESS')->where('cart_updated_at', $cart->updated_at)->exists();
            if ($alreadyProcessed) {
                $summary['skipped']++;
                continue;
            }
            try {
                $this->emails->sendAbandonedCart($cart->user, $cart);
                MarketingAutomationLog::create($this->logData($cart, 'SUCCESS', null));
                $summary['success']++;
            } catch (Throwable $error) {
                report($error);
                MarketingAutomationLog::create($this->logData($cart, 'FAILED', $error->getMessage()));
                $summary['failed']++;
            }
        }
        return $summary;
    }

    private function logData(Cart $cart, string $status, ?string $error): array
    {
        return [
            'automation_type' => 'ABANDONED_CART', 'user_id' => $cart->user_id, 'cart_id' => $cart->id,
            'recipient_email' => $cart->user->email, 'language' => $cart->user->preferred_language ?: 'vi',
            'status' => $status, 'cart_updated_at' => $cart->updated_at, 'sent_at' => $status === 'SUCCESS' ? now() : null,
            'error_message' => $error ? mb_substr($error, 0, 1000) : null,
        ];
    }
}
