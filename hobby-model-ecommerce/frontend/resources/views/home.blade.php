@extends('layouts.app')
@section('title', __('messages.brand').' — '.__('messages.home.title'))
@section('content')
@php($heroProduct = $availableProducts->get(2) ?: $recommendedProducts->first() ?: $availableProducts->first())
<section class="hero">
    <div class="container-xl">
        <div class="hero-panel">
            <div class="row align-items-center g-4 h-100">
                <div class="col-lg-7">
                    <div class="hero-copy-block">
                        <div class="eyebrow">{{ __('messages.home.eyebrow') }}</div>
                        <h1 class="display-title">{{ __('messages.home.title') }}</h1>
                        <p class="hero-copy">{{ __('messages.home.subtitle') }}</p>
                        <div class="d-flex flex-wrap gap-2 mt-3">
                            <a class="btn btn-primary btn-lg px-4" href="{{ route('pc-builder.index') }}"><i class="bi bi-pc-display-horizontal me-2"></i>{{ __('messages.home.build_pc') }}</a>
                            <a class="btn btn-ghost btn-lg px-4" href="{{ route('products.index') }}">{{ __('messages.home.shop') }} <i class="bi bi-arrow-right ms-2" aria-hidden="true"></i></a>
                        </div>
                        <div class="benefit-strip" aria-label="{{ __('messages.home.benefits') }}">
                            <div class="benefit"><i class="bi bi-patch-check-fill" aria-hidden="true"></i>{{ __('messages.home.benefit_authentic') }}</div>
                            <div class="benefit"><i class="bi bi-box-seam-fill" aria-hidden="true"></i>{{ __('messages.home.benefit_shipping') }}</div>
                            <div class="benefit"><i class="bi bi-gem" aria-hidden="true"></i>{{ __('messages.home.benefit_loyalty') }}</div>
                        </div>
                    </div>
                </div>
                @if($heroProduct)
                    <div class="col-lg-5">
                        <a class="hero-product" href="{{ route('products.show', $heroProduct->slug) }}" aria-label="{{ $heroProduct->localized_name }}">
                            <img src="{{ $heroProduct->image_url }}" alt="{{ $heroProduct->localized_name }}">
                            <span class="hero-product-label"><small>{{ $heroProduct->brand?->name }}</small><strong>{{ $heroProduct->localized_name }}</strong></span>
                        </a>
                    </div>
                @endif
            </div>
        </div>
    </div>
</section>

<section class="section">
    <div class="container-xl">
        <x-section-header :title="__('messages.home.categories')" :description="__('messages.home.categories_copy')" :href="route('products.index')" :action="__('messages.home.view_all')" />
        <div class="row g-3 g-lg-4">
            @foreach($categories as $category)
                <div class="col-12 col-md-6 col-lg-4">
                    <a class="category-card surface" href="{{ route('products.index', ['category' => $category->slug]) }}">
                        <div class="category-image"><img src="{{ $category->image_url ?: 'https://images.unsplash.com/photo-1612036782180-6f0b6cd846fe?auto=format&fit=crop&w=900&q=80' }}" alt="{{ $category->localized_name }}" loading="lazy"></div>
                        <div class="category-body"><small>{{ __('messages.products.results', ['count' => $category->products_count]) }}</small><h3>{{ $category->localized_name }}</h3></div>
                    </a>
                </div>
            @endforeach
        </div>
    </div>
</section>

<section class="section pt-0">
    <div class="container-xl">
        <x-section-header :title="__('messages.home.new_arrivals')" :description="__('messages.home.new_arrivals_copy')" :href="route('products.index')" :action="__('messages.home.view_all')" />
        <div class="row g-3 g-lg-4">@foreach($availableProducts as $product)<div class="col-6 col-lg-3"><x-product-card :product="$product" /></div>@endforeach</div>
    </div>
</section>

@if($recommendedProducts->isNotEmpty())
<section class="section pt-0">
    <div class="container-xl">
        <x-section-header :title="__('messages.home.recommended')" :description="__('messages.home.recommended_copy')" />
        <div class="row g-3 g-lg-4">@foreach($recommendedProducts as $product)<div class="col-6 col-lg-3"><x-product-card :product="$product" /></div>@endforeach</div>
    </div>
</section>
@endif

<section class="section pt-0">
    <div class="container-xl">
        <div class="loyalty-banner">
            <div class="row align-items-center g-4">
                <div class="col-lg-8"><div class="eyebrow">{{ __('messages.home.rewards') }}</div><h2 class="section-title">{{ __('messages.home.loyalty_title') }}</h2><p class="section-copy">{{ __('messages.home.loyalty_text') }}</p></div>
                <div class="col-lg-4 text-lg-end"><a href="{{ auth()->check() ? route('profile.show') : route('register') }}" class="btn btn-primary">{{ __('messages.home.join') }}</a></div>
            </div>
        </div>
    </div>
</section>
@endsection
