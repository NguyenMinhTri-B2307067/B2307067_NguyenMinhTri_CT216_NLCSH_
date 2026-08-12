$ErrorActionPreference = 'Stop'

$projectRoot = 'G:\HK3-2026\CT216H\hobby-model-ecommerce'
$sourceDir = Join-Path $projectRoot 'output\powerdesigner'
$imageDir = Join-Path $projectRoot 'tmp\powerdesigner-report\final-images'
New-Item -ItemType Directory -Force -Path $sourceDir | Out-Null
New-Item -ItemType Directory -Force -Path $imageDir | Out-Null

$PdPDM_Model = -840675807
$PdPDM_Table = 940288576
$PdPDM_Column = 940288577
$PdPDM_Reference = 1852601152
$PdBPM_Model = 1027358876
$PdBPM_BusinessProcessDiagram = -764527248
$PdBPM_Process = -764527244
$PdBPM_Flow = -764527243
$PdBPM_Decision = -764527242
$PdBPM_ProcessStart = -764527236
$PdBPM_ProcessEnd = -764527235
$PdBPM_Synchronization = -764527239

$pd = New-Object -ComObject PowerDesigner.Application
$pd.InteractiveMode = 0
$script:ReferenceForeignCodes = @{}

function Add-PdmColumn($table, [string]$name, [string]$code, [string]$type, [bool]$mandatory = $false, [bool]$primary = $false) {
    $column = $table.CreateObject($PdPDM_Column)
    $column.Name = $name
    $column.Code = $code
    $column.DataType = $type
    $column.Mandatory = $mandatory
    $column.Primary = $primary
    return $column
}

function Add-PdmTable($model, [string]$name, [string]$code, $columns) {
    $table = $model.CreateObject($PdPDM_Table)
    $table.Name = $name
    $table.Code = $code
    foreach ($column in $columns) {
        $null = Add-PdmColumn $table $column[0] $column[1] $column[2] $column[3] $column[4]
    }
    return $table
}

function Add-PdmReference($model, [string]$name, [string]$code, $primaryTable, $foreignTable, [string]$foreignColumnCode, [bool]$mandatory = $true) {
    $reference = $model.CreateObject($PdPDM_Reference)
    $reference.Name = $name
    $reference.Code = $code
    # In the PowerDesigner COM model the table that carries the foreign key is
    # assigned to ParentTable, while the referenced table is ChildTable.
    $reference.ParentTable = $foreignTable
    $reference.ChildTable = $primaryTable
    if ($null -ne $primaryTable.PrimaryKey) {
        $reference.ParentKey = $primaryTable.PrimaryKey
    }
    $reference.Mandatory = $mandatory
    $reference.MinimumCardinality = $(if ($mandatory) { '1' } else { '0' })
    $reference.MaximumCardinality = '1'
    if ($reference.Joins.Count -gt 0) {
        $displayName = (Get-Culture).TextInfo.ToTitleCase($foreignColumnCode.Replace('_', ' '))
        $null = $reference.Joins.Item(0).ParentTableColumn.SetNameAndCode($displayName, $foreignColumnCode)
    }
    $script:ReferenceForeignCodes[$reference.ObjectID] = $foreignColumnCode
    return $reference
}

