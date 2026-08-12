$ErrorActionPreference = 'Stop'
$outDir = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\test-output'
$pd = New-Object -ComObject PowerDesigner.Application
$pd.InteractiveMode = 0
$model = $pd.CreateModel(-840675807, '|Diagram=PhysicalDiagram', 0)
$options = $model.GetModelOptions()
$options.ReferenceAutoMigrateColumns = $false
$options.ReferencePropagateColumnProperties = $false
$diagram = $model.PhysicalDiagrams.Item(0)

$users = $model.CreateObject(940288576); $users.SetNameAndCode('Users','users') | Out-Null
$userId = $users.CreateObject(940288577); $userId.SetNameAndCode('id','id') | Out-Null; $userId.DataType='BIGINT'; $userId.Primary=$true
$orders = $model.CreateObject(940288576); $orders.SetNameAndCode('Orders','orders') | Out-Null
$orderId = $orders.CreateObject(940288577); $orderId.SetNameAndCode('id','id') | Out-Null; $orderId.DataType='BIGINT'; $orderId.Primary=$true
$userFk = $orders.CreateObject(940288577); $userFk.SetNameAndCode('user_id','user_id') | Out-Null; $userFk.DataType='BIGINT'; $userFk.Mandatory=$true

$ref = $model.CreateObject(1852601152); $ref.SetNameAndCode('User places orders','fk_orders_users') | Out-Null
$ref.ParentTable = $orders
$ref.ChildTable = $users
$join = $ref.Joins.CreateNew(1852601153)
$join.ParentTableColumn = $userFk
$join.ChildTableColumn = $userId
$join.Object1 = $userFk
$join.Object2 = $userId

$s1=$diagram.AttachObject($users); $s2=$diagram.AttachObject($orders)
$null=$diagram.AttachLinkObject($ref,$s2,$s1)
$null=$diagram.AutoLayoutWithOptions(2,2,$false)
$diagram.ExportImage((Join-Path $outDir 'test-pdm-manual.png'))
$model.Save((Join-Path $outDir 'test-pdm-manual.pdm'),$true,'')
Write-Output ('JOINS='+$ref.Joins.Count)
Write-Output ('FK='+$ref.Joins.Item(0).ParentTableColumn.Code)
Write-Output ('O1='+$ref.Joins.Item(0).Object1.Code)
Write-Output ('O2='+$ref.Joins.Item(0).Object2.Code)
$model.Close()
[System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd) | Out-Null
