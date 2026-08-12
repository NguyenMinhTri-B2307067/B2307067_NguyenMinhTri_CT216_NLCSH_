$ErrorActionPreference = 'Stop'

$projectRoot = 'G:\HK3-2026\CT216H\hobby-model-ecommerce'
$sourceDir = Join-Path $projectRoot 'output\powerdesigner\template-style'
$imageDir = Join-Path $projectRoot 'tmp\template-rewrite\diagram-work\final'
New-Item -ItemType Directory -Force -Path $sourceDir | Out-Null
New-Item -ItemType Directory -Force -Path $imageDir | Out-Null

$PdOOM_Model = 403775584
$PdOOM_Actor = 403775745
$PdOOM_UseCase = 403775746
$PdOOM_UseCaseAssociation = 403775603
$PdOOM_UseCaseDiagram = 403775744

$PdCDM_Model = 509178224
$PdCDM_ConceptualDiagram = 509178243

$PdPDM_Model = -840675807
$PdPDM_Table = 940288576
$PdPDM_Column = 940288577
$PdPDM_Reference = 1852601152

$pd = New-Object -ComObject PowerDesigner.Application
$pd.InteractiveMode = 0
$script:ReferenceForeignCodes = @{}

function Build-UseCaseDiagram {
    param(
        [string]$Slug,
        [string]$Title,
        [array]$Actors,
        [array]$UseCases,
        [array]$Links
    )

    $model = $pd.CreateModel($PdOOM_Model, '', 0)
    $model.Name = $Title
    $model.Code = $Slug.ToUpperInvariant()
    $diagram = $model.CreateObject($PdOOM_UseCaseDiagram)
    $diagram.Name = $Title

    $objects = @{}
    $symbols = @{}
    foreach ($actorName in $Actors) {
        $actor = $model.CreateObject($PdOOM_Actor)
        $actor.Name = $actorName
        $actor.Code = $actorName.Replace(' ', '_').ToUpperInvariant()
        $objects[$actorName] = $actor
        $symbols[$actorName] = $diagram.AttachObject($actor)
    }
    foreach ($useCaseName in $UseCases) {
        $useCase = $model.CreateObject($PdOOM_UseCase)
        $useCase.Name = $useCaseName
        $useCase.Code = $useCaseName.Replace(' ', '_').ToUpperInvariant()
        $objects[$useCaseName] = $useCase
        $symbols[$useCaseName] = $diagram.AttachObject($useCase)
    }

    foreach ($pair in $Links) {
        $actorName = $pair[0]
        $useCaseName = $pair[1]
        $association = $model.CreateObject($PdOOM_UseCaseAssociation)
        $association.Name = "$actorName uses $useCaseName"
        # Reversing the association gives PowerDesigner the same left actor and
        # right use case arrangement used by the reference report.
        $association.Source = $objects[$useCaseName]
        $association.Destination = $objects[$actorName]
        $null = $diagram.AttachLinkObject($association, $symbols[$useCaseName], $symbols[$actorName])
    }

    $null = $diagram.AutoLayoutWithOptions(2, 2, $false)
    $diagram.ExportImage((Join-Path $imageDir "$Slug.png"))
    $model.Save((Join-Path $sourceDir "$Slug.oom"), $true, '')
    $model.Close()
}

function Add-CdmEntity {
    param($Model, [string]$Name, [string]$Code, [array]$Attributes)
    $entity = $Model.Entities.CreateNew()
    $entity.Name = $Name
    $entity.Code = $Code
    foreach ($attributeCode in $Attributes) {
        $attribute = $entity.Attributes.CreateNew()
        $attribute.Name = $attributeCode
        $attribute.Code = $attributeCode
        if ($attributeCode -match '(^|_)id$|quantity$|points$') {
            $attribute.DataType = 'Integer'
        } elseif ($attributeCode -match 'price$|total$|fee$') {
            $attribute.DataType = 'Decimal'
        } elseif ($attributeCode -match '_at$') {
            $attribute.DataType = 'DateTime'
        } else {
            $attribute.DataType = 'Text'
        }
    }
    return $entity
}

