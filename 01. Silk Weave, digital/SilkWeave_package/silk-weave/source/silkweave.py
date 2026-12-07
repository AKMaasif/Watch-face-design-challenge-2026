#!/usr/bin/env python3
"""Silk Weave watch face generator — all artwork drawn procedurally (original)."""
import math, os, json
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

OUT = "/workspace/titan-wf/silk-weave"
GF = "/usr/share/fonts/truetype/sand-box/google"
FONT_FILES = {
    "CormorantGaramond-Bold": (f"{GF}/Cormorant Garamond/CormorantGaramond-VariableFont_wght.ttf", 700, "Cormorant Garamond", 700),
    "CormorantGaramond-SemiBold": (f"{GF}/Cormorant Garamond/CormorantGaramond-VariableFont_wght.ttf", 600, "Cormorant Garamond", 600),
    "CormorantGaramond-SemiBoldItalic": (f"{GF}/Cormorant Garamond/CormorantGaramond-Italic-VariableFont_wght.ttf", 600, "Cormorant Garamond", 600),
    "Jost-Medium": (f"{GF}/Jost/Jost-VariableFont_wght.ttf", 500, "Jost", 500),
    "Jost-Regular": (f"{GF}/Jost/Jost-VariableFont_wght.ttf", 400, "Jost", 400),
}
_fonts = {}
def font(key):
    if key not in _fonts:
        path, w, _, _ = FONT_FILES[key]
        f = TTFont(path)
        if "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": w})
        from fontTools.ttLib.removeOverlaps import removeOverlaps
        removeOverlaps(f)
        _fonts[key] = f
    return _fonts[key]

TEXT_LOG = []   # (id, text, font, size) for verification

def text_el(tid, text, fkey, size, x, y, fill, anchor="middle", tracking=0.0,
            outlined=True, attrs=""):
    """Returns an SVG fragment: a <g id> containing outlined path or live <text>."""
    TEXT_LOG.append({"id": tid, "text": text, "font": fkey, "size": size})
    f = font(fkey); gs = f.getGlyphSet(); cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm; s = size / upm
    names = [cmap[ord(c)] for c in text]
    if fkey.startswith("Cormorant"):  # lining figures (font default is old-style)
        go = set(f.getGlyphOrder())
        names = [n + ".lf" if (n + ".lf") in go else n for n in names]
    adv = [f["hmtx"][n][0] * s for n in names]
    total = sum(adv) + tracking * (len(text) - 1)
    x0 = x - total / 2 if anchor == "middle" else (x - total if anchor == "end" else x)
    fam, wt = FONT_FILES[fkey][2], FONT_FILES[fkey][3]
    style = "italic" if "Italic" in fkey else "normal"
    gid = f'{tid}__{fkey}_{size:g}px'
    if not outlined:
        ls = f' letter-spacing="{tracking:g}"' if tracking else ""
        # place with explicit start so geometry matches outlined version
        return (f'<g id="{gid}"><text id="{tid}_Text" x="{x0:.2f}" y="{y:.2f}" '
                f'font-family="{fam}" font-weight="{wt}" font-style="{style}" font-size="{size:g}"{ls} '
                f'style="font-variant-numeric:lining-nums;font-feature-settings:\'lnum\' 1" fill="{fill}" {attrs}>{text}</text></g>')
    pen = SVGPathPen(gs); cx = x0
    for n, a in zip(names, adv):
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        cx += a + tracking
    d = pen.getCommands()
    return f'<g id="{gid}"><path id="{tid}_Outline" d="{d}" fill="{fill}" {attrs}/></g>'

def text_width(text, fkey, size, tracking=0.0):
    f = font(fkey); cmap = f.getBestCmap(); s = size / f["head"].unitsPerEm
    names = [cmap[ord(c)] for c in text]
    if fkey.startswith("Cormorant"):
        go = set(f.getGlyphOrder()); names = [n + ".lf" if (n + ".lf") in go else n for n in names]
    return sum(f["hmtx"][n][0] * s for n in names) + tracking * (len(text) - 1)

# ---------------------------------------------------------------- palette
C = dict(
    gap="#1F040E",        # shadow between threads
    warp="#6A1535",       # 60% — Kanchipuram maroon (warp)
    warp_hi="#93294F",
    weft="#4E1038",       # 30% — aubergine shot weft
    weft_hi="#6A2152",
    border="#24050F",     # korvai border base
    ivory="#F2E3C6",
    ivory_dim="#CDB892",
    rose="#E58A9B",
    zari="url(#Grad_ZariAntique)",
    gold="url(#Grad_GoldBright)",
)

