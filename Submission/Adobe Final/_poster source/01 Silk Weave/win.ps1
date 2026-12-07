Add-Type @"
using System;using System.Text;using System.Collections.Generic;using System.Runtime.InteropServices;
public class EW{public delegate bool P(IntPtr h,IntPtr l);[DllImport("user32.dll")]public static extern bool EnumWindows(P p,IntPtr l);[DllImport("user32.dll")]public static extern bool EnumChildWindows(IntPtr h,P p,IntPtr l);[DllImport("user32.dll")]public static extern uint GetWindowThreadProcessId(IntPtr h,out uint p);[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern int GetWindowTextW(IntPtr h,StringBuilder s,int n);[DllImport("user32.dll",CharSet=CharSet.Unicode)]public static extern int GetClassNameW(IntPtr h,StringBuilder s,int n);[DllImport("user32.dll")]public static extern bool IsWindowVisible(IntPtr h);
public static string D(IntPtr h){var a=new StringBuilder(200);var b=new StringBuilder(200);GetWindowTextW(h,a,200);GetClassNameW(h,b,200);return h+" | "+a+" | "+b+" | "+IsWindowVisible(h);}
public static List<string> L(uint pid){var r=new List<string>();EnumWindows((h,l)=>{uint p;GetWindowThreadProcessId(h,out p);if(p==pid&&IsWindowVisible(h)){r.Add(D(h));if(!D(h).Contains("| illustrator |"))EnumChildWindows(h,(c,m)=>{r.Add("    "+D(c));return true;},IntPtr.Zero);}return true;},IntPtr.Zero);return r;}}
"@
[EW]::L((Get-Process Illustrator).Id)
