import sys
t="""Silk Weave turns the dial into a Kanchipuram saree. Its persona is the professional who loves heritage craft but wants clear, data-first time. Colours are harmonious by proportion: 60% maroon shot silk, 30% aubergine pallu, 10% zari gold, with gold saved for time and progress. Functionally, steps weave the korvai join: twenty temple teeth, 500 steps each, led by a shuttle, and a lotus knot marks the goal. The serif time reads instantly; date, steps, heart rate and battery sit in ivory on calm ground. The zari ring stays decorative, and the Always-On face holds time and date in place."""
n=len(t.split());print(n);assert 50<=n<=100
open(sys.argv[1]+'/Design Description.txt','w',encoding='utf8').write(f"""Participant Name: [your name]
Design Title: Silk Weave
Tool Used: Adobe Illustrator
Theme / Category: Luxury Heritage / Fitness & Metrics
Package Name: 01_Silk_Weave.zip

Concept Rationale ({n} words)
{t}

Fonts (SIL Open Font License, free for commercial use; files in Fonts folder)
- Cormorant Garamond Bold (time, lining figures)
- Jost Medium (date and values)
""")
from PIL import Image;import numpy as np
a=np.asarray(Image.open(sys.argv[1]+'/Previews/Silk_Weave_02_AOD.png').convert('RGBA')).astype(float);l=a[...,:3].max(-1);print('AOD lit',(l>25).mean()*1.273, 'mean lum',(a[...,:3].mean(-1)/255).mean()*1.273)
