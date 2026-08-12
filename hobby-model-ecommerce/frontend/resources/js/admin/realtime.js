import {
    formatCurrency,
    formatDateTime,
    handleStatusUpdated,
    interpolate,
    realtimeConfig,
    showRealtimeToast,
    statusLabel,
} from '../shared/realtime';

const prependRecentOrder = (event) => {
    const tbody = document.querySelector('[data-recent-orders]');
    const template = document.querySelector('#recent-order-row-template');

    if (!tbody || !template) return;

    const orderId = Number(event.id);
    if (tbody.querySelector(`[data-order-id="${orderId}"]`)) return;

    const row = template.content.firstElementChild.cloneNode(true);
    row.dataset.orderId = orderId;
    row.querySelector('[data-new-order-code]').textContent = event.order_code ?? '';
    row.querySelector('[data-new-order-customer]').textContent = event.customer_name ?? '';
    row.querySelector('[data-new-order-email]').textContent = event.customer_email ?? '';
    row.querySelector('[data-new-order-total]').textContent = formatCurrency(event.total);

    const status = row.querySelector('[data-order-status]');
    status.textContent = statusLabel(event.status);
    status.classList.add(`status-${event.status}`);
    row.querySelector('[data-new-order-link]').href = event.admin_url;

    tbody.prepend(row);
    document.querySelector('[data-recent-orders-table]')?.classList.remove('d-none');
    document.querySelector('[data-recent-orders-empty]')?.classList.add('d-none');

    const rows = tbody.querySelectorAll('tr');
    if (rows.length > 8) rows[rows.length - 1].remove();
};

const prependAdminOrder = (event) => {
    const list = document.querySelector('[data-admin-orders-list]');
    const tbody = document.querySelector('[data-admin-orders]');
    const template = document.querySelector('#admin-order-row-template');

    if (!list || !tbody || !template || Number(list.dataset.currentPage) !== 1) return;

    const currentStatus = list.dataset.currentStatus ?? '';
    const currentSearch = (list.dataset.currentSearch ?? '').trim().toLocaleLowerCase();
    const searchableText = [event.order_code, event.customer_name, event.customer_email]
        .filter(Boolean)
        .join(' ')
        .toLocaleLowerCase();

    if (currentStatus && currentStatus !== event.status) return;
    if (currentSearch && !searchableText.includes(currentSearch)) return;

    const orderId = Number(event.id);
    if (tbody.querySelector(`[data-order-id="${orderId}"]`)) return;

    const row = template.content.firstElementChild.cloneNode(true);
    row.dataset.orderId = orderId;
    row.querySelector('[data-new-order-code]').textContent = event.order_code ?? '';
    row.querySelector('[data-new-order-customer]').textContent = event.customer_name ?? '';
    row.querySelector('[data-new-order-email]').textContent = event.customer_email ?? '';
    row.querySelector('[data-new-order-date]').textContent = formatDateTime(event.created_at);
    row.querySelector('[data-new-order-total]').textContent = formatCurrency(event.total);

    const status = row.querySelector('[data-order-status]');
    status.textContent = statusLabel(event.status);
    status.classList.add(`status-${event.status}`);
    row.querySelector('[data-new-order-link]').href = event.admin_url;

    tbody.prepend(row);
    document.querySelector('[data-admin-orders-table]')?.classList.remove('d-none');
    document.querySelector('[data-admin-orders-empty]')?.classList.add('d-none');

    const rows = tbody.querySelectorAll('tr');
    const pageSize = Number(list.dataset.pageSize) || 15;
    if (rows.length > pageSize) rows[rows.length - 1].remove();
};

if (document.body.dataset.realtimeAdmin === 'true' && window.Echo) {
    window.Echo
        .private('admins')
        .listen('.order.created', (event) => {
            const metric = document.querySelector('[data-metric-orders] strong');
            if (metric) {
                metric.textContent = String(Number(metric.textContent.replace(/\D/g, '')) + 1);
            }

            prependRecentOrder(event);
            prependAdminOrder(event);
            showRealtimeToast(interpolate(realtimeConfig.messages?.newOrder, {
                code: event.order_code,
            }), event.admin_url);
        })
        .listen('.order.status.updated', (event) => {
            handleStatusUpdated(event, { notify: true, admin: true });
        });
}
