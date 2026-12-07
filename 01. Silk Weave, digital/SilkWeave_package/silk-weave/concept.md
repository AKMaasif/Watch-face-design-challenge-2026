# Silk Weave — Concept Note

**Design Title:** Silk Weave
**Theme / Category:** Luxury Heritage / Fitness & Metrics
**Canvas:** 466 × 466 round (primary) · 390 × 450 rounded-square (variant)
**States:** Active · Always-On (AOD) · Complications (goal complete, "Goal Woven")

## Figma description (2–3 sentences)
Silk Weave turns the dial into a living Kanchipuram silk saree: a shot-silk maroon and aubergine weave framed by a gold zari temple border. Your step goal is a single gold thread that a weaving shuttle carries over and under the warp as you walk. When you reach the goal, the thread ties off in a small lotus knot. The gold time sits at the centre, large and easy to read at a glance.

## Adobe description (50–100 words)
Silk Weave is made for the professional who loves heritage craft and still wants a clear, data-first watch. The palette is about 60% Kanchipuram maroon, 30% aubergine shot-silk and korvai border, and 10% gold. That gold goes only on the time and the step thread, so the eye lands on what matters first. Every step pulls a gold thread through the weave, which turns a step goal into slow, satisfying craftsmanship. The large serif time can be read in a second. Steps, heart rate, battery and date sit in calm ivory inside the inner circle. The temple-border ring stays purely decorative.

## Fonts (all free for commercial use)
| Use | Font | Weight | Licence | Download |
|---|---|---|---|---|
| Time (lining figures) | Cormorant Garamond | Bold 700 | SIL Open Font License 1.1 | https://fonts.google.com/specimen/Cormorant+Garamond |
| Date, values | Jost | Medium 500 | SIL Open Font License 1.1 | https://fonts.google.com/specimen/Jost |
| Hero title only | Cormorant Garamond Italic | SemiBold 600 | SIL OFL 1.1 | (same as above) |
| Hero subtitle only | Jost | Regular 400 | SIL OFL 1.1 | (same as above) |

The main SVGs have all text converted to outlines, so there are no missing fonts. The `_LiveText` SVGs keep editable text. Cormorant Garamond defaults to old-style numerals, so in Figma or Illustrator set **Lining figures** (Figma: Type details → Numbers → Lining; Illustrator: OpenType panel → Tabular/Proportional Lining) on the time.

## Sizes (checked)
- Text: time 134 px, values 26 px, date 24 px, battery 22 px (minimum 22 ≥ 21 ✔)
- Icons: steps 26 × 29, heart 28 × 27, battery 38 × 26 px (all ≥ 25 ✔)
- All data sits within r ≈ 191 px of centre. The inner dial edge is r = 202.5, and the ring from 202.5 to 233 is decoration only ✔
- AOD: about 4.6% of pixels lit ✔ (target < 15%)

## Layer structure (SVG `<g id>` → Illustrator/Figma layer names)
```
SilkWeave_<State>_466x466
├─ Ring_ZariBorder            (Zari_Base_Korvai, Zari_Hairlines, Zari_TempleSpires/Zari_TempleSpire_01–24,
│                              Zari_MangoButas/Zari_MangoButa_01–24, Zari_BeadChain, Zari_EdgeBevel)
├─ BG_SilkWeave               (Weave_Base, Weave_Weft_Aubergine, Weave_Warp_Maroon, Weave_SilkSheen, Weave_CenterShade)
├─ BG_DialVignette, BG_DialInnerShadow
├─ Date_DayDate               (Date_DayDate_Value__Jost-Medium_24px, Date_Ornaments)
├─ Time_Digital               (Time_Digital_Shadow__…, Time_Digital_Value__CormorantGaramond-Bold_134px)
├─ Complication_Steps         (Steps_ThreadProgress: Thread_Track_Remaining, Thread_StartKnot, Thread_Gold_Woven,
│                              Thread_UnderPasses_WarpBundles/Thread_UnderPass_NN, Thread_Shuttle_Tip | Thread_GoalWoven_Flourish;
│                              Steps_IconValue: Icon_Steps_Footprints, Steps_Value__Jost-Medium_26px)
├─ Complication_HeartRate     (Icon_HeartRate_Heart, HeartRate_Value__Jost-Medium_26px)
└─ Complication_Battery       (Icon_Battery_Cell, Battery_Value__Jost-Medium_22px)
AOD: BG_AOD_Black, Ring_ZariBorder_AODHint, Date_DayDate, Time_Digital (gold outline), Complication_Steps (thin thread)
Complications state adds: Steps_Slot_Highlight, HeartRate_Slot_Highlight, Battery_Slot_Highlight
```
Every piece of artwork (weave, temple spires, mango butas, shuttle, icons) is original vector geometry drawn in code. There are no logos and no downloaded artwork.