def defs_common(extra=""):
    return f'''<defs id="Defs_SilkWeave">
  <linearGradient id="Grad_GoldBright" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFF4CF"/><stop offset="0.28" stop-color="#F6D27A"/>
    <stop offset="0.55" stop-color="#D09A35"/><stop offset="0.78" stop-color="#A9741F"/>
    <stop offset="1" stop-color="#EAC164"/></linearGradient>
  <linearGradient id="Grad_GoldThread" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#B9832A"/><stop offset="0.5" stop-color="#F3CE72"/>
    <stop offset="1" stop-color="#FFE7A6"/></linearGradient>
  <linearGradient id="Grad_ZariAntique" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#E2BF6E"/><stop offset="0.5" stop-color="#B48A3C"/>
    <stop offset="1" stop-color="#D7B062"/></linearGradient>
  <radialGradient id="Grad_DialVignette" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0.55" stop-color="#12020A" stop-opacity="0"/>
    <stop offset="1" stop-color="#12020A" stop-opacity="0.72"/></radialGradient>
  <radialGradient id="Grad_DialCenterGlow" cx="0.5" cy="0.46" r="0.5">
    <stop offset="0" stop-color="#12020A" stop-opacity="0.38"/>
    <stop offset="0.45" stop-color="#12020A" stop-opacity="0.12"/>
    <stop offset="1" stop-color="#12020A" stop-opacity="0"/></radialGradient>
  <linearGradient id="Grad_SilkSheen" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFD9E6" stop-opacity="0"/>
    <stop offset="0.22" stop-color="#FFD9E6" stop-opacity="0.16"/>
    <stop offset="0.34" stop-color="#FFD9E6" stop-opacity="0.02"/>
    <stop offset="0.52" stop-color="#FFD9E6" stop-opacity="0"/>
    <stop offset="0.70" stop-color="#C77BFF" stop-opacity="0.08"/>
    <stop offset="0.86" stop-color="#C77BFF" stop-opacity="0"/></linearGradient>
  <radialGradient id="Grad_BorderBase" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0.84" stop-color="#3A0919"/><stop offset="0.93" stop-color="#2A0611"/>
    <stop offset="1" stop-color="#16020A"/></radialGradient>
  {extra}
</defs>'''

# ---------------------------------------------------------------- weave
def weave_group(clip_id, x0, y0, x1, y1, cell=4.2, width=3.3):
    """Plain weave (tabby) from two dashed path sets: weft (horizontal) + warp (vertical)."""
    weft, warp, weft_h, warp_h = [], [], [], []
    rows = int((y1 - y0) / cell) + 1; cols = int((x1 - x0) / cell) + 1
    for j in range(rows):
        y = y0 + j * cell + cell / 2
        xs = x0 + (j % 2) * cell
        weft.append(f"M{xs:.1f} {y:.1f}H{x1:.1f}")
        weft_h.append(f"M{xs:.1f} {y-1.0:.1f}H{x1:.1f}")
    for i in range(cols):
        x = x0 + i * cell + cell / 2
        ys = y0 + (0 if i % 2 else cell)
        warp.append(f"M{x:.1f} {ys:.1f}V{y1:.1f}")
        warp_h.append(f"M{x-1.0:.1f} {ys:.1f}V{y1:.1f}")
    da = f'stroke-dasharray="{cell-0.6:.1f} {cell+0.6:.1f}"'
    return f'''<g id="BG_SilkWeave" clip-path="url(#{clip_id})">
  <rect id="Weave_Base" x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{C['gap']}"/>
  <g id="Weave_Weft_Aubergine"><path d="{''.join(weft)}" stroke="{C['weft']}" stroke-width="{width}" {da} fill="none"/>
    <path d="{''.join(weft_h)}" stroke="{C['weft_hi']}" stroke-width="1.1" {da} fill="none" opacity="0.75"/></g>
  <g id="Weave_Warp_Maroon"><path d="{''.join(warp)}" stroke="{C['warp']}" stroke-width="{width}" {da} fill="none"/>
    <path d="{''.join(warp_h)}" stroke="{C['warp_hi']}" stroke-width="1.1" {da} fill="none" opacity="0.75"/></g>
  <g id="Weave_SilkSheen"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#Grad_SilkSheen)"/></g>
  <g id="Weave_CenterShade"><rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#Grad_DialCenterGlow)"/></g>
</g>'''