function Add-CdmRelationship {
    param($Model, [string]$Name, $OneEntity, $ManyEntity, [string]$Minimum = '0')
    $relationship = $Model.Relationships.CreateNew()
    $relationship.Name = $Name
    $relationship.Code = $Name.Replace(' ', '_').ToLowerInvariant()
    $relationship.Entity1 = $OneEntity
    $relationship.Entity2 = $ManyEntity
    $relationship.Entity2ToEntity1RoleMaximumCardinality = '1'
    $relationship.Entity2ToEntity1RoleMinimumCardinality = '1'
    $relationship.Entity1ToEntity2RoleMaximumCardinality = 'n'
    $relationship.Entity1ToEntity2RoleMinimumCardinality = $Minimum
    return $relationship
}

function Build-ConceptualModel {
    $model = $pd.CreateModel($PdCDM_Model, '', 0)
    $model.Name = 'ELITE PC Conceptual Data Model'
    $model.Code = 'ELITE_PC_CDM'
    $diagram = $model.CreateObject($PdCDM_ConceptualDiagram)
    $diagram.Name = 'ELITE PC Entity Relationship Diagram'

    $entities = @{}
    $entities.users = Add-CdmEntity $model 'Users' 'users' @('user_id', 'name', 'email', 'role', 'preferred_language', 'loyalty_points')
    $entities.categories = Add-CdmEntity $model 'Categories' 'categories' @('category_id', 'name', 'name_en', 'slug', 'status')
    $entities.brands = Add-CdmEntity $model 'Brands' 'brands' @('brand_id', 'name', 'slug', 'status')
    $entities.products = Add-CdmEntity $model 'Products' 'products' @('product_id', 'category_id', 'brand_id', 'sku', 'name', 'price', 'sale_price', 'stock_quantity', 'component_type', 'catalog_status')
    $entities.carts = Add-CdmEntity $model 'Carts' 'carts' @('cart_id', 'user_id', 'updated_at')
    $entities.cart_items = Add-CdmEntity $model 'Cart Items' 'cart_items' @('cart_item_id', 'cart_id', 'product_id', 'quantity')
    $entities.orders = Add-CdmEntity $model 'Orders' 'orders' @('order_id', 'user_id', 'order_code', 'subtotal', 'shipping_fee', 'total', 'payment_method', 'payment_status', 'status', 'created_at')
    $entities.order_items = Add-CdmEntity $model 'Order Items' 'order_items' @('order_item_id', 'order_id', 'product_id', 'sku', 'unit_price', 'quantity', 'line_total')
    $entities.order_status_history = Add-CdmEntity $model 'Order Status History' 'order_status_history' @('history_id', 'order_id', 'changed_by', 'old_status', 'new_status', 'created_at')
    $entities.point_transactions = Add-CdmEntity $model 'Point Transactions' 'point_transactions' @('transaction_id', 'user_id', 'order_id', 'type', 'points', 'created_at')

    $relations = @(
        (Add-CdmRelationship $model 'Category classifies product' $entities.categories $entities.products '0'),
        (Add-CdmRelationship $model 'Brand supplies product' $entities.brands $entities.products '0'),
        (Add-CdmRelationship $model 'User owns cart' $entities.users $entities.carts '0'),
        (Add-CdmRelationship $model 'Cart contains item' $entities.carts $entities.cart_items '0'),
        (Add-CdmRelationship $model 'Product appears in cart item' $entities.products $entities.cart_items '0'),
        (Add-CdmRelationship $model 'User places order' $entities.users $entities.orders '0'),
        (Add-CdmRelationship $model 'Order contains item' $entities.orders $entities.order_items '1'),
        (Add-CdmRelationship $model 'Product is recorded in order item' $entities.products $entities.order_items '0'),
        (Add-CdmRelationship $model 'Order records status history' $entities.orders $entities.order_status_history '1'),
        (Add-CdmRelationship $model 'User changes order status' $entities.users $entities.order_status_history '0'),
        (Add-CdmRelationship $model 'User receives point transaction' $entities.users $entities.point_transactions '0'),
        (Add-CdmRelationship $model 'Order creates point transaction' $entities.orders $entities.point_transactions '0')
    )

    $symbols = @{}
    foreach ($key in $entities.Keys) {
        $symbols[$key] = $diagram.AttachObject($entities[$key])
    }
    foreach ($relation in $relations) {
        $null = $diagram.AttachLinkObject($relation, $diagram.FindSymbol($relation.Entity1), $diagram.FindSymbol($relation.Entity2))
    }
    $null = $diagram.AutoLayoutWithOptions(2, 2, $false)
    $diagram.ExportImage((Join-Path $imageDir 'elite-pc-erd-cdm.png'))
    $model.Save((Join-Path $sourceDir 'elite_pc_conceptual_model.cdm'), $true, '')
    $model.Close()
}

