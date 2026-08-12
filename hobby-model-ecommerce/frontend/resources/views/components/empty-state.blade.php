@props(['icon' => 'bi-inbox', 'title', 'message' => null, 'action' => null, 'href' => null])
<div {{ $attributes->merge(['class' => 'empty-state surface']) }}>
    <span class="empty-icon"><i class="bi {{ $icon }}" aria-hidden="true"></i></span>
    <h2>{{ $title }}</h2>
    @if($message)<p>{{ $message }}</p>@endif
    @if($action && $href)<a class="btn btn-primary" href="{{ $href }}">{{ $action }}</a>@endif
</div>
