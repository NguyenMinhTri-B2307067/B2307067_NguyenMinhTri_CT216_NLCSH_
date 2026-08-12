<?php

use App\Models\Order;
use App\Models\User;
use Illuminate\Support\Facades\Broadcast;

Broadcast::channel('orders.{order}', function (User $user, Order $order) {
    return $user->isAdmin() || $order->user_id === $user->id;
});

Broadcast::channel('admins', function (User $user) {
    return $user->isAdmin();
});