function Build-Erd {
    $model = $pd.CreateModel($PdPDM_Model, '|Diagram=PhysicalDiagram', 0)
    $model.Name = 'ELITE PC Physical Data Model'
    $model.Code = 'ELITE_PC_PDM'
    $diagram = $model.PhysicalDiagrams.Item(0)
    $diagram.Name = 'ELITE PC Entity Relationship Diagram'

    $tables = @{}
    $tables.users = Add-PdmTable $model 'Users' 'users' @(
        @('Identifier','id','BIGINT',$true,$true), @('Full name','name','VARCHAR(255)',$true,$false),
        @('Email address','email','VARCHAR(255)',$true,$false), @('Telephone','phone','VARCHAR(30)',$false,$false),
        @('Password hash','password','VARCHAR(255)',$true,$false), @('Role','role','VARCHAR(30)',$true,$false),
        @('Loyalty points','loyalty_points','INT',$true,$false), @('Preferred language','preferred_language','CHAR(2)',$true,$false),
        @('Created time','created_at','TIMESTAMP',$false,$false)
    )
    $tables.categories = Add-PdmTable $model 'Categories' 'categories' @(
        @('Identifier','id','BIGINT',$true,$true), @('Name','name','VARCHAR(255)',$true,$false),
        @('Slug','slug','VARCHAR(255)',$true,$false), @('English name','name_en','VARCHAR(255)',$false,$false),
        @('Status','status','VARCHAR(20)',$true,$false)
    )
    $tables.brands = Add-PdmTable $model 'Brands' 'brands' @(
        @('Identifier','id','BIGINT',$true,$true), @('Name','name','VARCHAR(255)',$true,$false),
        @('Slug','slug','VARCHAR(255)',$true,$false), @('Status','status','VARCHAR(20)',$true,$false)
    )
    $tables.scales = Add-PdmTable $model 'Scales' 'scales' @(
        @('Identifier','id','BIGINT',$true,$true), @('Name','name','VARCHAR(255)',$true,$false), @('Slug','slug','VARCHAR(255)',$true,$false)
    )
    $tables.materials = Add-PdmTable $model 'Materials' 'materials' @(
        @('Identifier','id','BIGINT',$true,$true), @('Name','name','VARCHAR(255)',$true,$false), @('Slug','slug','VARCHAR(255)',$true,$false)
    )
    $tables.products = Add-PdmTable $model 'Products' 'products' @(
        @('Identifier','id','BIGINT',$true,$true), @('Stock keeping unit','sku','VARCHAR(255)',$false,$false),
        @('Name','name','VARCHAR(255)',$true,$false), @('English name','name_en','VARCHAR(255)',$false,$false),
        @('Price','price','DECIMAL(15,2)',$true,$false), @('Sale price','sale_price','DECIMAL(15,2)',$false,$false),
        @('Stock quantity','stock_quantity','INT',$true,$false), @('Catalog status','catalog_status','VARCHAR(20)',$true,$false),
        @('Component type','component_type','VARCHAR(40)',$false,$false), @('Socket','socket','VARCHAR(40)',$false,$false),
        @('Memory type','memory_type','VARCHAR(40)',$false,$false), @('Form factor','form_factor','VARCHAR(40)',$false,$false),
        @('Rated wattage','wattage','SMALLINT',$false,$false), @('Recommended PSU wattage','recommended_psu_wattage','SMALLINT',$false,$false),
        @('Thermal design power','tdp_wattage','SMALLINT',$false,$false), @('Component length','length_mm','SMALLINT',$false,$false),
        @('Maximum GPU length','max_gpu_length_mm','SMALLINT',$false,$false), @('Warranty months','warranty_months','SMALLINT',$true,$false),
        @('Technical specifications','technical_specs','JSON',$false,$false)
    )
    $tables.product_images = Add-PdmTable $model 'Product Images' 'product_images' @(
        @('Identifier','id','BIGINT',$true,$true), @('Image location','image_url','VARCHAR(255)',$true,$false), @('Primary image flag','is_primary','BOOLEAN',$true,$false),
        @('Display order','sort_order','INT',$true,$false)
    )
    $tables.tags = Add-PdmTable $model 'Tags' 'tags' @(
        @('Identifier','id','BIGINT',$true,$true), @('Name','name','VARCHAR(255)',$true,$false), @('Slug','slug','VARCHAR(255)',$true,$false)
    )
    $tables.product_tag = Add-PdmTable $model 'Product Tag' 'product_tag' @()
    $tables.carts = Add-PdmTable $model 'Carts' 'carts' @(
        @('Identifier','id','BIGINT',$true,$true), @('Updated time','updated_at','TIMESTAMP',$false,$false)
    )
    $tables.cart_items = Add-PdmTable $model 'Cart Items' 'cart_items' @(
        @('Identifier','id','BIGINT',$true,$true), @('Quantity','quantity','INT',$true,$false), @('Updated time','updated_at','TIMESTAMP',$false,$false)
    )
    $tables.orders = Add-PdmTable $model 'Orders' 'orders' @(
        @('Identifier','id','BIGINT',$true,$true), @('Order code','order_code','VARCHAR(255)',$true,$false), @('Subtotal','subtotal','DECIMAL(15,2)',$true,$false),
        @('Shipping fee','shipping_fee','DECIMAL(15,2)',$true,$false), @('Discount','discount','DECIMAL(15,2)',$true,$false),
        @('Total','total','DECIMAL(15,2)',$true,$false), @('Payment method','payment_method','VARCHAR(30)',$true,$false),
        @('Payment status','payment_status','VARCHAR(30)',$true,$false), @('Order status','status','VARCHAR(30)',$true,$false),
        @('Shipping name','shipping_name','VARCHAR(255)',$true,$false), @('Shipping telephone','shipping_phone','VARCHAR(30)',$true,$false),
        @('Shipping email','shipping_email','VARCHAR(255)',$true,$false), @('Shipping address','shipping_address','TEXT',$true,$false),
        @('Created time','created_at','TIMESTAMP',$false,$false)
    )
    $tables.order_items = Add-PdmTable $model 'Order Items' 'order_items' @(
        @('Identifier','id','BIGINT',$true,$true), @('Product name','product_name_vi','VARCHAR(255)',$true,$false),
        @('English product name','product_name_en','VARCHAR(255)',$false,$false), @('Stock keeping unit','sku','VARCHAR(255)',$false,$false),
        @('Unit price','unit_price','DECIMAL(15,2)',$true,$false), @('Quantity','quantity','INT',$true,$false),
        @('Line total','line_total','DECIMAL(15,2)',$true,$false)
    )
    $tables.order_status_history = Add-PdmTable $model 'Order Status History' 'order_status_history' @(
        @('Identifier','id','BIGINT',$true,$true), @('Previous status','old_status','VARCHAR(30)',$false,$false),
        @('New status','new_status','VARCHAR(30)',$true,$false), @('Created time','created_at','TIMESTAMP',$true,$false)
    )
    $tables.point_transactions = Add-PdmTable $model 'Point Transactions' 'point_transactions' @(
        @('Identifier','id','BIGINT',$true,$true), @('Transaction type','type','VARCHAR(20)',$true,$false),
        @('Point amount','points','INT',$true,$false), @('Description','description','VARCHAR(255)',$false,$false)
    )
    $tables.marketing_automation_logs = Add-PdmTable $model 'Marketing Automation Logs' 'marketing_automation_logs' @(
        @('Identifier','id','BIGINT',$true,$true), @('Automation type','automation_type','VARCHAR(40)',$true,$false),
        @('Recipient email','recipient_email','VARCHAR(255)',$true,$false), @('Language','language','CHAR(2)',$true,$false),
        @('Status','status','VARCHAR(20)',$true,$false), @('Cart updated time','cart_updated_at','TIMESTAMP',$false,$false),
        @('Sent time','sent_at','TIMESTAMP',$false,$false), @('Error message','error_message','TEXT',$false,$false)
    )
    $tables.product_views = Add-PdmTable $model 'Product Views' 'product_views' @(
        @('Identifier','id','BIGINT',$true,$true), @('Session identifier','session_id','VARCHAR(255)',$false,$false),
        @('IP hash','ip_hash','VARCHAR(64)',$false,$false), @('Created time','created_at','TIMESTAMP',$false,$false)
    )

    $references = @(
        (Add-PdmReference $model 'Category contains products' 'fk_products_categories' $tables.categories $tables.products 'category_id' $true),
        (Add-PdmReference $model 'Brand supplies products' 'fk_products_brands' $tables.brands $tables.products 'brand_id' $false),
        (Add-PdmReference $model 'Scale classifies products' 'fk_products_scales' $tables.scales $tables.products 'scale_id' $false),
        (Add-PdmReference $model 'Material classifies products' 'fk_products_materials' $tables.materials $tables.products 'material_id' $false),
        (Add-PdmReference $model 'Product has images' 'fk_product_images_products' $tables.products $tables.product_images 'product_id' $true),
        (Add-PdmReference $model 'Product uses tags' 'fk_product_tag_products' $tables.products $tables.product_tag 'product_id' $true),
        (Add-PdmReference $model 'Tag labels products' 'fk_product_tag_tags' $tables.tags $tables.product_tag 'tag_id' $true),
        (Add-PdmReference $model 'User owns cart' 'fk_carts_users' $tables.users $tables.carts 'user_id' $true),
        (Add-PdmReference $model 'Cart contains items' 'fk_cart_items_carts' $tables.carts $tables.cart_items 'cart_id' $true),
        (Add-PdmReference $model 'Cart item selects product' 'fk_cart_items_products' $tables.products $tables.cart_items 'product_id' $true),
        (Add-PdmReference $model 'User places orders' 'fk_orders_users' $tables.users $tables.orders 'user_id' $true),
        (Add-PdmReference $model 'Order contains items' 'fk_order_items_orders' $tables.orders $tables.order_items 'order_id' $true),
        (Add-PdmReference $model 'Order item snapshots product' 'fk_order_items_products' $tables.products $tables.order_items 'product_id' $false),
        (Add-PdmReference $model 'Order records status history' 'fk_order_history_orders' $tables.orders $tables.order_status_history 'order_id' $true),
        (Add-PdmReference $model 'User changes order status' 'fk_order_history_users' $tables.users $tables.order_status_history 'changed_by' $false),
        (Add-PdmReference $model 'User receives point transactions' 'fk_point_transactions_users' $tables.users $tables.point_transactions 'user_id' $true),
        (Add-PdmReference $model 'Order awards points' 'fk_point_transactions_orders' $tables.orders $tables.point_transactions 'order_id' $false),
        (Add-PdmReference $model 'User receives automation' 'fk_automation_users' $tables.users $tables.marketing_automation_logs 'user_id' $false),
        (Add-PdmReference $model 'Cart triggers automation' 'fk_automation_carts' $tables.carts $tables.marketing_automation_logs 'cart_id' $false),
        (Add-PdmReference $model 'Product records views' 'fk_product_views_products' $tables.products $tables.product_views 'product_id' $true),
        (Add-PdmReference $model 'User creates product views' 'fk_product_views_users' $tables.users $tables.product_views 'user_id' $false)
    )

    foreach ($column in $tables.product_tag.Columns) {
        if ($column.Code -in @('product_id', 'tag_id')) {
            $column.Primary = $true
            $column.Mandatory = $true
        }
    }
    foreach ($entry in $tables.GetEnumerator()) {
        if ($entry.Key -eq 'product_tag') { continue }
        foreach ($column in $entry.Value.Columns) {
            if ($column.Primary) {
                $null = $column.SetNameAndCode('id', 'id')
            }
        }
    }
    foreach ($reference in $references) {
        if ($reference.Joins.Count -gt 0) {
            $desiredCode = $script:ReferenceForeignCodes[$reference.ObjectID]
            $null = $reference.Joins.Item(0).ParentTableColumn.SetNameAndCode($desiredCode, $desiredCode)
        }
    }
    foreach ($entry in $tables.GetEnumerator()) {
        if ($entry.Key -eq 'product_tag') { continue }
        foreach ($column in $entry.Value.Columns) {
            if ($column.Primary) {
                $column.Code = 'id'
                $column.Name = 'id'
            }
        }
    }
    foreach ($table in $tables.Values) {
        foreach ($column in $table.Columns) {
            $column.Code = $column.Code.ToLowerInvariant()
            $column.Name = $column.Code
        }
    }
    foreach ($entry in $tables.GetEnumerator()) {
        if ($entry.Key -eq 'product_tag') { continue }
        foreach ($column in $entry.Value.Columns) {
            if ($column.Primary) { $column.Name = 'id' }
        }
    }
    foreach ($reference in $references) {
        if ($reference.Joins.Count -gt 0) {
            $reference.Joins.Item(0).ParentTableColumn.Name = $script:ReferenceForeignCodes[$reference.ObjectID]
        }
    }

    $symbols = @{}
    foreach ($key in $tables.Keys) { $symbols[$key] = $diagram.AttachObject($tables[$key]) }
    foreach ($reference in $references) {
        $foreignCode = $reference.ParentTable.Code
        $primaryCode = $reference.ChildTable.Code
        $null = $diagram.AttachLinkObject($reference, $symbols[$foreignCode], $symbols[$primaryCode])
    }
    $null = $diagram.AutoLayoutWithOptions(2, 2, $false)
    $diagram.ExportImage((Join-Path $imageDir 'erd.png'))
    $model.Save((Join-Path $sourceDir 'elite_pc_data_model.pdm'), $true, '')
    $model.Close()
}

