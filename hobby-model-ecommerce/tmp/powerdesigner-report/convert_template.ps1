$ErrorActionPreference = 'Stop'
$source = 'C:\Users\nguye\Downloads\[]MauLuanVan-NienLuan.doc'
$docx = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\template-converted.docx'
$pdf = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\template-converted.pdf'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $document = $word.Documents.Open($source, $false, $true)
    $pages = $document.ComputeStatistics(2)
    $document.SaveAs2($docx, 16)
    $document.ExportAsFixedFormat($pdf, 17)
    Write-Output ('PAGES=' + $pages)
    Write-Output ('DOCX=' + $docx)
    Write-Output ('PDF=' + $pdf)
    $document.Close($false)
}
finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
}
