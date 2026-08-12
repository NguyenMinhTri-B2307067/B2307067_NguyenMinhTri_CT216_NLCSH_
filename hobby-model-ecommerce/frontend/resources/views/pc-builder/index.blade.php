@extends('layouts.app')
@php use App\Support\Format; @endphp
@section('title', __('messages.builder.title').' — '.__('messages.brand'))
@section('content')
<header class="builder-hero">
    <div class="container-xl">
        <div class="builder-hero-grid">
            <div>
                <div class="eyebrow">{{ __('messages.builder.eyebrow') }}</div>
                <h1>{{ __('messages.builder.title') }}</h1>
                <p>{{ __('messages.builder.subtitle') }}</p>
            </div>
            <div class="builder-progress" aria-label="{{ __('messages.builder.progress') }}">
                <strong>{{ $analysis['selected_count'] }}/{{ count($componentTypes) }}</strong>
                <span>{{ __('messages.builder.selected') }}</span>
                <div><i style="width: {{ min(100, ($analysis['selected_count'] / count($componentTypes)) * 100) }}%"></i></div>
            </div>
        </div>
    </div>
</header>

<section class="section-sm">
    <div class="container-xl">
        <div class="row g-4 align-items-start">
            <div class="col-lg-8">
                <form method="get" action="{{ route('pc-builder.index') }}" id="pc-builder-form">
                    <div class="builder-slots">
                        @foreach($componentTypes as $type => $meta)
                            @php($product = $selected->get($type))
                            <article class="builder-slot {{ $product ? 'is-selected' : '' }}">
                                <div class="builder-slot-icon"><i class="bi {{ $meta['icon'] }}" aria-hidden="true"></i></div>
                                <div class="builder-slot-main">
                                    <div class="builder-slot-head">
                                        <div>
                                            <h2>{{ __('messages.builder.components.'.$type) }}</h2>
                                            <span>{{ $meta['required'] ? __('messages.builder.required') : __('messages.builder.optional') }}</span>
                                        </div>
                                        @if($product)<strong class="builder-slot-price">{{ Format::currency($product->current_price) }}</strong>@endif
                                    </div>
                                    <label class="visually-hidden" for="builder-{{ $type }}">{{ __('messages.builder.choose', ['component' => __('messages.builder.components.'.$type)]) }}</label>
                                    <select class="form-select builder-select" id="builder-{{ $type }}" name="{{ $type }}">
                                        <option value="">{{ __('messages.builder.choose', ['component' => __('messages.builder.components.'.$type)]) }}</option>
                                        @foreach($components->get($type, collect()) as $option)
                                            <option value="{{ $option->id }}" @selected($product?->id === $option->id)>
                                                {{ $option->localized_name }} — {{ Format::currency($option->current_price) }}
                                            </option>
                                        @endforeach
                                    </select>
                                    @if($product)
                                        <div class="builder-selection">
                                            <img src="{{ $product->image_url }}" alt="" width="64" height="64">
                                            <div><strong>{{ $product->localized_name }}</strong><small>{{ collect([$product->socket, $product->memory_type, $product->form_factor, $product->wattage ? $product->wattage.'W' : null])->filter()->join(' · ') }}</small></div>
                                            <a href="{{ route('products.show', $product->slug) }}">{{ __('messages.common.view') }}</a>
                                        </div>
                                    @endif
                                </div>
                            </article>
                        @endforeach
                    </div>
                    <div class="d-flex flex-wrap gap-2 mt-3">
                        <button class="btn btn-primary" type="submit"><i class="bi bi-shield-check me-2"></i>{{ __('messages.builder.check') }}</button>
                        @if($selected->isNotEmpty())<a class="btn btn-ghost" href="{{ route('pc-builder.index') }}">{{ __('messages.builder.reset') }}</a>@endif
                    </div>
                </form>
            </div>

            <aside class="col-lg-4">
                <div class="surface builder-summary">
                    <div class="builder-summary-head"><div><span>{{ __('messages.builder.summary') }}</span><h2>{{ __('messages.builder.your_build') }}</h2></div><i class="bi bi-pc-display-horizontal"></i></div>

                    @if($selected->isEmpty())
                        <div class="builder-empty"><i class="bi bi-boxes"></i><p>{{ __('messages.builder.empty') }}</p></div>
                    @else
                        <div class="builder-summary-list">
                            @foreach($selected as $type => $product)
                                <div><span>{{ __('messages.builder.components.'.$type) }}</span><strong>{{ $product->localized_name }}</strong></div>
                            @endforeach
                        </div>
                    @endif

                    @if($analysis['missing']->isNotEmpty())
                        <div class="builder-state state-warning"><i class="bi bi-exclamation-circle"></i><div><strong>{{ __('messages.builder.incomplete') }}</strong><span>{{ $analysis['missing']->map(fn ($type) => __('messages.builder.components.'.$type))->join(', ') }}</span></div></div>
                    @elseif($analysis['compatible'])
                        <div class="builder-state state-success"><i class="bi bi-check-circle"></i><div><strong>{{ __('messages.builder.compatible') }}</strong><span>{{ __('messages.builder.compatible_copy') }}</span></div></div>
                    @endif

                    @foreach($analysis['issues'] as $issue)
                        <div class="builder-state state-danger"><i class="bi bi-x-circle"></i><div><strong>{{ __('messages.builder.conflict') }}</strong><span>{{ $issue['message'] }}</span></div></div>
                    @endforeach

                    <div class="builder-power"><span>{{ __('messages.builder.estimated_power') }}</span><strong>{{ $analysis['required_wattage'] }}W</strong></div>
                    <div class="builder-total"><span>{{ __('messages.common.total') }}</span><strong>{{ Format::currency($analysis['total']) }}</strong></div>

                    @auth
                        <form method="post" action="{{ route('pc-builder.cart') }}" data-loading>
                            @csrf
                            @foreach($selected as $type => $product)<input type="hidden" name="components[{{ $type }}]" value="{{ $product->id }}">@endforeach
                            <button class="btn btn-primary w-100" type="submit" @disabled(!$analysis['complete'] || !$analysis['compatible'])><i class="bi bi-bag-plus me-2"></i>{{ __('messages.builder.add_all') }}</button>
                        </form>
                    @else
                        <a class="btn btn-primary w-100" href="{{ route('login') }}"><i class="bi bi-person me-2"></i>{{ __('messages.builder.login_to_add') }}</a>
                    @endauth
                    <p class="builder-note"><i class="bi bi-info-circle"></i>{{ __('messages.builder.note') }}</p>
                </div>
            </aside>
        </div>
    </div>
</section>
@endsection
