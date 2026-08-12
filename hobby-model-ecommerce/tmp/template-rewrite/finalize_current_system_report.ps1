$ErrorActionPreference = 'Stop'

$documentPath = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.docx'
$pdfPath = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.pdf'

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $document = $word.Documents.Open($documentPath, $false, $false)
    foreach ($story in $document.StoryRanges) {
        $range = $story
        while ($null -ne $range) {
            foreach ($field in $range.Fields) { $null = $field.Update() }
            $range = $range.NextStoryRange
        }
    }
    foreach ($toc in $document.TablesOfContents) { $toc.Update() }
    foreach ($tof in $document.TablesOfFigures) { $tof.Update() }
    $document.Repaginate()
    $document.Save()
    $document.ExportAsFixedFormat($pdfPath, 17)
    Write-Output ('PAGES=' + $document.ComputeStatistics(2))
    Write-Output ('WORDS=' + $document.ComputeStatistics(0))
    Write-Output ('TABLES=' + $document.Tables.Count)
    Write-Output ('PDF=' + $pdfPath)
    $document.Close($false)
}
finally {
    $word.Quit()
    [Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
}
