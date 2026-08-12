$ErrorActionPreference = 'Stop'
$template = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\template-converted.docx'
$body = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\elite-pc-report-english-body.docx'
$final = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\bao-cao-nien-luan-elite-pc-english-powerdesigner-final.docx'
$pdf = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\bao-cao-nien-luan-elite-pc-english-powerdesigner-final.pdf'

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $document = $word.Documents.Open($template, $false, $false)
    $pageThreeStart = $document.GoTo(1, 1, 3).Start
    $null = $document.Range($pageThreeStart, $document.Content.End - 1).Delete()
    $insert = $document.Range($document.Content.End - 1, $document.Content.End - 1)
    $insert.InsertFile($body)

    # Isolate the two exact cover pages from the report body without adding a page.
    $bodyStart = $document.GoTo(1, 1, 3).Start
    $sectionBreak = $document.Range($bodyStart, $bodyStart)
    $sectionBreak.InsertBreak(3)

    $coverEnd = $document.GoTo(1, 1, 3).Start
    $coverRange = $document.Range(0, $coverEnd)
    foreach ($paragraph in $coverRange.Paragraphs) {
        try { $paragraph.Range.ParagraphFormat.OutlineLevel = 10 } catch { }
    }

    # The cover has no page number. Preliminary pages use lower Roman numbers,
    # and the main report restarts with Arabic number one.
    $coverSection = $document.Sections.Item(1)
    $coverSection.PageSetup.DifferentFirstPageHeaderFooter = 0
    $coverSection.PageSetup.OddAndEvenPagesHeaderFooter = 0
    foreach ($footerIndex in 1..3) {
        $footer = $coverSection.Footers.Item($footerIndex)
        $footer.LinkToPrevious = $false
        $footer.Range.Text = ''
    }

    $sectionCount = $document.Sections.Count
    for ($sectionIndex = 2; $sectionIndex -le $sectionCount; $sectionIndex++) {
        $section = $document.Sections.Item($sectionIndex)
        $section.PageSetup.DifferentFirstPageHeaderFooter = 0
        $section.PageSetup.OddAndEvenPagesHeaderFooter = 0
        $footer = $section.Footers.Item(1)
        $footer.LinkToPrevious = $false
        $footer.Range.Text = ''
        $footer.Range.ParagraphFormat.Alignment = 1
        $null = $footer.PageNumbers.Add(1, $true)
        if ($sectionIndex -eq $sectionCount) {
            $footer.PageNumbers.NumberStyle = 0
            $footer.PageNumbers.RestartNumberingAtSection = $true
            $footer.PageNumbers.StartingNumber = 1
        }
        else {
            $footer.PageNumbers.NumberStyle = 2
            $footer.PageNumbers.RestartNumberingAtSection = ($sectionIndex -eq 2)
            if ($sectionIndex -eq 2) { $footer.PageNumbers.StartingNumber = 1 }
        }
    }

    foreach ($toc in $document.TablesOfContents) { $toc.Update() }

    $document.SaveAs2($final, 16)
    $document.Repaginate()
    $pages = $document.ComputeStatistics(2)
    $words = $document.ComputeStatistics(0)
    $document.ExportAsFixedFormat($pdf, 17)
    Write-Output ('FINAL=' + $final)
    Write-Output ('PDF=' + $pdf)
    Write-Output ('PAGES=' + $pages)
    Write-Output ('WORDS=' + $words)
    $document.Close($false)
}
finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
}
