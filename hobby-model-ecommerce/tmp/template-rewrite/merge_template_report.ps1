$ErrorActionPreference = 'Stop'

$template = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\reference-template.docx'
$body = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\template-rewrite\pc-components-ecommerce-builder-body.docx'
$output = 'G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\B2307067_NguyenMinhTri_CT216H_NLCS_PC_Components_Ecommerce_Custom_PC_Builder.docx'

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

function Replace-AllText($document, $findText, $replaceText) {
    $range = $document.Content
    $find = $range.Find
    $find.ClearFormatting()
    $find.Replacement.ClearFormatting()
    $find.Text = $findText
    $find.Replacement.Text = $replaceText
    $find.Forward = $true
    $find.Wrap = 1
    $find.Format = $false
    $find.MatchCase = $false
    $find.MatchWholeWord = $false
    $null = $find.Execute(
        $findText,
        $false,
        $false,
        $false,
        $false,
        $false,
        $true,
        1,
        $false,
        $replaceText,
        2
    )
}

function Replace-ParagraphText($document, $findText, $replaceText, $fontSize = $null) {
    foreach ($paragraph in $document.Paragraphs) {
        $paragraphText = $paragraph.Range.Text.Trim([char]13, [char]7, ' ')
        if ($paragraphText -eq $findText) {
            $paragraph.Range.Text = $replaceText + [char]13
            $paragraph.Range.Font.Name = 'Times New Roman'
            if ($null -ne $fontSize) { $paragraph.Range.Font.Size = $fontSize }
            $paragraph.Range.Font.Bold = 1
            $paragraph.Format.LineSpacingRule = 0
            $paragraph.Format.SpaceBefore = 0
            $paragraph.Format.SpaceAfter = 0
        }
    }
}

try {
    $document = $word.Documents.Open($template, $false, $false)

    $pageThreeStart = $document.GoTo(1, 1, 3).Start
    $null = $document.Range($pageThreeStart, $document.Content.End - 1).Delete()

    Replace-ParagraphText $document 'PERSONAL ASSIGNMENT AND PROJECT MANAGEMENT WEB APPLICATION' 'PC COMPONENTS E-COMMERCE AND CUSTOM PC BUILDER SYSTEM' 15
    Replace-AllText $document 'Tran Thi Thuy Quynh' 'Nguyen Minh Tri'
    Replace-AllText $document 'B2306680' 'B2307067'

    $insert = $document.Range($document.Content.End - 1, $document.Content.End - 1)
    $insert.InsertFile($body)

    $document.SaveAs2($output, 16)
    Write-Output ('OUTPUT=' + $output)
    Write-Output ('PAGES=' + $document.ComputeStatistics(2))
    Write-Output ('WORDS=' + $document.ComputeStatistics(0))
    Write-Output ('SECTIONS=' + $document.Sections.Count)
    $document.Close($false)
}
finally {
    $word.Quit()
    [Runtime.InteropServices.Marshal]::FinalReleaseComObject($word) | Out-Null
}
