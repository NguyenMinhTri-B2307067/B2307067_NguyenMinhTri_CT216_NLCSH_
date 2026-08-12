<nav class="admin-nav" aria-label="{{ __('messages.admin.workspace') }}">
    <a class="{{ request()->routeIs('admin.dashboard') ? 'active' : '' }}" href="{{ route('admin.dashboard') }}"><i class="bi bi-grid-1x2"></i><span>{{ __('messages.admin.dashboard') }}</span></a>
    <a class="{{ request()->routeIs('admin.products.*') ? 'active' : '' }}" href="{{ route('admin.products.index') }}"><i class="bi bi-box-seam"></i><span>{{ __('messages.admin.products') }}</span></a>
    <a class="{{ request()->routeIs('admin.catalog.*') ? 'active' : '' }}" href="{{ route('admin.catalog.index') }}"><i class="bi bi-tags"></i><span>{{ __('messages.admin.catalog') }}</span></a>
    <a class="{{ request()->routeIs('admin.orders.*') ? 'active' : '' }}" href="{{ route('admin.orders.index') }}"><i class="bi bi-receipt"></i><span>{{ __('messages.admin.orders') }}</span></a>
    <a class="{{ request()->routeIs('admin.customers.*') ? 'active' : '' }}" href="{{ route('admin.customers.index') }}"><i class="bi bi-people"></i><span>{{ __('messages.admin.customers') }}</span></a>
    <a class="{{ request()->routeIs('admin.automation.*') ? 'active' : '' }}" href="{{ route('admin.automation.index') }}"><i class="bi bi-send"></i><span>{{ __('messages.admin.automation') }}</span></a>
</nav>
