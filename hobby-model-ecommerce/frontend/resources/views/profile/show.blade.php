@extends('layouts.app')
@php use App\Support\Format; @endphp
@section('title', __('messages.profile.title'))
@section('content')
<header class="page-hero"><div class="container-xl"><div class="profile-identity"><div class="profile-avatar">{{ mb_strtoupper(mb_substr($user->name, 0, 1)) }}</div><div><div class="eyebrow">{{ __('messages.profile.member') }}</div><h1 class="section-title">{{ $user->name }}</h1><p class="section-copy">{{ $user->email }}</p></div></div></div></header>
<section class="section-sm"><div class="container-xl"><div class="row g-4">
    <div class="col-lg-8">
        <div class="surface p-4"><h2 class="h5 mb-4"><i class="bi bi-person me-2 text-primary" aria-hidden="true"></i>{{ __('messages.profile.account') }}</h2><form method="post" action="{{ route('profile.update') }}" data-loading>@csrf @method('PUT')<div class="row g-3">
            <div class="col-md-6"><label class="form-label" for="profile-name">{{ __('messages.auth.name') }}</label><input id="profile-name" class="form-control" name="name" value="{{ old('name', $user->name) }}" autocomplete="name" required></div>
            <div class="col-md-6"><label class="form-label" for="profile-email">{{ __('messages.auth.email') }}</label><input id="profile-email" class="form-control" value="{{ $user->email }}" disabled></div>
            <div class="col-md-6"><label class="form-label" for="profile-phone">{{ __('messages.auth.phone') }}</label><input id="profile-phone" class="form-control" name="phone" value="{{ old('phone', $user->phone) }}" autocomplete="tel"></div>
            <div class="col-12"><label class="form-label" for="profile-address">{{ __('messages.profile.address') }}</label><textarea id="profile-address" class="form-control" name="address" rows="3" autocomplete="street-address">{{ old('address', $user->address) }}</textarea></div>
        </div><button class="btn btn-primary mt-4" type="submit">{{ __('messages.common.save') }}</button></form></div>
        <div class="surface p-4 mt-4"><h2 class="h5 mb-4"><i class="bi bi-shield-lock me-2 text-primary" aria-hidden="true"></i>{{ __('messages.profile.security') }}</h2><form method="post" action="{{ route('profile.password') }}" data-loading>@csrf @method('PATCH')<div class="row g-3">
            <div class="col-md-4"><label class="form-label" for="current-password">{{ __('messages.profile.current_password') }}</label><input id="current-password" class="form-control" type="password" name="current_password" autocomplete="current-password" required></div>
            <div class="col-md-4"><label class="form-label" for="new-password">{{ __('messages.profile.new_password') }}</label><input id="new-password" class="form-control" type="password" name="password" autocomplete="new-password" required></div>
            <div class="col-md-4"><label class="form-label" for="confirm-password">{{ __('messages.auth.password_confirmation') }}</label><input id="confirm-password" class="form-control" type="password" name="password_confirmation" autocomplete="new-password" required></div>
        </div><button class="btn btn-ghost mt-3" type="submit">{{ __('messages.common.save') }}</button></form></div>
    </div>
    <aside class="col-lg-4">
        <div class="loyalty-banner"><div class="eyebrow">{{ __('messages.home.rewards') }}</div><small>{{ __('messages.profile.points') }}</small><div class="display-4 fw-bold mt-2 text-primary">{{ number_format($user->loyalty_points) }}</div><div class="mt-3 section-copy">{{ __('messages.profile.joined') }}: {{ Format::date($user->created_at) }}</div></div>
        <div class="surface p-4 mt-4"><h2 class="h5 mb-3">{{ __('messages.profile.point_history') }}</h2>@forelse($user->pointTransactions as $point)<div class="d-flex justify-content-between gap-3 border-bottom py-2"><span>{{ $point->description }}</span><strong class="{{ $point->points >= 0 ? 'text-success' : 'text-danger' }}">{{ $point->points > 0 ? '+' : '' }}{{ $point->points }}</strong></div>@empty<p class="section-copy">{{ __('messages.common.no_data') }}</p>@endforelse</div>
        <form class="mt-4" action="{{ route('logout') }}" method="post">@csrf<button class="btn btn-ghost w-100" type="submit"><i class="bi bi-box-arrow-right me-2" aria-hidden="true"></i>{{ __('messages.nav.logout') }}</button></form>
    </aside>
</div></div></section>
@endsection
