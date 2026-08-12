const config = window.realtimeConfig ?? {
    statuses: {},
    messages: {},
};

export const interpolate = (template, values) => Object.entries(values).reduce(
    (message, [key, value]) => message.replaceAll(`:${key}`, value ?? ''),
    template ?? '',
);

export const statusLabel = (status) => config.statuses?.[status] ?? status;

export const formatDateTime = (value) => {
    if (!value) return '';

    return new Intl.DateTimeFormat(config.locale === 'en' ? 'en-US' : 'vi-VN', {
        dateStyle: 'short',
        timeStyle: 'short',
    }).format(new Date(value));
};

export const formatCurrency = (value) => new Intl.NumberFormat(
    config.locale === 'en' ? 'en-US' : 'vi-VN',
    {
        style: 'currency',
        currency: 'VND',
        maximumFractionDigits: 0,
    },
).format(Number(value));

export const showRealtimeToast = (message, url = null) => {
    let zone = document.querySelector('[data-realtime-toasts]');

    if (!zone) {
        zone = document.createElement('div');
        zone.className = 'realtime-toast-zone';
        zone.dataset.realtimeToasts = '';
        zone.setAttribute('aria-live', 'polite');
        document.body.append(zone);
    }

    const toast = document.createElement('div');
    toast.className = 'realtime-toast';

    const icon = document.createElement('span');
    icon.className = 'realtime-toast-icon';
    icon.innerHTML = '<i class="bi bi-bell" aria-hidden="true"></i>';

    const content = document.createElement('div');
    content.className = 'realtime-toast-content';

    const copy = document.createElement('strong');
    copy.textContent = message;
    content.append(copy);

    if (url) {
        const link = document.createElement('a');
        link.href = url;
        link.textContent = config.messages?.viewOrder ?? 'View order';
        content.append(link);
    }

    const close = document.createElement('button');
    close.type = 'button';
    close.className = 'realtime-toast-close';
    close.setAttribute('aria-label', 'Close');
    close.innerHTML = '<i class="bi bi-x-lg" aria-hidden="true"></i>';
    close.addEventListener('click', () => toast.remove());

    toast.append(icon, content, close);
    zone.prepend(toast);
    window.setTimeout(() => toast.remove(), 7000);
};

const updateStatus = ({ id, status }) => {
    document.querySelectorAll(`[data-order-id="${Number(id)}"] [data-order-status]`).forEach((pill) => {
        [...pill.classList]
            .filter((className) => className.startsWith('status-'))
            .forEach((className) => pill.classList.remove(className));

        pill.classList.add(`status-${status}`);
        pill.textContent = statusLabel(status);
    });
};

const appendTimeline = ({ id, status, changed_at: changedAt }) => {
    document.querySelectorAll(`[data-order-timeline][data-order-id="${Number(id)}"]`).forEach((timeline) => {
        if (timeline.querySelector(`[data-timeline-status="${status}"]`)) return;

        const item = document.createElement('div');
        item.className = 'timeline-item is-new';
        item.dataset.timelineStatus = status;

        const title = document.createElement('strong');
        title.textContent = statusLabel(status);

        const date = document.createElement('small');
        date.className = 'd-block text-secondary';
        date.textContent = formatDateTime(changedAt);

        item.append(title, date);
        timeline.append(item);
    });
};

export const handleStatusUpdated = (event, { notify = true, admin = false } = {}) => {
    updateStatus(event);
    appendTimeline(event);

    if (!notify) return;

    showRealtimeToast(interpolate(config.messages?.statusUpdated, {
        code: event.order_code,
        status: statusLabel(event.status),
    }), admin ? event.admin_url : null);
};

export const realtimeConfig = config;