# ---------------------------------------------------------------- zari motifs (local frame: +x tangent, +y inward)
def temple_spire(fill):
    # stepped gopuram / temple 'korvai' spire
    p = ("M-11 0L11 0L10 4.5L7.5 4.5L7 9L5 9L4.4 13L2.6 13L1 17.5L0 19.5L-1 17.5L-2.6 13L-4.4 13L-5 9"
         "L-7 9L-7.5 4.5L-10 4.5Z")
    return (f'<path d="{p}" fill="{fill}"/>'
            f'<path d="M-6 2.2H6M-3.6 6.8H3.6M-1.8 11H1.8" stroke="#3A0919" stroke-width="0.9" fill="none"/>'
            f'<circle cx="0" cy="21.6" r="1.3" fill="{fill}"/>')

def mango_buta(fill):
    # original paisley (mango) with curled tip
    p = ("M0.6 15.8C-4.6 15.6 -6.4 10.6 -4.6 7.2C-3 4.2 0.6 3.6 1.8 0.6C2.4 -0.8 1.6 -2.2 0.4 -2.6"
         "C3.6 -2.6 5.6 0.6 5.4 4.8C5.2 10.2 3.6 15.8 0.6 15.8Z")
    return (f'<path d="{p}" fill="{fill}"/>'
            f'<circle cx="0.2" cy="10.6" r="1.6" fill="#3A0919"/>')

def place(px, py, nx, ny, inner, name="Motif"):
    ang = math.degrees(math.atan2(-nx, ny))
    return f'<g id="{name}" transform="translate({px:.2f} {py:.2f}) rotate({ang:.2f})">{inner}</g>'

def circle_frame(cx, cy, r, theta):
    px, py = cx + r * math.sin(theta), cy - r * math.cos(theta)
    return px, py, -math.sin(theta), math.cos(theta)

def zari_ring_round(cx, cy, R, mode="active"):
    n = 24
    if mode == "aod":
        sp = ''.join(place(*circle_frame(cx, cy, R - 7, 2*math.pi*k/n),
                     '<path d="M-8 0L0 14L8 0" fill="none" stroke="#6B5424" stroke-width="1"/>', f"Zari_SpireHint_{k+1:02d}") for k in range(n))
        return f'''<g id="Ring_ZariBorder_AODHint">
  <circle id="Zari_Hairline_Outer" cx="{cx}" cy="{cy}" r="{R-4}" fill="none" stroke="#5C4720" stroke-width="1"/>
  <g id="Zari_TempleSpires_Outline">{sp}</g></g>'''
    sp = ''.join(place(*circle_frame(cx, cy, R - 8, 2*math.pi*k/n), temple_spire(C['zari']), f"Zari_TempleSpire_{k+1:02d}") for k in range(n))
    bu = ''.join(place(*circle_frame(cx, cy, R - 10, 2*math.pi*(k+0.5)/n), mango_buta(C['zari']), f"Zari_MangoButa_{k+1:02d}") for k in range(n))
    beads = ''.join(f'<circle cx="{cx + (R-33.5)*math.sin(a):.2f}" cy="{cy - (R-33.5)*math.cos(a):.2f}" r="1.05"/>'
                    for a in [2*math.pi*k/144 for k in range(144)])
    return f'''<g id="Ring_ZariBorder">
  <circle id="Zari_Base_Korvai" cx="{cx}" cy="{cy}" r="{R}" fill="url(#Grad_BorderBase)"/>
  <g id="Zari_Hairlines" fill="none" stroke="{C['zari']}">
    <circle cx="{cx}" cy="{cy}" r="{R-2.2}" stroke-width="1.4"/>
    <circle cx="{cx}" cy="{cy}" r="{R-5}" stroke-width="0.6" opacity="0.8"/>
    <circle cx="{cx}" cy="{cy}" r="{R-30.5}" stroke-width="0.6" opacity="0.8"/>
  </g>
  <g id="Zari_TempleSpires">{sp}</g>
  <g id="Zari_MangoButas">{bu}</g>
  <g id="Zari_BeadChain" fill="{C['zari']}">{beads}</g>
  <circle id="Zari_EdgeBevel" cx="{cx}" cy="{cy}" r="{R-0.6}" fill="none" stroke="#FFE3B0" stroke-opacity="0.22" stroke-width="1.2"/>
</g>'''

