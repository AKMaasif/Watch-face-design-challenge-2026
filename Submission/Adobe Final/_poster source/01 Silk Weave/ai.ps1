param([string]$jsx,[string]$out,[string]$name="Silk Weave")
$root=($PSScriptRoot -replace '\\','/')
New-Item -ItemType Directory -Force $out | Out-Null
$s=[IO.File]::ReadAllText((Join-Path $PSScriptRoot $jsx)).Replace('#target illustrator','').Replace('@ROOT@',$root).Replace('@OUT@',($out -replace '\\','/')).Replace('@NAME@',$name)
$ai=New-Object -ComObject Illustrator.Application
try{ $ai.DoJavaScript($s) }catch{ $_.Exception.Message; $_.Exception.InnerException.Message }
