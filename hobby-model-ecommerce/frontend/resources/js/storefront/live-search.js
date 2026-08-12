import { formatCurrency } from '../shared/realtime';

const config = window.liveSearchConfig ?? {
    locale: 'vi',
    messages: {},
};

const initializeLiveSearch = (form) => {
    const input = form.querySelector('[data-live-search-input]');
    const dropdown = form.querySelector('[data-live-search-results]');
    if (!input || !dropdown) return;

    const endpoint = form.dataset.searchEndpoint;
    const cache = new Map();
    let debounceTimer = null;
    let requestController = null;
    let activeIndex = -1;

    const resultItems = () => [...dropdown.querySelectorAll('[data-search-result]')];

    const close = () => {
        dropdown.hidden = true;
        dropdown.replaceChildren();
        dropdown.removeAttribute('aria-busy');
        input.setAttribute('aria-expanded', 'false');
        input.removeAttribute('aria-activedescendant');
        activeIndex = -1;
    };

    const open = () => {
        dropdown.hidden = false;
        input.setAttribute('aria-expanded', 'true');
    };

    const renderMessage = (message, icon, className = '') => {
        const state = document.createElement('div');
        state.className = `live-search-state ${className}`.trim();

        const stateIcon = document.createElement('i');
        stateIcon.className = `bi ${icon}`;
        stateIcon.setAttribute('aria-hidden', 'true');

        const copy = document.createElement('span');
        copy.textContent = message;
        state.append(stateIcon, copy);
        dropdown.replaceChildren(state);
        open();
    };

    const setActive = (index) => {
        const items = resultItems();
        if (!items.length) return;

        activeIndex = (index + items.length) % items.length;
        items.forEach((item, itemIndex) => {
            const isActive = itemIndex === activeIndex;
            item.classList.toggle('is-active', isActive);
            item.setAttribute('aria-selected', String(isActive));
        });

        const activeItem = items[activeIndex];
        input.setAttribute('aria-activedescendant', activeItem.id);
        activeItem.scrollIntoView({ block: 'nearest' });
    };

    const renderResults = (products, keyword) => {
        dropdown.replaceChildren();
        dropdown.removeAttribute('aria-busy');
        activeIndex = -1;

        if (!products.length) {
            renderMessage(config.messages?.noResults ?? 'No matching products', 'bi-search');
            return;
        }

        const list = document.createElement('div');
        list.className = 'live-search-list';

        products.forEach((product, index) => {
            const link = document.createElement('a');
            link.id = `${dropdown.id}-result-${index}`;
            link.className = 'live-search-item';
            link.href = product.url;
            link.dataset.searchResult = '';
            link.setAttribute('role', 'option');
            link.setAttribute('aria-selected', 'false');

            const image = document.createElement('img');
            image.src = product.image_url;
            image.alt = '';
            image.width = 52;
            image.height = 52;
            image.loading = 'lazy';

            const content = document.createElement('span');
            content.className = 'live-search-content';
            const name = document.createElement('strong');
            name.textContent = product.name;
            const meta = document.createElement('small');
            meta.textContent = product.meta ?? '';
            content.append(name, meta);

            const price = document.createElement('b');
            price.textContent = formatCurrency(product.price);
            link.append(image, content, price);
            link.addEventListener('pointermove', () => setActive(index));
            link.addEventListener('focus', () => setActive(index));
            list.append(link);
        });

        const allResultsUrl = new URL(form.action, window.location.origin);
        allResultsUrl.searchParams.set('search', keyword);

        const viewAll = document.createElement('a');
        viewAll.className = 'live-search-view-all';
        viewAll.href = allResultsUrl.toString();
        viewAll.textContent = config.messages?.viewAll ?? 'View all results';

        const arrow = document.createElement('i');
        arrow.className = 'bi bi-arrow-right';
        arrow.setAttribute('aria-hidden', 'true');
        viewAll.append(arrow);
        dropdown.append(list, viewAll);
        open();
    };

    const search = async () => {
        const keyword = input.value.trim();
        if (keyword.length < 2) {
            requestController?.abort();
            close();
            return;
        }

        const cacheKey = keyword.toLocaleLowerCase();
        if (cache.has(cacheKey)) {
            renderResults(cache.get(cacheKey), keyword);
            return;
        }

        requestController?.abort();
        requestController = new AbortController();
        dropdown.setAttribute('aria-busy', 'true');
        renderMessage(config.messages?.loading ?? 'Searching...', 'bi-arrow-repeat', 'is-loading');

        try {
            const url = new URL(endpoint, window.location.origin);
            url.searchParams.set('keyword', keyword);
            const response = await fetch(url, {
                headers: { Accept: 'application/json' },
                signal: requestController.signal,
            });

            if (!response.ok) throw new Error(`Search failed: ${response.status}`);
            const products = await response.json();
            cache.set(cacheKey, products);
            renderResults(products, keyword);
        } catch (error) {
            if (error.name === 'AbortError') return;
            renderMessage(config.messages?.error ?? 'Unable to load suggestions', 'bi-exclamation-circle', 'is-error');
        }
    };

    input.addEventListener('input', () => {
        window.clearTimeout(debounceTimer);
        debounceTimer = window.setTimeout(search, 250);
    });

    input.addEventListener('focus', () => {
        if (input.value.trim().length >= 2) search();
    });

    input.addEventListener('keydown', (event) => {
        if (dropdown.hidden && !['ArrowDown', 'ArrowUp'].includes(event.key)) return;

        if (event.key === 'ArrowDown') {
            event.preventDefault();
            setActive(activeIndex + 1);
        } else if (event.key === 'ArrowUp') {
            event.preventDefault();
            setActive(activeIndex - 1);
        } else if (event.key === 'Enter' && activeIndex >= 0) {
            event.preventDefault();
            resultItems()[activeIndex]?.click();
        } else if (event.key === 'Escape') {
            event.preventDefault();
            close();
        }
    });

    document.addEventListener('pointerdown', (event) => {
        if (!form.contains(event.target)) close();
    });
};

document.querySelectorAll('[data-live-search]').forEach(initializeLiveSearch);