# ---------------------------------------------------------------- icons (all >= 25px)
ICON_LOG = []
def icon_steps(x, y, fill):  # top-left x,y ; 26x26 footprints
    ICON_LOG.append(("Icon_Steps", 28, 28))
    f1 = ("M7.2 1C10.2 1 11.6 4.2 11.4 8.2C11.2 11.4 10.2 13.6 7.4 13.6C4.4 13.6 3.2 11.4 3.2 8.2C3.2 4.4 4.4 1 7.2 1Z"
          "M4.2 15.6H10.6C10.8 18.6 9.6 20.6 7.4 20.6C5.2 20.6 4.0 18.6 4.2 15.6Z")
    f2 = ("M21.8 6.4C24.8 6.4 26 9.8 25.8 13.6C25.6 16.8 24.6 19 21.6 19C18.8 19 17.8 16.8 17.6 13.6"
          "C17.4 9.6 18.8 6.4 21.8 6.4Z M18.4 21H24.8C25 24 23.8 26 21.6 26C19.4 26 18.2 24 18.4 21Z")
    return f'<g id="Icon_Steps_Footprints" transform="translate({x-2.6:.2f} {y-1.8:.2f}) scale(1.16)"><path d="{f1}{f2}" fill="{fill}"/></g>'

def icon_heart(x, y, fill):  # 26x24
    ICON_LOG.append(("Icon_HeartRate", 28, 27))
    p = ("M13 24C11.6 22.7 1 15.8 1 8.2C1 4 4 1 7.6 1C10 1 11.9 2.3 13 4.3C14.1 2.3 16 1 18.4 1"
         "C22 1 25 4 25 8.2C25 15.8 14.4 22.7 13 24Z")
    pulse = "M4 11.6H8.6L10.6 7.4L13.4 15.4L15.6 10.2H22"
    return (f'<g id="Icon_HeartRate_Heart" transform="translate({x-1.2:.2f} {y-2.4:.2f}) scale(1.16)"><path d="{p}" fill="{fill}"/>'
            f'<path d="{pulse}" fill="none" stroke="#3A0919" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round"/></g>')

def icon_battery(x, y, stroke, level, fill):  # 38x25
    ICON_LOG.append(("Icon_Battery", 38, 26))
    w = 29.0 * level
    return (f'<g id="Icon_Battery_Cell" transform="translate({x:.2f} {y-0.5:.2f})">'
            f'<rect x="1" y="0.5" width="33" height="24" rx="6" fill="none" stroke="{stroke}" stroke-width="2"/>'
            f'<path d="M35.4 8.5H36A2 2 0 0 1 38 10.5V14.5A2 2 0 0 1 36 16.5H35.4Z" fill="{stroke}"/>'
            f'<rect x="3" y="2.5" width="{w:.1f}" height="20" rx="4" fill="{fill}"/></g>')

