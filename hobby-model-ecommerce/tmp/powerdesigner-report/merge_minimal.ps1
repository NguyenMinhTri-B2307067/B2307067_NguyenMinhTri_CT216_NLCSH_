$ErrorActionPreference='Stop'
$template='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\template-converted.docx'
$body='G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\elite-pc-report-english-body.docx'
$stage='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\english-report-stage.docx'
$word=New-Object -ComObject Word.Application; $word.Visible=$false; $word.DisplayAlerts=0
try {
  $document=$word.Documents.Open($template,$false,$false)
  $pageThreeStart=$document.GoTo(1,1,3).Start
  $null=$document.Range($pageThreeStart,$document.Content.End-1).Delete()
  $insert=$document.Range($document.Content.End-1,$document.Content.End-1)
  $insert.InsertFile($body)
  $document.SaveAs2($stage,16)
  Write-Output ('STAGE='+$stage)
  $document.Close($false)
}
finally { $word.Quit(); [Runtime.InteropServices.Marshal]::FinalReleaseComObject($word)|Out-Null }
