@extends('layouts.app')
@section('title', __('messages.auth.login_title'))
@section('content')
<div class="auth-shell"><div class="auth-layout">
    <aside class="auth-aside"><div class="auth-aside-icon"><i class="bi bi-stars"></i></div><div><div class="eyebrow">{{ __('messages.auth.welcome') }}</div><h2>{{ __('messages.auth.visual_title') }}</h2><p>{{ __('messages.auth.visual_copy') }}</p></div><div class="benefit"><i class="bi bi-patch-check-fill"></i>{{ __('messages.home.benefit_authentic') }}</div></aside>
    <div class="auth-card"><div class="eyebrow">{{ __('messages.auth.welcome') }}</div><h1>{{ __('messages.auth.login_title') }}</h1><p class="section-copy">{{ __('messages.auth.login_copy') }}</p>
        <form method="post" action="{{ url('/login') }}" class="mt-4" data-loading>@csrf
            <div class="mb-3"><label class="form-label" for="login-email">{{ __('messages.auth.email') }}</label><input id="login-email" class="form-control" type="email" name="email" value="{{ old('email') }}" autocomplete="email" required autofocus></div>
            <div class="mb-3"><label class="form-label" for="login-password">{{ __('messages.auth.password') }}</label><input id="login-password" class="form-control" type="password" name="password" autocomplete="current-password" required></div>
            <div class="d-flex justify-content-between align-items-center gap-3 mb-4"><label class="form-check-label"><input class="form-check-input me-1" type="checkbox" name="remember"> {{ __('messages.auth.remember') }}</label><a href="{{ route('password.forgot') }}">{{ __('messages.auth.forgot') }}</a></div>
            <button class="btn btn-primary w-100" type="submit">{{ __('messages.auth.login') }}</button>
        </form>
        <p class="text-center section-copy mt-4">{{ __('messages.auth.no_account') }} <a href="{{ route('register') }}">{{ __('messages.auth.register') }}</a></p>
    </div>
</div></div>
@endsection
