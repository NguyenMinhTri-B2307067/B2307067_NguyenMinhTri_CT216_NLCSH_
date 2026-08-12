<?php

namespace App\Services;

use App\Models\Cart;
use App\Models\Order;
use App\Models\User;
use Illuminate\Support\Facades\Mail;

class EmailService
{
    public function sendWelcome(User $user): void
    {
        $locale = in_array($user->preferred_language, ['vi', 'en']) ? $user->preferred_language : 'vi';
        $subject = $locale === 'en' ? 'Welcome to Elite Collect' : 'Chào mừng bạn đến Elite Collect';
        $body = $locale === 'en' ? "Hello {$user->name}, your collector account is ready." : "Xin chào {$user->name}, tài khoản sưu tầm của bạn đã sẵn sàng.";
        Mail::html("<p>".e($body)."</p>", fn ($mail) => $mail->to($user->email)->subject($subject));
    }

    public function sendPasswordReset(User $user, string $url): void
    {
        $en = $user->preferred_language === 'en';
        $subject = $en ? 'Reset your password' : 'Đặt lại mật khẩu';
        $label = $en ? 'Reset password' : 'Đặt lại mật khẩu';
        Mail::html('<p>'.e($label).': <a href="'.e($url).'">'.e($url).'</a></p>', fn ($mail) => $mail->to($user->email)->subject($subject));
    }

    public function sendOrderConfirmation(Order $order): void
    {
        $en = $order->user->preferred_language === 'en';
        $subject = $en ? "Order {$order->order_code} confirmed" : "Xác nhận đơn hàng {$order->order_code}";
        $body = $en ? 'We received your order.' : 'Chúng tôi đã nhận được đơn hàng của bạn.';
        Mail::html('<h2>'.e($subject).'</h2><p>'.e($body).'</p>', fn ($mail) => $mail->to($order->shipping_email)->subject($subject));
    }

    public function sendAbandonedCart(User $user, Cart $cart): void
    {
        $en = $user->preferred_language === 'en';
        $subject = $en ? 'You still have items in your cart!' : 'Bạn vẫn còn sản phẩm trong giỏ hàng!';
        $cta = $en ? 'Return to Cart' : 'Tiếp tục mua hàng';
        $items = $cart->items->map(fn ($item) => e($item->product->localized_name).' × '.$item->quantity)->implode('<br>');
        $url = route('cart.index');
        Mail::html('<h2>'.e($subject).'</h2><p>'.$items.'</p><p><a href="'.e($url).'">'.e($cta).'</a></p>', fn ($mail) => $mail->to($user->email)->subject($subject));
    }
}
