S="C:/Users/pc/AppData/Local/Temp/claude/d934f67eaa9a37de/43e5b68a-6153-4953-9ff9-1c86be1370a8/scratchpad"; cd "D:/Watch Face Design/Posters/07. Filter Coffee"
mkdir -p "$S/fc"; python tex.py "$S/fc"
"D:/Watch Face Design/_render_env/Scripts/python.exe" set.py "$S/fc/r" $1 $2 "$S/fc" 2>&1 | grep -iE "error|line |Traceback|Saved"
python comp.py "$S/fc/r" "D:/Watch Face Design/Designs V2/07. Filter Coffee/FilterCoffee_466_Active.png" "$S/fc/c.png" && python type.py "$S/fc/c.png" "$S/fc/p.png"
