$ErrorActionPreference='Stop'
$source='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\english-report-sections.docx'
$final='G:\HK3-2026\CT216H\hobby-model-ecommerce\output\docs\bao-cao-nien-luan-elite-pc-english-powerdesigner-final.docx'
$pdf='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\bao-cao-nien-luan-elite-pc-english-powerdesigner-final.pdf'
$word=New-Object -ComObject Word.Application; $word.Visible=$false; $word.DisplayAlerts=0
try{
  $document=$word.Documents.Open($source,$false,$false)
  foreach($toc in $document.TablesOfContents){$toc.Update()}
  $document.Repaginate()
  $document.SaveAs2($final,16)
  $document.ExportAsFixedFormat($pdf,17)
  Write-Output ('PAGES='+$document.ComputeStatistics(2))
  Write-Output ('WORDS='+$document.ComputeStatistics(0))
  Write-Output ('FINAL='+$final)
  Write-Output ('PDF='+$pdf)
  $document.Close($false)
}
finally{$word.Quit();[Runtime.InteropServices.Marshal]::FinalReleaseComObject($word)|Out-Null}
