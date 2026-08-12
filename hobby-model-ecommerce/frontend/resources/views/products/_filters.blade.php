@php($prefix = $prefix ?? 'filter')
<form class="surface filter-panel" method="get" action="{{ route('products.index') }}">
    <h2 class="filter-title"><i class="bi bi-sliders" aria-hidden="true"></i>{{ __('messages.products.filters') }}</h2>
    <div class="mb-3">
        <label class="form-label" for="{{ $prefix }}-search">{{ __('messages.common.search') }}</label>
        <input id="{{ $prefix }}-search" class="form-control" name="search" value="{{ request('search') }}" placeholder="{{ __('messages.nav.search') }}">
    </div>
    <div class="mb-3">
        <label class="form-label" for="{{ $prefix }}-category">{{ __('messages.products.category') }}</label>
        <select id="{{ $prefix }}-category" class="form-select" name="category"><option value="">{{ __('messages.common.all') }}</option>@foreach($categories as $category)<option value="{{ $category->slug }}" @selected(request('category') === $category->slug)>{{ $category->localized_name }}</option>@endforeach</select>
    </div>
    <div class="mb-3">
        <label class="form-label" for="{{ $prefix }}-brand">{{ __('messages.products.brand') }}</label>
        <select id="{{ $prefix }}-brand" class="form-select" name="brand"><option value="">{{ __('messages.common.all') }}</option>@foreach($brands as $brand)<option value="{{ $brand->slug }}" @selected(request('brand') === $brand->slug)>{{ $brand->name }}</option>@endforeach</select>
    </div>
    <div class="mb-3">
        <label class="form-label" for="{{ $prefix }}-socket">{{ __('messages.products.socket') }}</label>
        <select id="{{ $prefix }}-socket" class="form-select" name="socket"><option value="">{{ __('messages.common.all') }}</option>@foreach($sockets as $socket)<option value="{{ $socket }}" @selected(request('socket') === $socket)>{{ $socket }}</option>@endforeach</select>
    </div>
    <div class="row g-2 mb-3">
        <div class="col-6"><label class="form-label" for="{{ $prefix }}-memory">{{ __('messages.products.memory_type') }}</label><select id="{{ $prefix }}-memory" class="form-select" name="memory_type"><option value="">{{ __('messages.common.all') }}</option>@foreach($memoryTypes as $memoryType)<option value="{{ $memoryType }}" @selected(request('memory_type') === $memoryType)>{{ $memoryType }}</option>@endforeach</select></div>
        <div class="col-6"><label class="form-label" for="{{ $prefix }}-factor">{{ __('messages.products.form_factor') }}</label><select id="{{ $prefix }}-factor" class="form-select" name="form_factor"><option value="">{{ __('messages.common.all') }}</option>@foreach($formFactors as $formFactor)<option value="{{ $formFactor }}" @selected(request('form_factor') === $formFactor)>{{ $formFactor }}</option>@endforeach</select></div>
    </div>
    <div class="row g-2 mb-3">
        <div class="col-6"><label class="form-label" for="{{ $prefix }}-min">{{ __('messages.products.price_min') }}</label><input id="{{ $prefix }}-min" type="number" min="0" class="form-control" name="price_min" value="{{ request('price_min') }}"></div>
        <div class="col-6"><label class="form-label" for="{{ $prefix }}-max">{{ __('messages.products.price_max') }}</label><input id="{{ $prefix }}-max" type="number" min="0" class="form-control" name="price_max" value="{{ request('price_max') }}"></div>
    </div>
    <div class="form-check mb-3"><input class="form-check-input" type="checkbox" value="1" name="in_stock" id="{{ $prefix }}-stock" @checked(request('in_stock'))><label class="form-check-label" for="{{ $prefix }}-stock">{{ __('messages.products.in_stock') }}</label></div>
    <div class="mb-4">
        <label class="form-label" for="{{ $prefix }}-sort">{{ __('messages.products.sort') }}</label>
        <select id="{{ $prefix }}-sort" class="form-select" name="sort">@foreach(['newest','price_asc','price_desc','best_selling'] as $sort)<option value="{{ $sort }}" @selected(request('sort', 'newest') === $sort)>{{ __('messages.products.'.$sort) }}</option>@endforeach</select>
    </div>
    <button class="btn btn-primary w-100" type="submit">{{ __('messages.common.apply_filters') }}</button>
    @if(request()->hasAny(['search','category','brand','socket','memory_type','form_factor','price_min','price_max','in_stock','sort']))<a class="btn btn-ghost w-100 mt-2" href="{{ route('products.index') }}">{{ __('messages.common.clear_filters') }}</a>@endif
</form>