# ---------------------------------------------------------------- progress thread
def thread_progress(x0, x1, y, frac, mode="active", complete=False, period=24.0):
    L = x1 - x0; xe = x0 + L * frac
    if mode == "aod":
        return f'''<g id="Steps_ThreadProgress">
  <path id="Thread_Track_AOD" d="M{x0:.1f} {y}H{x1:.1f}" stroke="#3A3226" stroke-width="1" stroke-dasharray="1 5" stroke-linecap="round"/>
  <path id="Thread_Gold_AOD" d="M{x0:.1f} {y}H{xe:.1f}" stroke="#C9A04E" stroke-width="2" stroke-linecap="round"/>
  <circle id="Thread_Tip_AOD" cx="{xe:.1f}" cy="{y}" r="3" fill="#E3BC62"/></g>'''
    # gentle sine for over/under
    pts = []; n = max(2, int((xe - x0) / 1.5))
    for i in range(n + 1):
        x = x0 + (xe - x0) * i / n
        pts.append(f"{x:.2f} {y + 1.3*math.sin(2*math.pi*(x-x0)/(2*period)):.2f}")
    d = "M" + "L".join(pts)
    track = f'<path id="Thread_Track_Remaining" d="M{xe:.1f} {y}H{x1:.1f}" stroke="{C["ivory_dim"]}" stroke-opacity="0.45" stroke-width="1.6" stroke-dasharray="0.1 6" stroke-linecap="round"/>' if not complete else ""
    # warp bundles lying over the thread (the 'under' passes)
    unders = []
    k = 1
    while x0 + k * period < xe - 6:
        ux = x0 + k * period
        unders.append(f'<g id="Thread_UnderPass_{(k+1)//2:02d}" transform="translate({ux:.2f} {y})"><rect x="-4.6" y="-7" width="9.2" height="14" rx="1.6" fill="{C["warp"]}"/>'
                      f'<path d="M-2.3 -6.4V6.4M2.3 -6.4V6.4" stroke="{C["warp_hi"]}" stroke-width="1.1"/>'
                      f'<path d="M-4.6 -7H4.6M-4.6 7H4.6" stroke="#12020A" stroke-opacity="0.55" stroke-width="0.8"/></g>')
        k += 2
    shuttle = ""
    if not complete:
        sx = xe
        shuttle = f'''<g id="Thread_Shuttle_Tip" transform="translate({sx:.2f} {y})">
    <path d="M-6 0C-2 -7 14 -7.4 30 0C14 7.4 -2 7 -6 0Z" fill="#12020A" opacity="0.45" transform="translate(1 2)"/>
    <path d="M-6 0C-2 -7 14 -7.4 30 0C14 7.4 -2 7 -6 0Z" fill="url(#Grad_GoldBright)"/>
    <rect x="5" y="-2.6" width="12" height="5.2" rx="2.6" fill="#3A0919"/>
    <rect x="7" y="-1.4" width="8" height="2.8" rx="1.4" fill="#F6D27A"/>
    <path d="M-3 -1.2C3 -4.4 16 -4.8 26 -0.6" stroke="#FFF4CF" stroke-width="0.9" fill="none" opacity="0.8"/></g>'''
    flourish = ""
    if complete:
        flourish = f'''<g id="Thread_GoalWoven_Flourish" transform="translate({xe:.2f} {y})">
    <g id="Flourish_LotusKnot" fill="url(#Grad_GoldBright)">
      <path d="M0 -13C3.6 -8.4 3.6 -3.4 0 0C-3.6 -3.4 -3.6 -8.4 0 -13Z"/>
      <path d="M0 13C3.6 8.4 3.6 3.4 0 0C-3.6 3.4 -3.6 8.4 0 13Z"/>
      <path d="M13 0C8.4 3.6 3.4 3.6 0 0C3.4 -3.6 8.4 -3.6 13 0Z"/>
      <path d="M-13 0C-8.4 3.6 -3.4 3.6 0 0C-3.4 -3.6 -8.4 -3.6 -13 0Z"/>
      <circle r="3.4" fill="#3A0919"/><circle r="2" fill="#FFF4CF"/></g>
    <g id="Flourish_Sparkles" fill="#FFF4CF"><circle cx="-10" cy="-11" r="1.1"/><circle cx="10" cy="11" r="1.1"/><circle cx="11" cy="-10" r="0.9"/><circle cx="-11" cy="10" r="0.9"/></g></g>'''
    return f'''<g id="Steps_ThreadProgress">
  {track}
  <g id="Thread_StartKnot"><circle cx="{x0:.1f}" cy="{y}" r="3.4" fill="url(#Grad_GoldBright)"/></g>
  <g id="Thread_Gold_Woven">
    <path d="{d}" stroke="#12020A" stroke-opacity="0.5" stroke-width="4.6" fill="none" transform="translate(0 1.6)" stroke-linecap="round"/>
    <path d="{d}" stroke="url(#Grad_GoldThread)" stroke-width="3.6" fill="none" stroke-linecap="round"/>
    <path d="{d}" stroke="#FFF4CF" stroke-width="1" fill="none" stroke-opacity="0.75" transform="translate(0 -0.9)" stroke-linecap="round"/>
  </g>
  <g id="Thread_UnderPasses_WarpBundles">{''.join(unders)}</g>
  {shuttle}{flourish}
</g>'''

