import { handleStatusUpdated } from '../shared/realtime';

const orderPage = document.querySelector('[data-realtime-order]');

if (orderPage && window.Echo) {
    const orderId = Number(orderPage.dataset.realtimeOrder);

    window.Echo
        .private(`orders.${orderId}`)
        .listen('.order.status.updated', (event) => {
            handleStatusUpdated(event, { notify: true, admin: false });
        });
}
