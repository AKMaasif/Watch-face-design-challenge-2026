S="C:/Users/pc/AppData/Local/Temp/claude/2f01957f105e2de8/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad"; cd "D:/Watch Face Design/Posters/06. Street Neon Sign"
mkdir -p "$S/sn"; python tex.py "$S/sn"
"D:/Watch Face Design/_render_env/Scripts/python.exe" set.py "$S/sn/r" $1 $2 "$S/sn" 2>&1 | grep -iE "error|line |Traceback|Saved"
python comp.py "$S/sn/r" "D:/Watch Face Design/Designs V2/06. Street Neon Sign/StreetNeon_466_Active.png" "$S/sn/c.png" && python type.py "$S/sn/c.png" "$S/sn/p.png"
