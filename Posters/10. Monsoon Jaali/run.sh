S="C:/Users/pc/AppData/Local/Temp/claude/d934f67eaa9a37de/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad"; cd "D:/Watch Face Design/Posters/10. Monsoon Jaali"
mkdir -p "$S/mjp"; python tex.py "$S/mjp"
"D:/Watch Face Design/_render_env/Scripts/python.exe" set.py "$S/mjp/r" $1 $2 "$S/mjp" 2>&1 | grep -iE "error|line |Traceback|Saved"
python comp.py "$S/mjp/r" "D:/Watch Face Design/Designs V2/10. Monsoon Jaali/MonsoonJaali_466_Active.png" "$S/mjp/c.png" && python type.py "$S/mjp/c.png" "$S/mjp/p.png"
