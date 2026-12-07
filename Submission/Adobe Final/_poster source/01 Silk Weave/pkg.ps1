param([string]$mode="open")
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes
if($mode -eq "open"){ $ai=New-Object -ComObject Illustrator.Application; try{$ai.DoJavaScript('app.userInteractionLevel=UserInteractionLevel.DISPLAYALERTS;app.executeMenuCommand("Package Menu Item");"ok"')}catch{$_.Exception.Message}; exit }
$root=[Windows.Automation.AutomationElement]::RootElement
$p=(Get-Process Illustrator).Id
$c=New-Object Windows.Automation.PropertyCondition([Windows.Automation.AutomationElement]::ProcessIdProperty,[int]$p)
$root.FindAll('Children',$c)|%{ "WIN "+$_.Current.Name+" | "+$_.Current.ClassName; if($_.Current.ClassName -eq '#32770' -or $_.Current.Name -match 'Package'){ $_.FindAll('Descendants',[Windows.Automation.Condition]::TrueCondition)|%{ "   "+$_.Current.ControlType.ProgrammaticName+" | "+$_.Current.Name+" | "+$_.Current.AutomationId+" | "+$_.Current.BoundingRectangle } } }