function Add-PdmColumn {
    param($Table, [string]$Name, [string]$Code, [string]$Type, [bool]$Mandatory = $false, [bool]$Primary = $false)
    $column = $Table.CreateObject($PdPDM_Column)
    $column.Name = $Name
    $column.Code = $Code
    $column.DataType = $Type
    $column.Mandatory = $Mandatory
    $column.Primary = $Primary
    return $column
}

function Add-PdmTable {
    param($Model, [string]$Name, [string]$Code, [array]$Columns)
    $table = $Model.CreateObject($PdPDM_Table)
    $table.Name = $Name
    $table.Code = $Code
    foreach ($column in $Columns) {
        $null = Add-PdmColumn $table $column[0] $column[1] $column[2] $column[3] $column[4]
    }
    return $table
}

function Add-PdmReference {
    param($Model, [string]$Name, [string]$Code, $PrimaryTable, $ForeignTable, [string]$ForeignColumnCode, [bool]$Mandatory = $true)
    $reference = $Model.CreateObject($PdPDM_Reference)
    $reference.Name = $Name
    $reference.Code = $Code
    $reference.ParentTable = $PrimaryTable
    $reference.ChildTable = $ForeignTable
    if ($null -ne $PrimaryTable.PrimaryKey) { $reference.ParentKey = $PrimaryTable.PrimaryKey }
    $reference.Mandatory = $Mandatory
    $reference.MinimumCardinality = $(if ($Mandatory) { '1' } else { '0' })
    $reference.MaximumCardinality = '1'
    if ($reference.Joins.Count -gt 0) {
        $parentColumn = @($PrimaryTable.Columns | Where-Object { $_.Primary })[0]
        $childColumn = @($ForeignTable.Columns | Where-Object { $_.Code -eq $ForeignColumnCode })[0]
        if ($null -ne $parentColumn -and $null -ne $childColumn) {
            $reference.Joins.Item(0).ParentTableColumn = $parentColumn
            $reference.Joins.Item(0).ChildTableColumn = $childColumn
        }
        $null = $reference.Joins.Item(0).ChildTableColumn.SetNameAndCode($ForeignColumnCode, $ForeignColumnCode)
    }
    $script:ReferenceForeignCodes[$reference.ObjectID] = $ForeignColumnCode
    return $reference
}

function Set-TableForeignColumns {
    param($Table, [array]$BaseCodes, [array]$ForeignCodes)
    $candidates = @()
    foreach ($column in $Table.Columns) {
        if (-not $column.Primary -and $column.Code -notin $BaseCodes) {
            $candidates += $column
        }
    }
    for ($index = 0; $index -lt [Math]::Min($candidates.Count, $ForeignCodes.Count); $index++) {
        $candidates[$index].Name = $ForeignCodes[$index]
        $candidates[$index].Code = $ForeignCodes[$index]
    }
}

