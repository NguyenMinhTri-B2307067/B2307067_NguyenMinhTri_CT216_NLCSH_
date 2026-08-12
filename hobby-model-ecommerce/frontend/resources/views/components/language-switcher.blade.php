<div class="language-switch" role="group" aria-label="{{ __('messages.common.language') }}">
    <button type="button" data-language="vi" class="{{ app()->getLocale() === 'vi' ? 'active' : '' }}" aria-pressed="{{ app()->getLocale() === 'vi' ? 'true' : 'false' }}">VI</button>
    <button type="button" data-language="en" class="{{ app()->getLocale() === 'en' ? 'active' : '' }}" aria-pressed="{{ app()->getLocale() === 'en' ? 'true' : 'false' }}">EN</button>
</div>
