param([string]$src)
$dst="$env:LOCALAPPDATA\Microsoft\Windows\Fonts"; New-Item -ItemType Directory -Force $dst | Out-Null
Add-Type -Namespace W -Name G -MemberDefinition '[DllImport("gdi32.dll",CharSet=CharSet.Unicode)] public static extern int AddFontResourceW(string f);'
Get-ChildItem $src -Filter *.ttf | ForEach-Object {
  $t="$dst\$($_.Name)"; if(-not (Test-Path $t)){ Copy-Item $_.FullName $t }
  New-ItemProperty 'HKCU:\Software\Microsoft\Windows NT\CurrentVersion\Fonts' -Name "$($_.BaseName) (TrueType)" -Value $t -Force | Out-Null
  "$($_.Name) $([W.G]::AddFontResourceW($t))" }