function Build-PhysicalModel {
    $model = $pd.CreateModel($PdPDM_Model, '|Diagram=PhysicalDiagram', 0)
    $model.Name = 'ELITE PC Physical Data Model'
    $model.Code = 'ELITE_PC_PDM_TEMPLATE_STYLE'
    $diagram = $model.PhysicalDiagrams.Item(0)
    $diagram.Name = 'ELITE PC Physical Data Model'

    $tables = @{}
    $tables.users = Add-PdmTable $model 'Users' 'users' @(
        @('id','id','BIGINT',$true,$true), @('name','name','VARCHAR(255)',$true,$false), @('email','email','VARCHAR(255)',$true,$false),
        @('role','role','VARCHAR(30)',$true,$false), @('preferred_language','preferred_language','CHAR(2)',$true,$false), @('loyalty_points','loyalty_points','INT',$true,$false)
    )
    $tables.categories = Add-PdmTable $model 'Categories' 'categories' @(
        @('id','id','BIGINT',$true,$true), @('name','name','VARCHAR(255)',$true,$false), @('name_en','name_en','VARCHAR(255)',$false,$false), @('slug','slug','VARCHAR(255)',$true,$false), @('status','status','VARCHAR(20)',$true,$false)
    )
    $tables.brands = Add-PdmTable $model 'Brands' 'brands' @(
        @('id','id','BIGINT',$true,$true), @('name','name','VARCHAR(255)',$true,$false), @('slug','slug','VARCHAR(255)',$true,$false), @('status','status','VARCHAR(20)',$true,$false)
    )
    $tables.products = Add-PdmTable $model 'Products' 'products' @(
        @('id','id','BIGINT',$true,$true), @('category_id','category_id','BIGINT',$true,$false), @('brand_id','brand_id','BIGINT',$false,$false),
        @('sku','sku','VARCHAR(255)',$false,$false), @('name','name','VARCHAR(255)',$true,$false),
        @('price','price','DECIMAL(15,2)',$true,$false), @('sale_price','sale_price','DECIMAL(15,2)',$false,$false), @('stock_quantity','stock_quantity','INT',$true,$false),
        @('component_type','component_type','VARCHAR(40)',$false,$false), @('catalog_status','catalog_status','VARCHAR(20)',$true,$false)
    )
    $tables.carts = Add-PdmTable $model 'Carts' 'carts' @(@('id','id','BIGINT',$true,$true), @('user_id','user_id','BIGINT',$true,$false), @('updated_at','updated_at','TIMESTAMP',$false,$false))
    $tables.cart_items = Add-PdmTable $model 'Cart Items' 'cart_items' @(@('id','id','BIGINT',$true,$true), @('cart_id','cart_id','BIGINT',$true,$false), @('product_id','product_id','BIGINT',$true,$false), @('quantity','quantity','INT',$true,$false))
    $tables.orders = Add-PdmTable $model 'Orders' 'orders' @(
        @('id','id','BIGINT',$true,$true), @('user_id','user_id','BIGINT',$true,$false), @('order_code','order_code','VARCHAR(255)',$true,$false), @('subtotal','subtotal','DECIMAL(15,2)',$true,$false),
        @('shipping_fee','shipping_fee','DECIMAL(15,2)',$true,$false), @('total','total','DECIMAL(15,2)',$true,$false), @('payment_method','payment_method','VARCHAR(30)',$true,$false),
        @('payment_status','payment_status','VARCHAR(30)',$true,$false), @('status','status','VARCHAR(30)',$true,$false), @('created_at','created_at','TIMESTAMP',$false,$false)
    )
    $tables.order_items = Add-PdmTable $model 'Order Items' 'order_items' @(
        @('id','id','BIGINT',$true,$true), @('order_id','order_id','BIGINT',$true,$false), @('product_id','product_id','BIGINT',$false,$false),
        @('sku','sku','VARCHAR(255)',$false,$false), @('unit_price','unit_price','DECIMAL(15,2)',$true,$false),
        @('quantity','quantity','INT',$true,$false), @('line_total','line_total','DECIMAL(15,2)',$true,$false)
    )
    $tables.order_status_history = Add-PdmTable $model 'Order Status History' 'order_status_history' @(
        @('id','id','BIGINT',$true,$true), @('order_id','order_id','BIGINT',$true,$false), @('changed_by','changed_by','BIGINT',$false,$false),
        @('old_status','old_status','VARCHAR(30)',$false,$false), @('new_status','new_status','VARCHAR(30)',$true,$false), @('created_at','created_at','TIMESTAMP',$true,$false)
    )
    $tables.point_transactions = Add-PdmTable $model 'Point Transactions' 'point_transactions' @(
        @('id','id','BIGINT',$true,$true), @('user_id','user_id','BIGINT',$true,$false), @('order_id','order_id','BIGINT',$false,$false),
        @('type','type','VARCHAR(20)',$true,$false), @('points','points','INT',$true,$false), @('created_at','created_at','TIMESTAMP',$false,$false)
    )

    $references = @(
        (Add-PdmReference $model 'Category classifies product' 'fk_products_category' $tables.categories $tables.products 'category_id' $true),
        (Add-PdmReference $model 'Brand supplies product' 'fk_products_brand' $tables.brands $tables.products 'brand_id' $false),
        (Add-PdmReference $model 'User owns cart' 'fk_carts_user' $tables.users $tables.carts 'user_id' $true),
        (Add-PdmReference $model 'Cart contains item' 'fk_cart_items_cart' $tables.carts $tables.cart_items 'cart_id' $true),
        (Add-PdmReference $model 'Product appears in cart item' 'fk_cart_items_product' $tables.products $tables.cart_items 'product_id' $true),
        (Add-PdmReference $model 'User places order' 'fk_orders_user' $tables.users $tables.orders 'user_id' $true),
        (Add-PdmReference $model 'Order contains item' 'fk_order_items_order' $tables.orders $tables.order_items 'order_id' $true),
        (Add-PdmReference $model 'Product is recorded in order item' 'fk_order_items_product' $tables.products $tables.order_items 'product_id' $false),
        (Add-PdmReference $model 'Order records status history' 'fk_status_history_order' $tables.orders $tables.order_status_history 'order_id' $true),
        (Add-PdmReference $model 'User changes order status' 'fk_status_history_user' $tables.users $tables.order_status_history 'changed_by' $false),
        (Add-PdmReference $model 'User receives point transaction' 'fk_point_transactions_user' $tables.users $tables.point_transactions 'user_id' $true),
        (Add-PdmReference $model 'Order creates point transaction' 'fk_point_transactions_order' $tables.orders $tables.point_transactions 'order_id' $false)
    )

    foreach ($reference in $references) {
        if ($reference.Joins.Count -gt 0) {
            $desiredCode = $script:ReferenceForeignCodes[$reference.ObjectID]
            $null = $reference.Joins.Item(0).ChildTableColumn.SetNameAndCode($desiredCode, $desiredCode)
        }
    }
    # Reference creation may copy the foreign key name back to a referenced
    # primary key. The Laravel schema uses the conventional `id` primary key.
    foreach ($table in $tables.Values) {
        foreach ($column in $table.Columns) {
            if ($column.Primary) {
                $column.Name = 'id'
                $column.Code = 'id'
            }
        }
    }
    foreach ($reference in $references) {
        if ($reference.Joins.Count -gt 0) {
            $desiredCode = $script:ReferenceForeignCodes[$reference.ObjectID]
            $null = $reference.Joins.Item(0).ChildTableColumn.SetNameAndCode($desiredCode, $desiredCode)
        }
    }
    foreach ($table in $tables.Values) {
        foreach ($column in $table.Columns) {
            if ($column.Primary) {
                $column.Name = 'id'
                $column.Code = 'id'
            }
        }
    }
    Set-TableForeignColumns $tables.products @('id','sku','name','price','sale_price','stock_quantity','component_type','catalog_status') @('category_id','brand_id')
    Set-TableForeignColumns $tables.carts @('id','updated_at') @('user_id')
    Set-TableForeignColumns $tables.cart_items @('id','quantity') @('cart_id','product_id')
    Set-TableForeignColumns $tables.orders @('id','order_code','subtotal','shipping_fee','total','payment_method','payment_status','status','created_at') @('user_id')
    Set-TableForeignColumns $tables.order_items @('id','sku','unit_price','quantity','line_total') @('order_id','product_id')
    Set-TableForeignColumns $tables.order_status_history @('id','old_status','new_status','created_at') @('order_id','changed_by')
    Set-TableForeignColumns $tables.point_transactions @('id','type','points','created_at') @('user_id','order_id')
    $symbols = @{}
    foreach ($key in $tables.Keys) { $symbols[$key] = $diagram.AttachObject($tables[$key]) }
    foreach ($reference in $references) {
        $foreignCode = $reference.ChildTable.Code
        $primaryCode = $reference.ParentTable.Code
        $null = $diagram.AttachLinkObject($reference, $symbols[$foreignCode], $symbols[$primaryCode])
    }
    $null = $diagram.AutoLayoutWithOptions(2, 2, $false)
    $diagram.ExportImage((Join-Path $imageDir 'elite-pc-pdm.png'))
    $model.Save((Join-Path $sourceDir 'elite_pc_physical_model.pdm'), $true, '')
    $model.Close()
}

