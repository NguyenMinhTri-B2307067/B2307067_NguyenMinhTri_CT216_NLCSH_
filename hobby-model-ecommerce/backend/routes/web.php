<?php

/*
|--------------------------------------------------------------------------
| Web route composition
|--------------------------------------------------------------------------
|
| Mỗi khu vực của hệ thống được quản lý trong một tệp riêng. Các tệp này
| vẫn chạy trong middleware "web" để giữ nguyên session, CSRF và locale.
|
*/

require __DIR__.'/storefront.php';
require __DIR__.'/admin.php';
require __DIR__.'/api.php';
