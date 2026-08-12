$ErrorActionPreference='Stop'
$stage='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\english-report-stage.docx'
$stage2='G:\HK3-2026\CT216H\hobby-model-ecommerce\tmp\powerdesigner-report\english-report-sections.docx'
$word=New-Object -ComObject Word.Application; $word.Visible=$false; $word.DisplayAlerts=0
try {
  $document=$word.Documents.Open($stage,$false,$false)
  $bodyStart=$document.GoTo(1,1,3).Start
  $document.Range($bodyStart,$bodyStart).InsertBreak(3)

  $coverEnd=$document.GoTo(1,1,3).Start
  foreach($paragraph in $document.Range(0,$coverEnd).Paragraphs){
    try{$paragraph.Range.ParagraphFormat.OutlineLevel=10}catch{}
  }

  $sectionCount=$document.Sections.Count
  for($sectionIndex=1;$sectionIndex -le $sectionCount;$sectionIndex++){
    $section=$document.Sections.Item($sectionIndex)
    $section.PageSetup.DifferentFirstPageHeaderFooter=0
    $section.PageSetup.OddAndEvenPagesHeaderFooter=0
    $footer=$section.Footers.Item(1)
    $footer.LinkToPrevious=$false
    $footer.Range.Text=''
    if($sectionIndex -gt 1){
      $footer.Range.ParagraphFormat.Alignment=1
      $fieldRange=$footer.Range
      $null=$footer.Range.Fields.Add($fieldRange,-1,'PAGE',$true)
      if($sectionIndex -eq $sectionCount){
        $footer.PageNumbers.NumberStyle=0
        $footer.PageNumbers.RestartNumberingAtSection=$true
        $footer.PageNumbers.StartingNumber=1
      }else{
        $footer.PageNumbers.NumberStyle=2
        $footer.PageNumbers.RestartNumberingAtSection=($sectionIndex -eq 2)
        if($sectionIndex -eq 2){$footer.PageNumbers.StartingNumber=1}
      }
    }
  }
  $document.SaveAs2($stage2,16)
  Write-Output ('SECTIONS='+$sectionCount)
  Write-Output ('STAGE2='+$stage2)
  $document.Close($false)
}
finally{$word.Quit();[Runtime.InteropServices.Marshal]::FinalReleaseComObject($word)|Out-Null}
