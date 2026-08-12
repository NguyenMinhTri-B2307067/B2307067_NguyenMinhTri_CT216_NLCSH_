<?php

$vi = require __DIR__.'/../vi/messages.php';

$messages = array_replace_recursive($vi, [
    'nav' => ['home' => 'Home', 'products' => 'Components', 'builder' => 'Build PC', 'orders' => 'Orders', 'profile' => 'Account', 'cart' => 'Cart', 'admin' => 'Admin', 'login' => 'Log in', 'register' => 'Register', 'logout' => 'Log out', 'search' => 'Search PC components...'],
    'common' => ['save' => 'Save changes', 'cancel' => 'Cancel', 'delete' => 'Delete', 'edit' => 'Edit', 'view' => 'View', 'back' => 'Back', 'all' => 'All', 'search' => 'Search', 'filter' => 'Filter', 'actions' => 'Actions', 'status' => 'Status', 'date' => 'Date', 'total' => 'Total', 'loading' => 'Loading...', 'no_data' => 'No data yet', 'confirm_delete' => 'Are you sure you want to delete this?', 'language' => 'Language'],
    'home' => ['eyebrow' => 'AUTHENTIC PC COMPONENTS', 'title' => 'Build the PC that fits you.', 'subtitle' => 'Choose components from trusted brands. PC Builder checks compatibility before you order.', 'shop' => 'Explore components', 'build_pc' => 'Start PC Builder', 'benefit_authentic' => 'Authentic products', 'benefit_shipping' => 'Secure packaging', 'benefit_loyalty' => 'Points on every order', 'categories' => 'Component categories', 'new_arrivals' => 'New components', 'recommended' => 'Recommended for you', 'view_all' => 'View all', 'loyalty_title' => 'Every order is rewarding', 'loyalty_text' => 'Earn 1 point for every VND 10,000 and track your complete point history.', 'join' => 'Join now'],
    'auth' => ['welcome' => 'Welcome back', 'login_title' => 'Log in to your account', 'register_title' => 'Create a collector account', 'name' => 'Full name', 'email' => 'Email', 'phone' => 'Phone number', 'password' => 'Password', 'password_confirmation' => 'Confirm password', 'remember' => 'Remember me', 'login' => 'Log in', 'register' => 'Register', 'forgot' => 'Forgot password?', 'have_account' => 'Already have an account?', 'no_account' => 'New here?', 'forgot_title' => 'Recover your password', 'forgot_hint' => 'Enter your email to receive a password reset link.', 'send_reset' => 'Send reset link', 'reset_title' => 'Choose a new password', 'reset' => 'Reset password', 'registered' => 'Registration successful.', 'invalid' => 'The email or password is incorrect.', 'reset_sent' => 'If the email exists, a reset link has been sent.', 'invalid_reset' => 'This link is invalid or expired.', 'reset_done' => 'Your password has been updated.'],
    'products' => ['title' => 'All collectibles', 'subtitle' => 'Find the next icon for your collection.', 'category' => 'Category', 'brand' => 'Brand', 'price_min' => 'Min price', 'price_max' => 'Max price', 'in_stock' => 'In stock', 'sort' => 'Sort', 'newest' => 'Newest', 'price_asc' => 'Price: low to high', 'price_desc' => 'Price: high to low', 'best_selling' => 'Best selling', 'results' => ':count products', 'empty' => 'No matching products found.', 'series' => 'Series', 'character' => 'Character', 'stock' => 'Stock', 'available' => ':count available', 'out_of_stock' => 'Out of stock', 'quantity' => 'Quantity', 'add_cart' => 'Add to cart', 'description' => 'Description', 'recommendations' => 'You may also like', 'score' => 'Similarity score: :score', 'sale' => 'Sale'],
    'cart' => ['title' => 'Your cart', 'product' => 'Product', 'price' => 'Unit price', 'quantity' => 'Quantity', 'subtotal' => 'Subtotal', 'checkout' => 'Proceed to checkout', 'continue' => 'Continue shopping', 'empty' => 'Your cart is empty.', 'added' => 'Product added to cart.', 'updated' => 'Cart updated.', 'removed' => 'Product removed.', 'unavailable' => 'This product is unavailable.', 'stock_limit' => 'Quantity exceeds available stock.', 'stock_changed' => 'Stock has changed. Please review your cart.'],
    'checkout' => ['title' => 'Checkout', 'shipping' => 'Shipping information', 'name' => 'Recipient', 'phone' => 'Phone number', 'email' => 'Email', 'address' => 'Address', 'payment' => 'Payment method', 'cod' => 'Cash on delivery', 'bank' => 'Pay with VietQR', 'note' => 'Note', 'summary' => 'Order summary', 'shipping_fee' => 'Shipping fee', 'place_order' => 'Place order', 'success' => 'Your order was created successfully.'],
    'payment' => [
        'status' => 'Payment status', 'unpaid' => 'Unpaid', 'paid' => 'Paid',
        'scan_title' => 'Scan to pay', 'scan_hint' => 'Open your banking app and scan the QR code for this order.',
        'qr_alt' => 'VietQR payment code for order :order', 'account_name' => 'Account name', 'account_no' => 'Account number',
        'amount' => 'Amount', 'transfer_content' => 'Transfer description',
        'manual_confirmation' => 'After transferring, the order remains pending until an administrator confirms receipt.',
        'confirmed_title' => 'Payment confirmed', 'confirmed_hint' => 'The store has confirmed the transfer for this order.',
        'admin_title' => 'Confirm payment', 'admin_hint' => 'Only mark the order as paid after checking the receiving bank account.',
        'update' => 'Update payment', 'status_updated' => 'Payment status updated.',
        'bank_only' => 'Manual confirmation is only available for bank transfer orders.',
        'cancelled_order' => 'A cancelled order cannot be marked as paid.',
    ],
    'orders' => ['title' => 'My orders', 'code' => 'Order code', 'placed_at' => 'Placed at', 'items' => 'Items', 'detail' => 'Order details', 'timeline' => 'Order timeline', 'shipping' => 'Ship to'],
    'profile' => ['title' => 'My profile', 'account' => 'Account information', 'address' => 'Address', 'points' => 'Loyalty points', 'joined' => 'Member since', 'point_history' => 'Point history', 'security' => 'Change password', 'current_password' => 'Current password', 'new_password' => 'New password', 'updated' => 'Profile updated.', 'password_updated' => 'Password updated.'],
    'admin' => ['dashboard' => 'Overview', 'products' => 'Products', 'orders' => 'Orders', 'customers' => 'Customers', 'automation' => 'Marketing Automation', 'revenue' => 'Completed revenue', 'total_orders' => 'Total orders', 'total_customers' => 'Customers', 'active_products' => 'Active products', 'recent_orders' => 'Recent orders', 'add_product' => 'Add product', 'edit_product' => 'Edit product', 'sku' => 'SKU', 'name_vi' => 'Vietnamese name', 'name_en' => 'English name', 'description_vi' => 'Vietnamese description', 'description_en' => 'English description', 'short_vi' => 'Vietnamese short description', 'short_en' => 'English short description', 'price' => 'Price', 'sale_price' => 'Sale price', 'stock' => 'Stock', 'image' => 'Image URL', 'saved' => 'Data saved.', 'deleted' => 'Data deleted.', 'customer' => 'Customer', 'spending' => 'Total spending', 'aov' => 'Average order value', 'completed_orders' => 'Completed orders', 'last_order' => 'Last order', 'favorite_category' => 'Favorite category', 'favorite_brand' => 'Favorite brand', 'rfm' => 'RFM analysis', 'recency' => 'Recency (days)', 'frequency' => 'Frequency', 'monetary' => 'Monetary', 'segment' => 'Segment', 'customer_360' => 'Customer 360°', 'update_status' => 'Update status', 'status_updated' => 'Order status updated.', 'invalid_transition' => 'This status transition is not allowed.'],
    'automation' => ['title' => 'Marketing Automation', 'run' => 'Run abandoned cart check', 'success' => 'Successful', 'failed' => 'Failed', 'skipped' => 'Skipped', 'recipient' => 'Recipient', 'type' => 'Automation type', 'completed' => 'Run complete: :success successful, :failed failed, :skipped skipped.'],
    'realtime' => ['new_order' => 'Order :code was just created.', 'status_updated' => 'Order :code moved to :status.', 'view_order' => 'View order'],
    'status' => ['PENDING' => 'Pending', 'CONFIRMED' => 'Confirmed', 'PROCESSING' => 'Processing', 'SHIPPING' => 'Shipping', 'COMPLETED' => 'Completed', 'CANCELLED' => 'Cancelled', 'ACTIVE' => 'Active', 'INACTIVE' => 'Inactive', 'SUCCESS' => 'Successful', 'FAILED' => 'Failed', 'SKIPPED' => 'Skipped'],
    'segment' => ['NEW' => 'New Customer', 'ACTIVE' => 'Active Customer', 'LOYAL' => 'Loyal Customer', 'HIGH_VALUE' => 'High-value Customer', 'INACTIVE' => 'Inactive Customer'],
    'footer' => ['tagline' => 'Authentic collectibles for Vietnam’s collector community.', 'privacy' => 'Privacy', 'terms' => 'Terms', 'support' => 'Support', 'copyright' => 'ELITE COLLECT. All rights reserved.'],
]);

