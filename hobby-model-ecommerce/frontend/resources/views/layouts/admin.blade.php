<!doctype html>
<html lang="{{ app()->getLocale() }}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="csrf-token" content="{{ csrf_token() }}">
    <title>@yield('title', __('messages.admin.dashboard')) — {{ __('messages.brand') }}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
    <link rel="stylesheet" href="{{ asset('css/style.css') }}">
    <script>
        window.realtimeConfig = {{ Illuminate\Support\Js::from([
            'locale' => app()->getLocale(),
            'statuses' => collect(\App\Models\Order::STATUSES)->mapWithKeys(fn ($status) => [$status => __('messages.status.'.$status)]),
            'messages' => [
                'newOrder' => __('messages.realtime.new_order'),
                'statusUpdated' => __('messages.realtime.status_updated'),
                'viewOrder' => __('messages.realtime.view_order'),
            ],
        ]) }};
    </script>
    @vite('resources/js/admin.js')
</head>
<body class="admin-body" data-app-area="admin" data-realtime-admin="true">
<a class="skip-link" href="#admin-content">{{ __('messages.common.skip_content') }}</a>
<aside class="admin-sidebar d-none d-lg-flex">
    <a class="brand-mark" href="{{ route('admin.dashboard') }}"><span><i class="bi bi-stars"></i></span>{{ __('messages.brand') }}</a>
    <div class="admin-label">{{ __('messages.admin.workspace') }}</div>
    @include('admin._nav')
    <div class="admin-sidebar-footer">
        <a href="{{ route('home') }}"><i class="bi bi-shop"></i>{{ __('messages.admin.back_store') }}</a>
        <a href="{{ route('profile.show') }}"><i class="bi bi-person"></i>{{ auth()->user()->name }}</a>
    </div>
</aside>

<div class="admin-shell">
    <header class="admin-topbar">
        <button class="admin-menu-btn d-lg-none" type="button" data-bs-toggle="offcanvas" data-bs-target="#adminNav" aria-controls="adminNav" aria-label="{{ __('messages.common.toggle_navigation') }}"><i class="bi bi-list"></i></button>
        <div>
            <small>{{ __('messages.admin.control_center') }}</small>
            <strong>@yield('title')</strong>
        </div>
        <div class="ms-auto d-flex align-items-center gap-3">
            <x-language-switcher />
            <a class="avatar-link" href="{{ route('profile.show') }}" aria-label="{{ __('messages.nav.profile') }}">{{ mb_strtoupper(mb_substr(auth()->user()->name, 0, 1)) }}</a>
        </div>
    </header>
    <main id="admin-content" class="admin-content">
        <div class="toast-zone" aria-live="polite">
            @if(session('success'))<div class="alert alert-success elite-alert"><i class="bi bi-check-circle"></i><span>{{ session('success') }}</span></div>@endif
            @if($errors->any())<div class="alert alert-danger elite-alert"><i class="bi bi-exclamation-circle"></i><div>@foreach($errors->all() as $error)<div>{{ $error }}</div>@endforeach</div></div>@endif
        </div>
        @yield('content')
    </main>
</div>

<div class="offcanvas offcanvas-start admin-offcanvas" tabindex="-1" id="adminNav" aria-labelledby="adminNavLabel">
    <div class="offcanvas-header">
        <div class="brand-mark" id="adminNavLabel"><span><i class="bi bi-stars"></i></span>{{ __('messages.brand') }}</div>
        <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="{{ __('messages.common.close') }}"></button>
    </div>
    <div class="offcanvas-body d-flex flex-column">
        @include('admin._nav')
        <div class="admin-sidebar-footer mt-auto">
            <a href="{{ route('home') }}"><i class="bi bi-shop"></i>{{ __('messages.admin.back_store') }}</a>
            <a href="{{ route('profile.show') }}"><i class="bi bi-person"></i>{{ auth()->user()->name }}</a>
        </div>
    </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
document.querySelectorAll('[data-language]').forEach((button) => button.addEventListener('click', async () => {
    if (button.classList.contains('active')) return;
    button.disabled = true;
    const response = await fetch(@json(route('locale.update')), {method: 'POST', headers: {'Content-Type': 'application/json', 'Accept': 'application/json', 'X-CSRF-TOKEN': document.querySelector('meta[name="csrf-token"]').content}, body: JSON.stringify({language: button.dataset.language})});
    if (response.ok) window.location.reload(); else button.disabled = false;
}));
</script>
@stack('scripts')
</body>
</html>
