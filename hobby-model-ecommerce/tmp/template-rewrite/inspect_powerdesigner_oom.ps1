$ErrorActionPreference = 'Stop'
$PdOOM_Model = 403775584
$PdOOM_Actor = 403775745
$PdOOM_UseCase = 403775746
$PdOOM_UseCaseAssociation = 403775603
$PdOOM_UseCaseDiagram = 403775744
$pd = New-Object -ComObject PowerDesigner.Application
try {
    $pd.InteractiveMode = 0
    $model = $pd.CreateModel($PdOOM_Model, '|Diagram=UseCaseDiagram', 0)
    $diagram = if ($model.UseCaseDiagrams.Count -gt 0) { $model.UseCaseDiagrams.Item(0) } else { $model.CreateObject($PdOOM_UseCaseDiagram) }
    $actor = $model.CreateObject($PdOOM_Actor)
    $useCase = $model.CreateObject($PdOOM_UseCase)
    $association = $model.CreateObject($PdOOM_UseCaseAssociation)
    'MODEL_MEMBERS'
    $model | Get-Member | Where-Object {$_.Name -match 'UseCase|Diagram|Package'} | Format-Table -AutoSize
    'DIAGRAM_MEMBERS'
    $diagram | Get-Member | Where-Object {$_.Name -match 'Attach|Layout|Export|Display'} | Format-Table -AutoSize
    'ASSOCIATION_MEMBERS'
    $association | Get-Member | Where-Object {$_.Name -match 'Actor|UseCase|Source|Destination|Type|Stereotype|Orientation'} | Format-Table -AutoSize
    'ACTOR_MEMBERS'
    $actor | Get-Member | Where-Object {$_.Name -match 'Name|Code'} | Format-Table -AutoSize
    $model.Close()
}
finally {
    [Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd) | Out-Null
}
