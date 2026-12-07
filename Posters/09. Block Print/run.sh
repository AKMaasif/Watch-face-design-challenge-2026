S="C:/Users/pc/AppData/Local/Temp/claude/d934f67eaa9a37de/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad"; cd "D:/Watch Face Design/Posters/09. Block Print"
mkdir -p "$S/bpp"; python tex.py "$S/bpp"
"D:/Watch Face Design/_render_env/Scripts/python.exe" set.py "$S/bpp/r" $1 $2 "$S/bpp" 2>&1 | grep -iE "error|line |Traceback|Saved"
python comp.py "$S/bpp/r" "D:/Watch Face Design/Designs V2/09. Block Print/BlockPrint_466_Active.png" "$S/bpp/c.png" && python type.py "$S/bpp/c.png" "$S/bpp/p.png"
