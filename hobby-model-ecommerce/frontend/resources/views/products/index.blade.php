@extends('layouts.app')
@section('title', __('messages.products.title').' — '.__('messages.brand'))
@section('content')
<header class="page-hero"><div class="container-xl"><div class="eyebrow">{{ __('messages.products.eyebrow') }}</div><h1 class="section-title">{{ __('messages.products.title') }}</h1><p class="section-copy">{{ __('messages.products.subtitle') }}</p></div></header>
<section class="section-sm">
    <div class="container-xl">
        <div class="row g-4">
            <aside class="col-lg-3 d-none d-lg-block">@include('products._filters', ['prefix' => 'desktop'])</aside>
            <div class="col-lg-9">
                <div class="catalog-toolbar">
                    <span>{{ __('messages.products.results', ['count' => $products->total()]) }}</span>
                    <button class="btn btn-ghost d-lg-none" type="button" data-bs-toggle="offcanvas" data-bs-target="#mobileFilters" aria-controls="mobileFilters"><i class="bi bi-sliders me-1" aria-hidden="true"></i>{{ __('messages.products.filters') }}</button>
                </div>
                @if($products->isEmpty())
                    <x-empty-state icon="bi-search" :title="__('messages.products.empty')" :message="__('messages.products.empty_hint')" :action="__('messages.common.clear_filters')" :href="route('products.index')" />
                @else
                    <div class="row g-3 g-lg-4">@foreach($products as $product)<div class="col-6 col-xl-4"><x-product-card :product="$product" /></div>@endforeach</div>
                    <div class="mt-5">{{ $products->links() }}</div>
                @endif
            </div>
        </div>
    </div>
</section>
<div class="offcanvas offcanvas-start" tabindex="-1" id="mobileFilters" aria-labelledby="mobileFiltersTitle">
    <div class="offcanvas-header"><h2 class="h5 mb-0" id="mobileFiltersTitle">{{ __('messages.products.filters') }}</h2><button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="{{ __('messages.common.close') }}"></button></div>
    <div class="offcanvas-body">@include('products._filters', ['prefix' => 'mobile'])</div>
</div>
@endsection
