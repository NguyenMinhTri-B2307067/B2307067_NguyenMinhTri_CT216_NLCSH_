@extends('layouts.app')
@section('title', __('messages.auth.register_title'))
@section('content')
<div class="auth-shell"><div class="auth-layout">
    <aside class="auth-aside"><div class="auth-aside-icon"><i class="bi bi-gem"></i></div><div><div class="eyebrow">{{ __('messages.auth.membership') }}</div><h2>{{ __('messages.auth.join_title') }}</h2><p>{{ __('messages.auth.join_copy') }}</p></div><div class="benefit"><i class="bi bi-gem"></i>{{ __('messages.home.benefit_loyalty') }}</div></aside>
    <div class="auth-card"><div class="eyebrow">{{ __('messages.auth.membership') }}</div><h1>{{ __('messages.auth.register_title') }}</h1><p class="section-copy">{{ __('messages.auth.register_copy') }}</p>
        <form method="post" action="{{ url('/register') }}" class="mt-4" data-loading>@csrf
            <div class="mb-3"><label class="form-label" for="register-name">{{ __('messages.auth.name') }}</label><input id="register-name" class="form-control" name="name" value="{{ old('name') }}" autocomplete="name" required></div>
            <div class="row g-3"><div class="col-md-7"><label class="form-label" for="register-email">{{ __('messages.auth.email') }}</label><input id="register-email" class="form-control" type="email" name="email" value="{{ old('email') }}" autocomplete="email" required></div><div class="col-md-5"><label class="form-label" for="register-phone">{{ __('messages.auth.phone') }}</label><input id="register-phone" class="form-control" name="phone" value="{{ old('phone') }}" autocomplete="tel"></div></div>
            <div class="row g-3 mt-0"><div class="col-md-6"><label class="form-label" for="register-password">{{ __('messages.auth.password') }}</label><input id="register-password" class="form-control" type="password" name="password" autocomplete="new-password" required></div><div class="col-md-6"><label class="form-label" for="register-confirmation">{{ __('messages.auth.password_confirmation') }}</label><input id="register-confirmation" class="form-control" type="password" name="password_confirmation" autocomplete="new-password" required></div></div>
            <input type="hidden" name="preferred_language" value="{{ app()->getLocale() }}"><button class="btn btn-primary w-100 mt-4" type="submit">{{ __('messages.auth.register') }}</button>
        </form>
        <p class="text-center section-copy mt-4">{{ __('messages.auth.have_account') }} <a href="{{ route('login') }}">{{ __('messages.auth.login') }}</a></p>
    </div>
</div></div>
@endsection
