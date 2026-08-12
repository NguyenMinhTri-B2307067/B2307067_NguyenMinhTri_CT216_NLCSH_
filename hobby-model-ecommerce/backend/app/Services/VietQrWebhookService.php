<?php

namespace App\Services;

use App\Events\OrderPaymentUpdated;
use App\Models\Order;
use App\Models\PaymentWebhookTransaction;
use Illuminate\Database\QueryException;
use Illuminate\Support\Facades\DB;

class VietQrWebhookService
{
    public function process(array $transaction): array
    {
        $reference = trim((string) ($transaction['reference'] ?? ''));
        $amount = (int) round((float) ($transaction['amount'] ?? 0));
        $description = trim((string) ($transaction['description'] ?? ''));

        if ($reference === '' || $amount <= 0) {
            return ['status' => 'REJECTED', 'reason' => 'invalid_transaction'];
        }

        $existing = PaymentWebhookTransaction::query()
            ->where('provider', 'VIETQR')
            ->where('reference', $reference)
            ->first();

        if ($existing) {
            return ['status' => 'DUPLICATE', 'order_id' => $existing->order_id];
        }

        $order = $this->findOrder($transaction, $description);
        $reason = $this->rejectionReason($order, $transaction, $amount);

        try {
            $result = DB::transaction(function () use ($order, $transaction, $reference, $amount, $description, $reason) {
                $lockedOrder = $order
                    ? Order::query()->lockForUpdate()->find($order->id)
                    : null;

                $finalReason = $reason ?: $this->rejectionReason($lockedOrder, $transaction, $amount);
                $status = $finalReason ? 'REJECTED' : 'MATCHED';

                PaymentWebhookTransaction::create([
                    'provider' => 'VIETQR',
                    'reference' => $reference,
                    'order_id' => $lockedOrder?->id,
                    'amount' => $amount,
                    'status' => $status,
                    'description' => $description,
                    'payload' => $transaction,
                ]);

                if ($status === 'MATCHED' && $lockedOrder->payment_status !== 'PAID') {
                    $lockedOrder->update([
                        'payment_status' => 'PAID',
                        'paid_at' => now(),
                        'payment_provider' => 'VIETQR',
                        'payment_reference' => $reference,
                    ]);
                }

                return [
                    'status' => $status,
                    'reason' => $finalReason,
                    'order' => $lockedOrder?->fresh(),
                ];
            });
        } catch (QueryException $exception) {
            if ($exception->getCode() === '23000') {
                return ['status' => 'DUPLICATE', 'order_id' => $order?->id];
            }

            throw $exception;
        }

        if ($result['status'] === 'MATCHED') {
            OrderPaymentUpdated::dispatch($result['order']);
        }

        return [
            'status' => $result['status'],
            'reason' => $result['reason'],
            'order_id' => $result['order']?->id,
        ];
    }

    private function findOrder(array $transaction, string $description): ?Order
    {
        $orderCode = $transaction['orderCode'] ?? null;

        if (is_numeric($orderCode)) {
            $order = Order::find((int) $orderCode);
            if ($order) {
                return $order;
            }
        }

        if (is_string($orderCode) && $orderCode !== '') {
            $order = Order::where('order_code', $orderCode)->first();
            if ($order) {
                return $order;
            }
        }

        if (preg_match('/EC-\d{6}-[A-Z0-9]+/i', $description, $match)) {
            return Order::where('order_code', strtoupper($match[0]))->first();
        }

        $prefix = preg_quote(trim((string) config('services.vietqr.transfer_prefix', 'ELITEPC')), '/');
        if ($prefix !== '' && preg_match('/'.$prefix.'\s*[-_]?\s*(\d+)/i', $description, $match)) {
            return Order::find((int) $match[1]);
        }

        return null;
    }

    private function rejectionReason(?Order $order, array $transaction, int $amount): ?string
    {
        if (! $order) {
            return 'order_not_found';
        }
        if ($order->payment_method !== 'BANK_TRANSFER') {
            return 'not_bank_transfer';
        }
        if ($order->status === 'CANCELLED') {
            return 'order_cancelled';
        }
        if ((int) round((float) $order->total) !== $amount) {
            return 'amount_mismatch';
        }

        $expectedAccount = preg_replace('/\D+/', '', (string) config('services.vietqr.account_no'));
        $receivedAccount = preg_replace('/\D+/', '', (string) ($transaction['accountNumber'] ?? ''));
        if ($expectedAccount !== '' && $receivedAccount !== '' && ! hash_equals($expectedAccount, $receivedAccount)) {
            return 'account_mismatch';
        }

        if (($transaction['code'] ?? '00') !== '00') {
            return 'provider_rejected';
        }

        return null;
    }
}
