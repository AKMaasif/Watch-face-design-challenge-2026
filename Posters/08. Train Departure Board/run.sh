S="C:/Users/pc/AppData/Local/Temp/claude/d934f67eaa9a37de/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad"; cd "D:/Watch Face Design/Posters/08. Train Departure Board"
mkdir -p "$S/tb"; python tex.py "$S/tb"
"D:/Watch Face Design/_render_env/Scripts/python.exe" set.py "$S/tb/r" $1 $2 "$S/tb" 2>&1 | grep -iE "error|line |Traceback|Saved"
python comp.py "$S/tb/r" "D:/Watch Face Design/Designs V2/08. Train Departure Board/TrainBoard_466_Active.png" "$S/tb/c.png" && python type.py "$S/tb/c.png" "$S/tb/p.png"
