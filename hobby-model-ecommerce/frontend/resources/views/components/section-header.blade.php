@props(['title', 'description' => null, 'href' => null, 'action' => null])
<div {{ $attributes->merge(['class' => 'section-head']) }}>
    <div><h2 class="section-title">{{ $title }}</h2>@if($description)<p class="section-copy">{{ $description }}</p>@endif</div>
    @if($href && $action)<a class="section-link" href="{{ $href }}">{{ $action }} <i class="bi bi-arrow-right" aria-hidden="true"></i></a>@endif
</div>