function Build-BpmDiagram([string]$slug, [string]$title, $nodes, $edges) {
    $model = $pd.CreateModel($PdBPM_Model, '', 0)
    $model.Name = $title
    $model.Code = ($slug.ToUpperInvariant())
    $diagram = $model.CreateObject($PdBPM_BusinessProcessDiagram)
    $diagram.Name = $title
    $objects = @{}
    $symbols = @{}

    foreach ($node in $nodes) {
        $kind = switch ($node.kind) {
            'start' { $PdBPM_ProcessStart }
            'end' { $PdBPM_ProcessEnd }
            'decision' { $PdBPM_Decision }
            'sync' { $PdBPM_Synchronization }
            default { $PdBPM_Process }
        }
        $object = $model.CreateObject($kind)
        $object.Name = $node.name
        $object.Code = $node.id
        $objects[$node.id] = $object
        $symbols[$node.id] = $diagram.AttachObject($object)
    }

    $flowNumber = 1
    foreach ($edge in $edges) {
        $flow = $model.CreateObject($PdBPM_Flow)
        $label = if ($edge.Count -gt 2 -and -not [string]::IsNullOrWhiteSpace($edge[2])) { $edge[2] } else { 'Next' }
        $flow.Name = $label
        $flow.Code = ('FLOW_{0:D2}' -f $flowNumber)
        $flow.Source = $objects[$edge[0]]
        $flow.Destination = $objects[$edge[1]]
        $null = $diagram.AttachLinkObject($flow, $symbols[$edge[0]], $symbols[$edge[1]])
        $flowNumber++
    }

    $null = $diagram.AutoLayoutWithOptions(2, 2, $false)
    $diagram.ExportImage((Join-Path $imageDir ($slug + '.png')))
    $model.Save((Join-Path $sourceDir ($slug + '.bpm')), $true, '')
    $model.Close()
}