# ---------------------------------------------------------------- face layout
def face(W, H, shape, state, outlined, data):
    """Return full SVG string."""
    cx, cy = W / 2, H / 2
    if shape == "round":
        R = W / 2
        mask = f'<clipPath id="Clip_Screen"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>'
        dialclip = f'<clipPath id="Clip_InnerDial"><circle cx="{cx}" cy="{cy}" r="{R-30.5}"/></clipPath>'
        dial_shape = f'<circle cx="{cx}" cy="{cy}" r="{R-30.5}"'
    else:
        rx = 78
        mask = f'<clipPath id="Clip_Screen"><rect width="{W}" height="{H}" rx="{rx}"/></clipPath>'
        ins = 30.5
        dialclip = f'<clipPath id="Clip_InnerDial"><rect x="{ins}" y="{ins}" width="{W-2*ins}" height="{H-2*ins}" rx="{rx-ins}"/></clipPath>'
        dial_shape = f'<rect x="{ins}" y="{ins}" width="{W-2*ins}" height="{H-2*ins}" rx="{rx-ins}"'
    L = data["layout"]
    aod = state == "aod"
    parts = []
    # ---- background + ring
    if aod:
        parts.append(f'<g id="BG_AOD_Black"><rect width="{W}" height="{H}" fill="#000"/></g>')
        parts.append(zari_ring_round(cx, cy, W/2, "aod") if shape == "round" else zari_ring_rect(W, H, "aod"))
    else:
        parts.append(zari_ring_round(cx, cy, W/2) if shape == "round" else zari_ring_rect(W, H))
        if shape == "round":
            parts.append(weave_group("Clip_InnerDial", cx-206, cy-206, cx+206, cy+206))
        else:
            parts.append(weave_group("Clip_InnerDial", 30, 30, W-30, H-30))
        parts.append(f'<g id="BG_DialVignette" clip-path="url(#Clip_InnerDial)">{dial_shape} fill="url(#Grad_DialVignette)"/></g>')
        parts.append(f'<g id="BG_DialInnerShadow">{dial_shape} fill="none" stroke="#0C0105" stroke-opacity="0.6" stroke-width="2.4"/></g>')

    # ---- date
    dcol = "#8E8270" if aod else C["ivory"]
    dtxt = data["date"]
    dw = text_width(dtxt, "Jost-Medium", 24, 3.2)
    diamonds = ""
    if not aod:
        g = C['zari']
        diamonds = (f'<g id="Date_Ornaments" fill="{g}">'
                    f'<path d="M{cx-dw/2-16:.1f} {L["date_y"]-8.5:.1f}l4 -4l4 4l-4 4z"/>'
                    f'<path d="M{cx+dw/2+8:.1f} {L["date_y"]-8.5:.1f}l4 -4l4 4l-4 4z"/></g>')
    parts.append(f'<g id="Date_DayDate">{text_el("Date_DayDate_Value", dtxt, "Jost-Medium", 24, cx, L["date_y"], dcol, tracking=3.2, outlined=outlined)}{diamonds}</g>')

    # ---- time
    tsize = L["time_size"]; tt = data["time"]
    if aod:
        t = text_el("Time_Digital_Value", tt, "CormorantGaramond-Bold", tsize, cx, L["time_y"], "none",
                    tracking=1, outlined=outlined, attrs='stroke="#E3BC62" stroke-width="1.6" stroke-linejoin="round"')
        parts.append(f'<g id="Time_Digital">{t}</g>')
    else:
        sh = text_el("Time_Digital_Shadow", tt, "CormorantGaramond-Bold", tsize, cx, L["time_y"] + 3.5, "#0E0106",
                     tracking=1, outlined=outlined, attrs='opacity="0.6"')
        t = text_el("Time_Digital_Value", tt, "CormorantGaramond-Bold", tsize, cx, L["time_y"], C["gold"],
                    tracking=1, outlined=outlined)
        parts.append(f'<g id="Time_Digital">{sh}{t}</g>')

    # ---- steps complication: thread + icon + value
    steps_frac = min(1.0, data["steps"] / data["goal"])
    complete = data["steps"] >= data["goal"]
    thread = thread_progress(L["thread_x0"], L["thread_x1"], L["thread_y"], steps_frac,
                             "aod" if aod else "active", complete)
    sv = f'{data["steps"]:,}'
    vcol = "#8E8270" if aod else C["ivory"]
    icol = "#6F6555" if aod else C["ivory_dim"]
    vw = text_width(sv, "Jost-Medium", 26); gw = 28 + 10 + vw
    sx = L["steps_cx"] - gw / 2; ry = L["row_y"]
    slot = ""
    if state == "complications":
        slot = (f'<g id="Steps_Slot_Highlight"><rect x="{sx-12:.1f}" y="{ry-27:.1f}" width="{gw+24:.1f}" height="40" rx="20" '
                f'fill="#12020A" fill-opacity="0.45" stroke="{C["zari"]}" stroke-width="1"/></g>')
    steps_items = ""
    if not aod or True:
        steps_items = (icon_steps(sx, ry - 23, icol) +
                       text_el("Steps_Value", sv, "Jost-Medium", 26, sx + 38, ry, vcol, anchor="start", outlined=outlined))
    parts.append(f'<g id="Complication_Steps">{slot}{thread}<g id="Steps_IconValue">{steps_items}</g></g>')

    if not aod:
        # ---- heart rate
        hv = str(data["hr"]); hw = text_width(hv, "Jost-Medium", 26); gw2 = 28 + 10 + hw
        hx = L["hr_cx"] - gw2 / 2
        slot = ""
        if state == "complications":
            slot = (f'<g id="HeartRate_Slot_Highlight"><rect x="{hx-12:.1f}" y="{ry-27:.1f}" width="{gw2+24:.1f}" height="40" rx="20" '
                    f'fill="#12020A" fill-opacity="0.45" stroke="{C["zari"]}" stroke-width="1"/></g>')
        unit = ""
        parts.append(f'<g id="Complication_HeartRate">{slot}{icon_heart(hx, ry - 22, C["rose"])}'
                     f'{text_el("HeartRate_Value", hv, "Jost-Medium", 26, hx + 38, ry, C["ivory"], anchor="start", outlined=outlined)}</g>')
        # ---- battery
        bv = f'{data["batt"]}%'; bw = text_width(bv, "Jost-Medium", 22); gw3 = 38 + 8 + bw
        bx = cx - gw3 / 2; by = L["batt_y"]
        slot = ""
        if state == "complications":
            slot = (f'<g id="Battery_Slot_Highlight"><rect x="{bx-12:.1f}" y="{by-26:.1f}" width="{gw3+24:.1f}" height="38" rx="19" '
                    f'fill="#12020A" fill-opacity="0.45" stroke="{C["zari"]}" stroke-width="1"/></g>')
        parts.append(f'<g id="Complication_Battery">{slot}{icon_battery(bx, by - 20, C["ivory_dim"], data["batt"]/100, "#B9A47E")}'
                     f'{text_el("Battery_Value", bv, "Jost-Medium", 22, bx + 46, by, C["ivory"], anchor="start", outlined=outlined)}</g>')

    body = "\n".join(parts)
    title = f"Silk Weave — {state}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>{title}</title>
{defs_common(mask + dialclip)}
<g id="SilkWeave_{state.capitalize()}_{W}x{H}" clip-path="url(#Clip_Screen)">
{body}
</g>
</svg>'''

# ---------------------------------------------------------------- square (rounded-rect) ring
def rrect_sampler(x, y, w, h, r):
    segs = []  # (length, fn(t)->(px,py,nx,ny)) with inward normals
    def line(ax, ay, bx, by, nx, ny):
        Ls = math.hypot(bx-ax, by-ay)
        segs.append((Ls, lambda t, ax=ax, ay=ay, bx=bx, by=by, nx=nx, ny=ny: (ax+(bx-ax)*t, ay+(by-ay)*t, nx, ny)))
    def arc(ccx, ccy, a0):
        Ls = math.pi/2*r
        def f(t, ccx=ccx, ccy=ccy, a0=a0):
            a = a0 + t*math.pi/2
            return (ccx + r*math.cos(a), ccy + r*math.sin(a), -math.cos(a), -math.sin(a))
        segs.append((Ls, f))
    line(x+r, y, x+w-r, y, 0, 1); arc(x+w-r, y+r, -math.pi/2)
    line(x+w, y+r, x+w, y+h-r, -1, 0); arc(x+w-r, y+h-r, 0)
    line(x+w-r, y+h, x+r, y+h, 0, -1); arc(x+r, y+h-r, math.pi/2)
    line(x, y+h-r, x, y+r, 1, 0); arc(x+r, y+r, math.pi)
    total = sum(s[0] for s in segs)
    def at(sv):
        sv %= total
        for Ls, f in segs:
            if sv <= Ls: return f(sv/Ls)
            sv -= Ls
        return segs[-1][1](1)
    return total, at

def zari_ring_rect(W, H, mode="active"):
    rx = 78
    total, at = rrect_sampler(8, 8, W-16, H-16, rx-8)
    n = int(round(total / 56.0)); step = total / n
    off = (W/2 - (8+rx-8))  # start so a spire sits top-centre
    if mode == "aod":
        sp = ''.join(place(*at(off + k*step), '<path d="M-8 0L0 14L8 0" fill="none" stroke="#6B5424" stroke-width="1"/>', f"Zari_SpireHint_{k+1:02d}") for k in range(n))
        return f'''<g id="Ring_ZariBorder_AODHint">
  <rect id="Zari_Hairline_Outer" x="4" y="4" width="{W-8}" height="{H-8}" rx="{rx-4}" fill="none" stroke="#5C4720" stroke-width="1"/>
  <g id="Zari_TempleSpires_Outline">{sp}</g></g>'''
    sp = ''.join(place(*at(off + k*step), temple_spire(C['zari']), f"Zari_TempleSpire_{k+1:02d}") for k in range(n))
    total2, at2 = rrect_sampler(10, 10, W-20, H-20, rx-10)
    bu = ''.join(place(*at2(off*(total2/total) + (k+0.5)*total2/n), mango_buta(C['zari']), f"Zari_MangoButa_{k+1:02d}") for k in range(n))
    total3, at3 = rrect_sampler(33.5, 33.5, W-67, H-67, rx-33.5)
    nb = int(total3/6.2)
    beads = ''.join((lambda p: f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="1.05"/>')(at3(k*total3/nb)) for k in range(nb))
    hl = lambda i, sw, op: f'<rect x="{i}" y="{i}" width="{W-2*i}" height="{H-2*i}" rx="{rx-i}" stroke-width="{sw}" opacity="{op}"/>'
    return f'''<g id="Ring_ZariBorder">
  <rect id="Zari_Base_Korvai" width="{W}" height="{H}" rx="{rx}" fill="#2C0714"/>
  <g id="Zari_Hairlines" fill="none" stroke="{C['zari']}">{hl(2.2,1.4,1)}{hl(5,0.6,0.8)}{hl(30.5,0.6,0.8)}</g>
  <g id="Zari_TempleSpires">{sp}</g>
  <g id="Zari_MangoButas">{bu}</g>
  <g id="Zari_BeadChain" fill="{C['zari']}">{beads}</g>
  <rect id="Zari_EdgeBevel" x="0.6" y="0.6" width="{W-1.2}" height="{H-1.2}" rx="{rx-0.6}" fill="none" stroke="#FFE3B0" stroke-opacity="0.22" stroke-width="1.2"/>