Build-UseCaseDiagram 'usecase-overall' 'Overall Use Case Diagram' @('Visitor', 'Customer', 'Administrator') @(
    'Browse catalog', 'Search and filter products', 'Use PC Builder', 'Manage cart', 'Place order', 'Track order in real time',
    'Manage catalog', 'Manage orders', 'View dashboard and customer data'
) @(
    @('Visitor','Browse catalog'), @('Visitor','Search and filter products'), @('Visitor','Use PC Builder'),
    @('Customer','Browse catalog'), @('Customer','Use PC Builder'), @('Customer','Manage cart'), @('Customer','Place order'), @('Customer','Track order in real time'),
    @('Administrator','Manage catalog'), @('Administrator','Manage orders'), @('Administrator','View dashboard and customer data')
)

Build-UseCaseDiagram 'usecase-visitor' 'Visitor Use Case Diagram' @('Visitor') @(
    'Browse home and catalog', 'Search products by keyword', 'Filter and sort products', 'View product details',
    'View recommendations', 'Try PC Builder', 'Register account', 'Log in'
) @(
    @('Visitor','Browse home and catalog'), @('Visitor','Search products by keyword'), @('Visitor','Filter and sort products'),
    @('Visitor','View product details'), @('Visitor','View recommendations'), @('Visitor','Try PC Builder'),
    @('Visitor','Register account'), @('Visitor','Log in')
)