Build-Erd

Build-BpmDiagram 'functional_scope' 'Functional Scope' @(
    @{id='CUSTOMER'; name='Customer'; kind='start'}, @{id='BROWSE'; name='Browse and search products'; kind='process'},
    @{id='BUILDER'; name='Build a compatible PC'; kind='process'}, @{id='CART'; name='Manage shopping cart'; kind='process'},
    @{id='CHECKOUT'; name='Checkout and pay'; kind='process'}, @{id='TRACK'; name='Track orders and loyalty points'; kind='process'},
    @{id='CUSTOMER_END'; name='Customer outcome'; kind='end'}, @{id='ADMIN'; name='Administrator'; kind='start'},
    @{id='CATALOG'; name='Manage catalog and stock'; kind='process'}, @{id='ORDERS'; name='Manage order lifecycle'; kind='process'},
    @{id='DASHBOARD'; name='Monitor dashboard and automation'; kind='process'}, @{id='ADMIN_END'; name='Administrative outcome'; kind='end'}
) @(
    @('CUSTOMER','BROWSE','Uses'), @('BROWSE','BUILDER','Optional'), @('BUILDER','CART','Selects components'),
    @('CART','CHECKOUT','Confirms cart'), @('CHECKOUT','TRACK','Creates order'), @('TRACK','CUSTOMER_END','Completes'),
    @('ADMIN','CATALOG','Maintains'), @('CATALOG','ORDERS','Supports sales'), @('ORDERS','DASHBOARD','Publishes updates'), @('DASHBOARD','ADMIN_END','Completes')
)

