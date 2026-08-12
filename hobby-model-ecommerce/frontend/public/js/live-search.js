// public/js/live-search.js

document.addEventListener('DOMContentLoaded', function() {
    const keywordInput = document.getElementById('search-keyword');
    const resultsBox = document.getElementById('search-results-box');

    // Dừng lại nếu không tìm thấy thanh search
    if (!keywordInput || !resultsBox) return;

    function fetchSearchResults() {
        let keyword = keywordInput.value.trim();

        // Ẩn nếu gõ ít hơn 2 ký tự
        if (keyword.length < 2) {
            resultsBox.classList.add('d-none');
            return;
        }

        // Chỉ gửi keyword lên API, bỏ cái category đi
        fetch(`/api/search?keyword=${encodeURIComponent(keyword)}`)
            .then(response => {
                if (!response.ok) {
                    throw new Error('Lỗi Server: ' + response.status);
                }
                return response.text();
            })
            .then(html => {
                resultsBox.innerHTML = html;
                resultsBox.classList.remove('d-none'); 
            })
            .catch(error => {
                console.error('Lỗi khi tải kết quả tìm kiếm:', error);
                resultsBox.innerHTML = '<div class="p-3 text-danger text-center" style="font-size: 0.9rem;">⚠️ Lỗi Backend Controller!</div>';
                resultsBox.classList.remove('d-none');
            });
    }

    // Kỹ thuật Debounce
    let timeout = null;
    keywordInput.addEventListener('keyup', function() {
        clearTimeout(timeout);
        timeout = setTimeout(fetchSearchResults, 300); 
    });

    // Ẩn hộp khi click ra ngoài
    document.addEventListener('click', function(e) {
        if (!keywordInput.contains(e.target) && !resultsBox.contains(e.target)) {
            resultsBox.classList.add('d-none');
        }
    });
});