Build-UseCaseDiagram 'usecase-customer' 'Customer Use Case Diagram' @('Customer') @(
    'Manage profile and password', 'Choose interface language', 'Manage shopping cart', 'Build a compatible PC',
    'Add complete build to cart', 'Checkout with cash on delivery', 'Checkout with VietQR', 'View order history',
    'Track order status in real time', 'View loyalty points', 'Log out'
) @(
    @('Customer','Manage profile and password'), @('Customer','Choose interface language'), @('Customer','Manage shopping cart'),
    @('Customer','Build a compatible PC'), @('Customer','Add complete build to cart'), @('Customer','Checkout with cash on delivery'),
    @('Customer','Checkout with VietQR'), @('Customer','View order history'), @('Customer','Track order status in real time'),
    @('Customer','View loyalty points'), @('Customer','Log out')
)

Build-UseCaseDiagram 'usecase-administrator' 'Administrator Use Case Diagram' @('Administrator') @(
    'View operational dashboard', 'Manage products', 'Manage categories and brands', 'Manage orders',
    'Confirm bank transfer', 'Update order status', 'Manage customers', 'View Customer 360 profile',
    'Run abandoned cart automation', 'View automation logs'
) @(
    @('Administrator','View operational dashboard'), @('Administrator','Manage products'), @('Administrator','Manage categories and brands'),
    @('Administrator','Manage orders'), @('Administrator','Confirm bank transfer'), @('Administrator','Update order status'),
    @('Administrator','Manage customers'), @('Administrator','View Customer 360 profile'),
    @('Administrator','Run abandoned cart automation'), @('Administrator','View automation logs')
)

Build-ConceptualModel
Build-PhysicalModel

[System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd) | Out-Null
Write-Output "PowerDesigner source files: $sourceDir"
Write-Output "Diagram images: $imageDir"