Build-BpmDiagram 'system_architecture' 'System Architecture' @(
    @{id='CLIENT'; name='Web browser'; kind='start'}, @{id='UI'; name='Blade interface and Vite assets'; kind='process'},
    @{id='ROUTES'; name='Laravel routes and middleware'; kind='process'}, @{id='APP'; name='Controllers services and domain models'; kind='process'},
    @{id='DB'; name='MySQL database'; kind='process'}, @{id='QUEUE'; name='Database queue worker'; kind='process'},
    @{id='REVERB'; name='Reverb WebSocket server'; kind='process'}, @{id='VIETQR'; name='VietQR payment image service'; kind='process'},
    @{id='RESULT'; name='Rendered response and realtime events'; kind='end'}
) @(
    @('CLIENT','UI','HTTP request'), @('UI','ROUTES','Submits action'), @('ROUTES','APP','Dispatches'),
    @('APP','DB','Reads and writes'), @('APP','QUEUE','Queues jobs'), @('QUEUE','REVERB','Broadcasts events'),
    @('APP','VIETQR','Builds payment image'), @('DB','RESULT','Returns data'), @('REVERB','RESULT','Pushes event'), @('VIETQR','RESULT','Returns QR image')
)

Build-BpmDiagram 'checkout_process' 'Checkout and Payment Process' @(
    @{id='START'; name='Start checkout'; kind='start'}, @{id='REVIEW'; name='Review cart'; kind='process'},
    @{id='SHIPPING'; name='Enter shipping information'; kind='process'}, @{id='PAYMENT'; name='Select payment method'; kind='process'},
    @{id='VALID'; name='Stock and data valid'; kind='decision'}, @{id='ORDER'; name='Create order and order items'; kind='process'},
    @{id='QR'; name='Generate VietQR image when selected'; kind='process'}, @{id='EVENT'; name='Queue mail and realtime events'; kind='process'},
    @{id='ERROR'; name='Return validation message'; kind='process'}, @{id='END'; name='Order confirmation'; kind='end'}
) @(
    @('START','REVIEW','Begins'), @('REVIEW','SHIPPING','Continues'), @('SHIPPING','PAYMENT','Submits'),
    @('PAYMENT','VALID','Validates'), @('VALID','ORDER','Yes'), @('VALID','ERROR','No'),
    @('ORDER','QR','Creates payment data'), @('QR','EVENT','Confirms'), @('EVENT','END','Completes')
)

