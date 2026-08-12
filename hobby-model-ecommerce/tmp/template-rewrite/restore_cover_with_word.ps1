$ErrorActionPreference = 'Stop'

$reportPath = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.docx'
$referencePath = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\reference-template.docx'

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $report = $word.Documents.Open($reportPath, $false, $false)
    $reference = $word.Documents.Open($referencePath, $false, $true)

    for ($index = 1; $index -le 67; $index++) {
        $report.Paragraphs.Item($index).Format = $reference.Paragraphs.Item($index).Format.Duplicate
        $report.Paragraphs.Item($index).Range.Font = $reference.Paragraphs.Item($index).Range.Font.Duplicate
    }
    foreach ($index in 19, 51) {
        $titleRange = $report.Paragraphs.Item($index).Range.Duplicate
        $titleRange.End = $titleRange.End - 1
        $titleRange.Font.Size = 15
    }

    $reference.Saved = $true
    $report.Repaginate()
    $report.Save()
    Write-Output ('PAGES=' + $report.ComputeStatistics(2))
    Write-Output ('OUTPUT=' + $reportPath)
    $report.Saved = $true
}
finally {
    $word.Quit()
    [Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
}
