@props(['label', 'value', 'icon' => 'bi-graph-up', 'tone' => 'blue'])
<article {{ $attributes->merge(['class' => 'stat-card surface']) }}>
    <span class="stat-icon stat-{{ $tone }}"><i class="bi {{ $icon }}" aria-hidden="true"></i></span>
    <div><small>{{ $label }}</small><strong>{{ $value }}</strong></div>
</article>