$messages['admin'] = array_replace($messages['admin'], [
    'catalog' => 'Categories & Brands', 'categories' => 'Categories', 'brands' => 'Brands',
    'add_category' => 'Add category', 'add_brand' => 'Add brand',
    'category_in_use' => 'A category with products cannot be deleted.',
    'brand_in_use' => 'A brand with products cannot be deleted.',
    'control_center' => 'CONTROL CENTER',
]);

$messages['auth']['membership'] = 'ELITE MEMBERSHIP';
$messages['products']['eyebrow'] = 'COLLECTION CATALOG';
$messages['profile']['member'] = 'ELITE MEMBER';
$messages['profile']['points_from'] = 'Points from order :order';
$messages['automation']['eyebrow'] = 'EMAIL & CRM';
$messages['automation']['abandoned_cart'] = 'Abandoned cart reminder';

$messages = array_replace_recursive($messages, [
    'common' => [
        'close' => 'Close', 'apply_filters' => 'Apply filters', 'clear_filters' => 'Clear filters',
        'skip_content' => 'Skip to main content', 'toggle_navigation' => 'Toggle navigation',
        'main_navigation' => 'Main navigation', 'footer_navigation' => 'Footer navigation', 'breadcrumb' => 'Breadcrumb',
    ],
    'home' => [
        'benefits' => 'Shopping benefits', 'rewards' => 'ELITE REWARDS',
        'categories_copy' => 'Explore quickly by character universe and the styles you love.',
        'new_arrivals_copy' => 'Freshly arrived pieces, curated for your collection.',
        'recommended_copy' => 'Standout picks based on products collectors love in our store.',
    ],
    'auth' => [
        'visual_title' => 'Your collection is waiting.', 'visual_copy' => 'Log in to manage orders, rewards, and the pieces you care about.',
        'login_copy' => 'Continue your collecting journey with ELITE COLLECT.',
        'join_title' => 'Start a better collecting experience.', 'join_copy' => 'Track orders, earn points, and get relevant picks in one account.',
        'register_copy' => 'It only takes a minute to create your personal collector space.',
    ],
    'live_search' => ['loading' => 'Searching components...', 'no_results' => 'No matching components found.', 'view_all' => 'View all results', 'error' => 'Unable to load suggestions. Please try again.', 'result_label' => 'Search suggestions'],
    'products' => [
        'filters' => 'Filters', 'empty_hint' => 'Try removing a filter or browse the full collection.',
        'login_to_buy' => 'Log in to purchase', 'secure_shipping' => 'Protective packaging with tracked delivery',
        'support' => 'After-purchase support from our store team',
        'recommendations_copy' => 'Picks with a similar style, character, or theme.',
    ],
    'cart' => [
        'eyebrow' => 'READY TO CHECK OUT', 'subtitle' => 'Review quantities and costs before placing your order.',
        'empty_hint' => 'Explore the collection and add the pieces you love here.',
        'update_item' => 'Update quantity', 'remove_item' => 'Remove item',
        'shipping_hint' => 'Free shipping on orders from VND 1,000,000.',
    ],
    'checkout' => [
        'secure' => 'SECURE CHECKOUT', 'subtitle' => 'Complete delivery details and review your order before confirming.',
        'free' => 'Free', 'cod_hint' => 'Pay the delivery partner', 'bank_hint' => 'The QR includes the exact amount and transfer description',
        'note_hint' => 'Delivery or packaging notes (optional)', 'safe_hint' => 'Your information is used to process this order securely.',
    ],
    'orders' => [
        'eyebrow' => 'PURCHASE HISTORY', 'subtitle' => 'Track progress and review every order detail.',
        'empty' => 'You have no orders yet', 'empty_hint' => 'Your first completed order will appear here.',
        'placed_on' => 'Placed at :date', 'success_title' => 'Order placed successfully',
        'success_copy' => 'Order :code has been received and is awaiting confirmation.', 'discount' => 'Discount',
    ],
    'admin' => [
        'pc_specs' => 'PC component specifications', 'component_type' => 'Component type', 'wattage' => 'Wattage (W)', 'recommended_psu' => 'Recommended PSU (W)', 'component_length' => 'Component length (mm)', 'gpu_limit' => 'Maximum GPU length (mm)', 'warranty_months' => 'Warranty (months)', 'spec_json_hint' => 'Use supported_form_factors for cases and supported_sockets for coolers. The value must be a JSON array.',
        'workspace' => 'Admin workspace', 'back_store' => 'Back to store',
        'dashboard_copy' => 'Keep track of the store activities that matter.',
        'recent_orders_copy' => 'The latest orders that may need attention.',
        'products_copy' => 'Manage pricing, inventory, and storefront visibility.', 'search_products' => 'Search by name or SKU...',
        'no_products' => 'No products yet', 'no_products_copy' => 'Create your first product to build the catalog.',
        'product_form_copy' => 'Add clear content in both Vietnamese and English.',
        'basic_information' => 'Basic information', 'commerce_information' => 'Pricing and inventory',
        'media_attributes' => 'Media and attributes', 'slug_hint' => 'Leave blank to generate it from the name.',
        'catalog_copy' => 'Organize categories and brands used across the storefront.', 'brand_name' => 'Brand name',
        'orders_copy' => 'Find, review, and update order fulfillment.', 'search_orders' => 'Search order code or customer...',
        'next_status' => 'Next status', 'final_status' => 'This order has reached a final status.',
        'customers_copy' => 'Understand the behavior and value of each customer.',
        'search_customers' => 'Search name, email, or phone...', 'customer_count' => ':count customers',
        'no_customers' => 'No customers yet', 'view_360' => 'View 360°',
        'preferences' => 'Shopping preferences', 'purchase_history' => 'Purchase history',
    ],
    'automation' => [
        'subtitle' => 'Review sending history and run abandoned-cart reminders on demand.',
        'empty' => 'No automation history yet', 'empty_copy' => 'Logs will appear after your first automation run.',
        'confirm_title' => 'Run abandoned-cart reminders?',
        'confirm_copy' => 'The system will check eligible carts and email customers in their preferred language.',
        'run_now' => 'Run now',
    ],
    'products' => [
        'title' => 'All PC components', 'eyebrow' => 'PC COMPONENT CATALOG', 'subtitle' => 'Find the right parts for your platform, needs, and budget.',
        'category' => 'Category', 'brand' => 'Brand', 'price_min' => 'Min price', 'price_max' => 'Max price', 'in_stock' => 'In stock',
        'sort' => 'Sort', 'newest' => 'Newest', 'price_asc' => 'Price: low to high', 'price_desc' => 'Price: high to low', 'best_selling' => 'Best selling', 'results' => ':count products', 'empty' => 'No matching components found.',
        'series' => 'Product line', 'character' => 'Model', 'stock' => 'Stock', 'available' => ':count available', 'out_of_stock' => 'Out of stock', 'quantity' => 'Quantity', 'add_cart' => 'Add to cart', 'description' => 'Description', 'recommendations' => 'Similar components', 'score' => 'Similarity score: :score', 'sale' => 'Sale',
        'socket' => 'CPU socket', 'memory_type' => 'Memory type', 'form_factor' => 'Motherboard form factor', 'technical_specs' => 'Technical specifications', 'warranty' => ':months-month warranty', 'add_to_build' => 'Add to build',
    ],
    'builder' => [
        'eyebrow' => 'PC BUILDER', 'title' => 'Build your own PC', 'subtitle' => 'Choose each component, check compatibility, then add the whole build to your cart in one step.',
        'progress' => 'Build progress', 'selected' => 'components selected', 'required' => 'Required', 'optional' => 'Optional', 'choose' => 'Choose :component',
        'check' => 'Check compatibility', 'reset' => 'Start over', 'summary' => 'Build summary', 'your_build' => 'Your PC build', 'empty' => 'Start by choosing a component.',
        'incomplete' => 'Build is incomplete', 'compatible' => 'Compatible build', 'compatible_copy' => 'The selected components can work together.', 'conflict' => 'Component needs attention',
        'estimated_power' => 'Minimum recommended PSU', 'add_all' => 'Add build to cart', 'login_to_add' => 'Log in to add build', 'note' => 'Compatibility is based on the declared technical specifications. Contact support if you need advanced advice.',
        'added' => 'The complete PC build was added to your cart.',
        'components' => ['cpu' => 'CPU', 'motherboard' => 'Motherboard', 'ram' => 'Memory', 'gpu' => 'Graphics card', 'storage' => 'Storage', 'psu' => 'Power supply', 'case' => 'PC case', 'cooler' => 'CPU cooler'],
        'compatibility' => [
            'socket_mismatch' => 'The CPU uses :cpu while the motherboard uses :motherboard.',
            'memory_mismatch' => ':ram memory is not compatible with a :motherboard motherboard.',
            'case_form_factor' => 'The case does not support a :form_factor motherboard.',
            'gpu_too_long' => 'The :gpu mm graphics card exceeds the case limit of :case mm.',
            'cooler_socket' => 'The cooler does not support the :socket socket.',
            'psu_too_weak' => 'The PSU provides :actual W, but the build needs at least :required W.',
        ],
        'errors' => ['incomplete' => 'Choose all required components.', 'incompatible' => 'The build contains incompatible components.', 'unavailable' => 'One or more components are unavailable.'],
    ],
    'footer' => ['tagline' => 'Authentic components and PC building tools for Vietnam.', 'copyright' => 'ELITE PC. All rights reserved.'],
]);

return $messages;
