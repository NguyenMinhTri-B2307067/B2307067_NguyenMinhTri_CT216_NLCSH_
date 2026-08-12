<!doctype html>
<html lang="{{ app()->getLocale() }}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="csrf-token" content="{{ csrf_token() }}">
    <title>@yield('title', __('messages.brand'))</title>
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
        window.liveSearchConfig = {{ Illuminate\Support\Js::from([
            'locale' => app()->getLocale(),
            'messages' => [
                'loading' => __('messages.live_search.loading'),
                'noResults' => __('messages.live_search.no_results'),
                'viewAll' => __('messages.live_search.view_all'),
                'error' => __('messages.live_search.error'),
            ],
        ]) }};
    </script>
    @vite('resources/js/storefront.js')
    @stack('styles')
</head>
<body data-app-area="storefront">
<a class="skip-link" href="#main-content">{{ __('messages.common.skip_content') }}</a>
<header class="site-header sticky-top">
    <nav class="navbar navbar-expand-xl" aria-label="{{ __('messages.common.main_navigation') }}">
        <div class="container-xl">
            <a class="navbar-brand brand-mark" href="{{ route('home') }}" aria-label="{{ __('messages.brand') }}">
                <span aria-hidden="true"><i class="bi bi-stars"></i></span>{{ __('messages.brand') }}
            </a>

            <div class="d-flex align-items-center gap-2 order-xl-3">
                @auth
                    <a class="header-icon" href="{{ route('cart.index') }}" aria-label="{{ __('messages.nav.cart') }}">
                        <i class="bi bi-bag" aria-hidden="true"></i>
                        <span class="cart-count">{{ auth()->user()->cart?->items()->sum('quantity') ?? 0 }}</span>
                    </a>
                    <a class="avatar-link d-none d-sm-grid" href="{{ route('profile.show') }}" aria-label="{{ __('messages.nav.profile') }}">{{ mb_strtoupper(mb_substr(auth()->user()->name, 0, 1)) }}</a>
                @endauth
                <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav" aria-controls="mainNav" aria-expanded="false" aria-label="{{ __('messages.common.toggle_navigation') }}">
                    <i class="bi bi-list" aria-hidden="true"></i>
                </button>
            </div>

            <div class="collapse navbar-collapse order-xl-2" id="mainNav">
                <ul class="navbar-nav ms-xl-3 flex-shrink-0">
                    <li class="nav-item"><a class="nav-link {{ request()->routeIs('home') ? 'active' : '' }}" href="{{ route('home') }}">{{ __('messages.nav.home') }}</a></li>
                    <li class="nav-item"><a class="nav-link {{ request()->routeIs('products.*') ? 'active' : '' }}" href="{{ route('products.index') }}">{{ __('messages.nav.products') }}</a></li>
                    <li class="nav-item"><a class="nav-link {{ request()->routeIs('pc-builder.*') ? 'active' : '' }}" href="{{ route('pc-builder.index') }}">{{ __('messages.nav.builder') }}</a></li>
                    @auth
                        <li class="nav-item"><a class="nav-link {{ request()->routeIs('orders.*') ? 'active' : '' }}" href="{{ route('orders.index') }}">{{ __('messages.nav.orders') }}</a></li>
                        @if(auth()->user()->isAdmin())<li class="nav-item"><a class="nav-link" href="{{ route('admin.dashboard') }}">{{ __('messages.nav.admin') }}</a></li>@endif
                    @endauth
                </ul>
                <form action="{{ route('products.index') }}" class="header-search header-search-desktop d-none d-xl-flex" role="search" data-live-search data-search-endpoint="{{ route('api.search') }}">
                    <i class="bi bi-search" aria-hidden="true"></i>
                    <label class="visually-hidden" for="desktop-global-search">{{ __('messages.common.search') }}</label>
                    <input id="desktop-global-search" name="search" value="{{ request('search') }}" placeholder="{{ __('messages.nav.search') }}" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="desktop-search-suggestions" data-live-search-input>
                    <button type="submit">{{ __('messages.common.search') }}</button>
                    <div class="live-search-dropdown" id="desktop-search-suggestions" role="listbox" aria-label="{{ __('messages.live_search.result_label') }}" data-live-search-results hidden></div>
                </form>
                <div class="nav-actions">
                    <x-language-switcher />
                    @auth
                        <a class="account-link" href="{{ route('profile.show') }}"><i class="bi bi-person" aria-hidden="true"></i>{{ __('messages.nav.profile') }}</a>
                    @else
                        <a class="btn btn-ghost btn-sm" href="{{ route('login') }}">{{ __('messages.nav.login') }}</a>
                        <a class="btn btn-primary btn-sm" href="{{ route('register') }}">{{ __('messages.nav.register') }}</a>
                    @endauth
                </div>
            </div>
        </div>
    </nav>
    <div class="header-search-wrap d-xl-none">
        <div class="container-xl">
            <form action="{{ route('products.index') }}" class="header-search" role="search" data-live-search data-search-endpoint="{{ route('api.search') }}">
                <i class="bi bi-search" aria-hidden="true"></i>
                <label class="visually-hidden" for="mobile-global-search">{{ __('messages.common.search') }}</label>
                <input id="mobile-global-search" name="search" value="{{ request('search') }}" placeholder="{{ __('messages.nav.search') }}" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="mobile-search-suggestions" data-live-search-input>
                <button type="submit">{{ __('messages.common.search') }}</button>
                <div class="live-search-dropdown" id="mobile-search-suggestions" role="listbox" aria-label="{{ __('messages.live_search.result_label') }}" data-live-search-results hidden></div>
            </form>
        </div>
    </div>
