@extends('layouts.app')
@section('title', __('messages.auth.forgot_title'))
@section('content')
<div class="auth-shell"><div class="auth-card compact surface"><div class="empty-icon mb-3"><i class="bi bi-key"></i></div><h1>{{ __('messages.auth.forgot_title') }}</h1><p class="section-copy">{{ __('messages.auth.forgot_hint') }}</p><form method="post" action="{{ route('password.email') }}" class="mt-4" data-loading>@csrf<label class="form-label" for="forgot-email">{{ __('messages.auth.email') }}</label><input id="forgot-email" class="form-control mb-3" type="email" name="email" value="{{ old('email') }}" autocomplete="email" required><button class="btn btn-primary w-100" type="submit">{{ __('messages.auth.send_reset') }}</button><a class="btn btn-ghost w-100 mt-2" href="{{ route('login') }}">{{ __('messages.common.back') }}</a></form></div></div>
@endsection