Build-BpmDiagram 'pc_builder_compatibility' 'PC Builder Compatibility Process' @(
    @{id='START'; name='Start PC build'; kind='start'}, @{id='CPU'; name='Select processor'; kind='process'},
    @{id='BOARD'; name='Filter motherboard by socket'; kind='process'}, @{id='RAM'; name='Validate memory type'; kind='process'},
    @{id='GPU'; name='Validate graphics card length'; kind='process'}, @{id='POWER'; name='Calculate estimated wattage'; kind='process'},
    @{id='PSU'; name='Validate power supply capacity'; kind='decision'}, @{id='WARN'; name='Show compatibility warning'; kind='process'},
    @{id='SUMMARY'; name='Save compatible build summary'; kind='process'}, @{id='END'; name='Build complete'; kind='end'}
) @(
    @('START','CPU','Begins'), @('CPU','BOARD','Uses socket'), @('BOARD','RAM','Uses memory type'),
    @('RAM','GPU','Checks case fit'), @('GPU','POWER','Adds demand'), @('POWER','PSU','Compares capacity'),
    @('PSU','WARN','Insufficient'), @('PSU','SUMMARY','Sufficient'), @('SUMMARY','END','Completes')
)

Build-BpmDiagram 'realtime_flow' 'Realtime Order Update Flow' @(
    @{id='ACTION'; name='Order created or status changed'; kind='start'}, @{id='EVENT'; name='Laravel domain event'; kind='process'},
    @{id='QUEUE'; name='Queue worker processes broadcast'; kind='process'}, @{id='REVERB'; name='Reverb publishes WebSocket message'; kind='process'},
    @{id='ECHO'; name='Laravel Echo receives private event'; kind='process'}, @{id='DASH'; name='Update admin orders and dashboard'; kind='process'},
    @{id='CUSTOMER'; name='Update customer order timeline'; kind='process'}, @{id='END'; name='Interface updated without reload'; kind='end'}
) @(
    @('ACTION','EVENT','Dispatches'), @('EVENT','QUEUE','Queues'), @('QUEUE','REVERB','Broadcasts'),
    @('REVERB','ECHO','Pushes'), @('ECHO','DASH','Admin channel'), @('ECHO','CUSTOMER','Order channel'),
    @('DASH','END','Renders'), @('CUSTOMER','END','Renders')
)

