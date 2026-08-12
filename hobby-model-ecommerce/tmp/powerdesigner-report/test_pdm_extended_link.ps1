$ErrorActionPreference='Stop'
$outDir='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\test-output'
$pd=New-Object -ComObject PowerDesigner.Application; $pd.InteractiveMode=0
$model=$pd.CreateModel(-840675807,'|Diagram=PhysicalDiagram',0); $diagram=$model.PhysicalDiagrams.Item(0)
$users=$model.CreateObject(940288576); $users.SetNameAndCode('Users','users')|Out-Null
$uid=$users.CreateObject(940288577); $uid.SetNameAndCode('id','id')|Out-Null; $uid.DataType='BIGINT'; $uid.Primary=$true
$orders=$model.CreateObject(940288576); $orders.SetNameAndCode('Orders','orders')|Out-Null
$oid=$orders.CreateObject(940288577); $oid.SetNameAndCode('id','id')|Out-Null; $oid.DataType='BIGINT'; $oid.Primary=$true
$fk=$orders.CreateObject(940288577); $fk.SetNameAndCode('user_id  FK','user_id')|Out-Null; $fk.DataType='BIGINT'; $fk.Mandatory=$true
$link=$model.CreateObject(868735579); $link.Name='one user places many orders'; $link.Code='rel_orders_users'; $link.Object1=$orders; $link.Object2=$users
$s1=$diagram.AttachObject($users); $s2=$diagram.AttachObject($orders); $null=$diagram.AttachLinkObject($link,$s2,$s1)
$null=$diagram.AutoLayoutWithOptions(2,2,$false); $diagram.ExportImage((Join-Path $outDir 'test-pdm-extended.png'))
$model.Save((Join-Path $outDir 'test-pdm-extended.pdm'),$true,''); $model.Close(); [Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd)|Out-Null