</g>'''

ROUND_LAYOUT = dict(date_y=146, time_size=134, time_y=262, thread_y=300, thread_x0=70, thread_x1=372,
                    row_y=352, steps_cx=158, hr_cx=318, batt_y=400)
SQ_LAYOUT = dict(date_y=116, time_size=134, time_y=244, thread_y=286, thread_x0=56, thread_x1=334,
                 row_y=338, steps_cx=118, hr_cx=280, batt_y=386)

DATA = {
    "active": dict(date="MON 23", time="10:08", steps=6842, goal=10000, hr=72, batt=82),
    "aod": dict(date="MON 23", time="10:08", steps=6842, goal=10000, hr=72, batt=82),
    "complications": dict(date="MON 23", time="10:08", steps=10248, goal=10000, hr=72, batt=82),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = []
    for state, fname in [("active", "Active"), ("aod", "AOD"), ("complications", "Complications")]:
        for outlined, suf in [(False, "_LiveText"), (True, "")]:
            d = dict(DATA[state], layout=ROUND_LAYOUT)
            svg = face(466, 466, "round", state, outlined, d)
            p = f"{OUT}/SilkWeave_466_{fname}{suf}.svg"; open(p, "w").write(svg); files.append(p)
    for outlined, suf in [(False, "_LiveText"), (True, "")]:
        d = dict(DATA["active"], layout=SQ_LAYOUT)
        svg = face(390, 450, "square", "active", outlined, d)
        p = f"{OUT}/SilkWeave_390x450_Active{suf}.svg"; open(p, "w").write(svg); files.append(p)
    json.dump({"text": TEXT_LOG, "icons": ICON_LOG}, open("/workspace/titan-wf/src/log.json", "w"), indent=1)
    print("\n".join(files))