Build-BpmDiagram 'local_runtime' 'Local Runtime Processes' @(
    @{id='BROWSER'; name='Web browser'; kind='start'}, @{id='LARAVEL'; name='php artisan serve'; kind='process'},
    @{id='VITE'; name='npm run dev'; kind='process'}, @{id='MYSQL'; name='MySQL service'; kind='process'},
    @{id='QUEUE'; name='php artisan queue work'; kind='process'}, @{id='REVERB'; name='php artisan reverb start'; kind='process'},
    @{id='SCHEDULER'; name='php artisan schedule work'; kind='process'}, @{id='APP'; name='ELITE PC application'; kind='end'}
) @(
    @('BROWSER','LARAVEL','HTTP'), @('BROWSER','VITE','Assets'), @('LARAVEL','MYSQL','Data'),
    @('LARAVEL','QUEUE','Jobs'), @('QUEUE','REVERB','Events'), @('SCHEDULER','QUEUE','Scheduled jobs'),
    @('LARAVEL','APP','Response'), @('VITE','APP','Compiled assets'), @('REVERB','APP','Realtime updates')
)

Build-BpmDiagram 'test_process' 'Automated Test Process' @(
    @{id='START'; name='Run composer test'; kind='start'}, @{id='CLEAR'; name='Clear cached configuration'; kind='process'},
    @{id='PHPUNIT'; name='Execute PHPUnit suite'; kind='process'}, @{id='FEATURE'; name='Run feature tests'; kind='process'},
    @{id='UNIT'; name='Run unit tests'; kind='process'}, @{id='DATABASE'; name='Refresh isolated test database'; kind='process'},
    @{id='RESULT'; name='All assertions pass'; kind='decision'}, @{id='FAIL'; name='Inspect failing assertion and log'; kind='process'},
    @{id='END'; name='Verified build'; kind='end'}
) @(
    @('START','CLEAR','Prepares'), @('CLEAR','PHPUNIT','Starts'), @('PHPUNIT','DATABASE','Initializes'),
    @('DATABASE','FEATURE','Tests workflows'), @('DATABASE','UNIT','Tests components'), @('FEATURE','RESULT','Reports'),
    @('UNIT','RESULT','Reports'), @('RESULT','FAIL','No'), @('RESULT','END','Yes')
)

[System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd) | Out-Null
Write-Output ('POWERDESIGNER_SOURCES=' + $sourceDir)
Write-Output ('POWERDESIGNER_IMAGES=' + $imageDir)
