S="C:/Users/pc/AppData/Local/Temp/claude/2f01957f105e2de8/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad"; cd "D:/Watch Face Design/Posters/05. Kite Festival"
mkdir -p "$S/kf"; python tex.py "$S/kf"
"D:/Watch Face Design/_render_env/Scripts/python.exe" set.py "$S/kf/r" $1 $2 "$S/kf" 2>&1 | grep -iE "error|line |Traceback|Saved"
python comp.py "$S/kf/r" "D:/Watch Face Design/Designs V2/05. Kite Festival/KiteFestival_466_Active.png" "$S/kf/c.png" && python type.py "$S/kf/c.png" "$S/kf/p.png"