</header>

<main id="main-content">
    <div class="toast-zone container-xl" aria-live="polite">
        @if(session('success'))<div class="alert alert-success elite-alert" role="status"><i class="bi bi-check-circle" aria-hidden="true"></i><span>{{ session('success') }}</span></div>@endif
        @if($errors->any())<div class="alert alert-danger elite-alert" role="alert"><i class="bi bi-exclamation-circle" aria-hidden="true"></i><div>@foreach($errors->all() as $error)<div>{{ $error }}</div>@endforeach</div></div>@endif
    </div>
    @yield('content')
</main>

<footer class="site-footer">
    <div class="container-xl footer-grid">
        <div>
            <div class="brand-mark"><span aria-hidden="true"><i class="bi bi-stars"></i></span>{{ __('messages.brand') }}</div>
            <p>{{ __('messages.footer.tagline') }}</p>
        </div>
        <nav class="footer-links" aria-label="{{ __('messages.common.footer_navigation') }}">
            <a href="{{ route('products.index') }}">{{ __('messages.nav.products') }}</a>
            <a href="{{ route('pc-builder.index') }}">{{ __('messages.nav.builder') }}</a>
            @auth<a href="{{ route('orders.index') }}">{{ __('messages.nav.orders') }}</a>@endauth
            <a href="mailto:support@elitecollect.test">{{ __('messages.footer.support') }}</a>
        </nav>
    </div>
    <div class="container-xl footer-bottom">© {{ date('Y') }} {{ __('messages.footer.copyright') }}</div>
</footer>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
document.querySelectorAll('[data-language]').forEach((button) => button.addEventListener('click', async () => {
    if (button.classList.contains('active')) return;
    button.disabled = true;
    button.closest('.language-switch')?.classList.add('is-loading');
    try {
        const response = await fetch(@json(route('locale.update')), {
            method: 'POST',
            headers: {'Content-Type': 'application/json', 'Accept': 'application/json', 'X-CSRF-TOKEN': document.querySelector('meta[name="csrf-token"]').content},
            body: JSON.stringify({language: button.dataset.language})
        });
        if (response.ok) window.location.reload();
    } finally {
        button.disabled = false;
        button.closest('.language-switch')?.classList.remove('is-loading');
    }
}));

document.querySelectorAll('form[data-loading]').forEach((form) => form.addEventListener('submit', () => {
    const button = form.querySelector('button[type="submit"], button:not([type])');
    if (!button) return;
    button.classList.add('is-loading');
    button.setAttribute('aria-busy', 'true');
}));
</script>
@stack('scripts')
</body>
</html>
