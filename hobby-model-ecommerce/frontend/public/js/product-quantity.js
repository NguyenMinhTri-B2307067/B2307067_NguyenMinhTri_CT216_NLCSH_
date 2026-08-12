document.addEventListener('DOMContentLoaded', function() {
    const btnMinus = document.getElementById('btn-minus');
    const btnPlus = document.getElementById('btn-plus');
    const qtyInput = document.getElementById('qty-input');
    
    if (qtyInput && btnMinus && btnPlus) {
        // Lấy số lượng tồn kho tối đa từ attribute data-max
        const maxQty = parseInt(qtyInput.getAttribute('data-max'));

        btnPlus.addEventListener('click', function() {
            let currentVal = parseInt(qtyInput.value);
            
            // Nếu chưa chạm nóc tồn kho thì cho cộng
            if (currentVal < maxQty) {
                qtyInput.value = currentVal + 1;
            } else {
                alert('Maximum stock reached! Only ' + maxQty + ' item(s) available.');
            }
        });

        btnMinus.addEventListener('click', function() {
            let currentVal = parseInt(qtyInput.value);
            
            // Không cho phép giảm dưới 1
            if (currentVal > 1) {
                qtyInput.value = currentVal - 1;
            }
        });
    }
});