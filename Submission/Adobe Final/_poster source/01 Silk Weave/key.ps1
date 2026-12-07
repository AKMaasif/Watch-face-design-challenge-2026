param([int]$h,[int]$vk)
Add-Type @"
using System;using System.Runtime.InteropServices;public class K{[DllImport("user32.dll")]public static extern bool PostMessage(IntPtr h,uint m,IntPtr w,IntPtr l);}
"@
[void][K]::PostMessage([IntPtr]$h,0x100,[IntPtr]$vk,[IntPtr]0x1C0001);Start-Sleep -m 80;[void][K]::PostMessage([IntPtr]$h,0x101,[IntPtr]$vk,[IntPtr]0xC01C0001)
