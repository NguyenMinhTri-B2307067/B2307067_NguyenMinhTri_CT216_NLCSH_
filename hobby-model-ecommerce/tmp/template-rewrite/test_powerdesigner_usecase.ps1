$ErrorActionPreference = 'Stop'
$outDir = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\diagram-work'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$PdOOM_Model = 403775584
$PdOOM_Actor = 403775745
$PdOOM_UseCase = 403775746
$PdOOM_UseCaseAssociation = 403775603
$PdOOM_UseCaseDiagram = 403775744
$pd = New-Object -ComObject PowerDesigner.Application
try {
    $pd.InteractiveMode = 0
    $model = $pd.CreateModel($PdOOM_Model, '', 0)
    $model.Name = 'ELITE PC Use Case Model'
    $model.Code = 'ELITE_PC_UC'
    $diagram = $model.CreateObject($PdOOM_UseCaseDiagram)
    $diagram.Name = 'Visitor Use Case Diagram'
    $actor = $model.CreateObject($PdOOM_Actor)
    $actor.Name = 'Visitor'
    $actor.Code = 'VISITOR'
    $useCase = $model.CreateObject($PdOOM_UseCase)
    $useCase.Name = 'Browse products'
    $useCase.Code = 'BROWSE_PRODUCTS'
    $association = $model.CreateObject($PdOOM_UseCaseAssociation)
    $association.Name = 'Browses'
    $association.Code = 'UC_ASSOC_01'
    $association.Source = $actor
    $association.Destination = $useCase
    $actorSymbol = $diagram.AttachObject($actor)
    $useCaseSymbol = $diagram.AttachObject($useCase)
    $null = $diagram.AttachLinkObject($association, $actorSymbol, $useCaseSymbol)
    $null = $diagram.AutoLayoutWithOptions(2, 2, $false)
    $diagram.ExportImage((Join-Path $outDir 'visitor-test.png'))
    $model.Save((Join-Path $outDir 'visitor-test.oom'), $true, '')
    Write-Output ('IMAGE=' + (Join-Path $outDir 'visitor-test.png'))
    Write-Output ('MODEL=' + (Join-Path $outDir 'visitor-test.oom'))
    $model.Close()
}
finally {
    [Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd) | Out-Null
}
