$ErrorActionPreference = 'Stop'
$outDir = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\test-output'
$app = New-Object -ComObject PowerDesigner.Application
$app.InteractiveMode = 0
$model = $app.CreateModel(1027358876, '', 0)
$model.Name = 'Checkout Process'
$diagram = $model.CreateObject(-764527248)
$diagram.Name = 'Checkout Process'

function Add-Node([int]$kind, [string]$name, [int]$left, [int]$top, [int]$right, [int]$bottom) {
    $node = $model.CreateObject($kind)
    $node.Name = $name
    $symbol = $diagram.AttachObject($node)
    return @{ Node = $node; Symbol = $symbol }
}

function Add-Flow($source, $destination, [string]$name = '') {
    $flow = $model.CreateObject(-764527243)
    if ([string]::IsNullOrWhiteSpace($name)) { $name = 'Next' }
    $flow.Name = $name
    $flow.Source = $source.Node
    $flow.Destination = $destination.Node
    $null = $diagram.AttachLinkObject($flow, $source.Symbol, $destination.Symbol)
}

$start = Add-Node -kind -764527236 -name 'Start' -left 1000 -top 5000 -right 1800 -bottom 5800
$cart = Add-Node -kind -764527244 -name 'Review cart' -left 2500 -top 4800 -right 4300 -bottom 6000
$validate = Add-Node -kind -764527244 -name 'Validate stock and compatibility' -left 5200 -top 4800 -right 7900 -bottom 6000
$decision = Add-Node -kind -764527242 -name 'Valid order' -left 8700 -top 4800 -right 10100 -bottom 6000
$order = Add-Node -kind -764527244 -name 'Create order' -left 11100 -top 4800 -right 12900 -bottom 6000
$end = Add-Node -kind -764527235 -name 'Complete' -left 13800 -top 5000 -right 14600 -bottom 5800

Add-Flow $start $cart
Add-Flow $cart $validate
Add-Flow $validate $decision
Add-Flow $decision $order 'Yes'
Add-Flow $order $end

$png = Join-Path $outDir 'test-bpm.png'
$bpm = Join-Path $outDir 'test-bpm.bpm'
$null = $diagram.AutoLayoutWithOptions(2, 2, $false)
$diagram.ExportImage($png)
$model.Save($bpm, $true, '')
Write-Output "MODEL=$bpm"
Write-Output "PROCESSES=$($model.Processes.Count)"
$model.Close()
$app.Quit()
