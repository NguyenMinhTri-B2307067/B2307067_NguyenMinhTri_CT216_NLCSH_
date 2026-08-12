$ErrorActionPreference='Stop'
$modelPath='G:\HK3-2026\CT216H\hobby-model-ecommerce\output\powerdesigner\elite_pc_data_model.pdm'
$imagePath='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\final-images\erd.png'
$pd=New-Object -ComObject PowerDesigner.Application
$pd.InteractiveMode=0
try {
    $model=$pd.OpenModel($modelPath, 0)
    $diagram=$model.PhysicalDiagrams.Item(0)
    $diagram.ExportImage($imagePath)
    Write-Output ('ERD='+$imagePath)
    $model.Close()
}
finally {
    [Runtime.InteropServices.Marshal]::FinalReleaseComObject($pd)|Out-Null
}
