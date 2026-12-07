param([int]$h,[string]$o)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;using System.Runtime.InteropServices;public class SW{[StructLayout(LayoutKind.Sequential)]public struct R{public int l,t,r,b;}[DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);[DllImport("user32.dll")]public static extern bool PrintWindow(IntPtr h,IntPtr d,uint f);}
"@
$r=New-Object SW+R;[void][SW]::GetWindowRect([IntPtr]$h,[ref]$r);"$($r.l) $($r.t) $($r.r) $($r.b)"
$b=New-Object Drawing.Bitmap(($r.r-$r.l),($r.b-$r.t));$g=[Drawing.Graphics]::FromImage($b);$d=$g.GetHdc();[void][SW]::PrintWindow([IntPtr]$h,$d,2);$g.ReleaseHdc($d);$b.Save($o)
