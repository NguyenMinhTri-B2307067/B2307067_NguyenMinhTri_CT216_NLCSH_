$ErrorActionPreference = 'Stop'
$outDir = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\test-output'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$PdPDM_Model = -840675807
$PdPDM_Table = 940288576
$PdPDM_Column = 940288577
$PdPDM_Key = 940288580
$PdPDM_Reference = 1852601152

$pd = New-Object -ComObject PowerDesigner.Application
try {
    $pd.InteractiveMode = 0
    $model = $pd.CreateModel($PdPDM_Model, '|Diagram=PhysicalDiagram', 0)
    $model.Name = 'ELITE PC Test Model'
    $model.Code = 'ELITE_PC_TEST'
    $diagram = $model.PhysicalDiagrams.Item(0)
    $diagram.Name = 'Entity Relationship Diagram'

    $users = $model.CreateObject($PdPDM_Table)
    $users.Name = 'Users'
    $users.Code = 'users'
    $id = $users.CreateObject($PdPDM_Column)
    $id.Name = 'Identifier'
    $id.Code = 'id'
    $id.DataType = 'BIGINT'
    $id.Mandatory = $true
    $id.Primary = $true
    $userKey = $users.CreateObject($PdPDM_Key)
    $userKey.Name = 'Primary key'
    $userKey.Code = 'pk_users'
    $userKey.Primary = $true
    $null = $userKey.Columns.Add($id)

    $orders = $model.CreateObject($PdPDM_Table)
    $orders.Name = 'Orders'
    $orders.Code = 'orders'
    $uid = $orders.CreateObject($PdPDM_Column)
    $uid.Name = 'User identifier'
    $uid.Code = 'user_id'
    $uid.DataType = 'BIGINT'
    $uid.Mandatory = $true
    $ref = $model.CreateObject($PdPDM_Reference)
    $ref.Name = 'User places orders'
    $ref.Code = 'fk_orders_users'
    $ref.ParentTable = $orders
    $ref.ChildTable = $users
    $ref.ParentKey = $userKey
    $ref.Mandatory = $true
    if ($ref.Joins.Count -gt 0) {
        $ref.Joins.Item(0).ParentTableColumn = $uid
    }
    $oid = $orders.Columns.CreateNew()
    $oid.Name = 'Identifier'
    $oid.Code = 'id'
    $oid.DataType = 'BIGINT'
    $oid.Mandatory = $true
    $oid.Primary = $true

    $s1 = $diagram.AttachObject($users)
    $s2 = $diagram.AttachObject($orders)
    $diagram.AttachLinkObject($ref, $s1, $s2) | Out-Null
    $diagram.AutoLayoutWithOptions(2, 2, $false) | Out-Null
    $diagram.ExportImage((Join-Path $outDir 'test-erd.png'))
    $model.Save((Join-Path $outDir 'test-erd.pdm'), $true, '')
    Write-Output ('MODEL=' + $model.Filename)
    Write-Output ('TABLES=' + $model.Tables.Count)
    Write-Output ('JOIN_PARENT=' + $ref.Joins.Item(0).ParentTableColumn.Code)
    Write-Output ('JOIN_CHILD=' + $ref.Joins.Item(0).ChildTableColumn.Code)
    foreach ($c in $orders.Columns) { Write-Output ('ORDER_COL=' + $c.Code + ';PRIMARY=' + $c.Primary) }
    $model.Close()
}
finally {
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd) | Out-Null
}
