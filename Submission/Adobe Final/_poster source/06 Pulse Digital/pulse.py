#!/usr/bin/env python3
"""Guilloché Live · Pulse Digital — digital companion to Guilloché Live. Procedural original artwork.
Midnight clous de Paris centre, heartbeat guilloché band (one ripple per six beats) with champagne peak markers,
polished-silver time cartouche, champagne plaques for heart rate and steps, step line on the band's inner rim."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import silkweave as sw
from analog_common import polar, arc

OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
T = sw.text_el; TW = sw.text_width
C = dict(ivory="#EAEFF7", dim="#A3B1CB", ink="#0E1A36", ink2="#3B2E14", heart="#8E2F3A")

DEFS = '''<defs id="Defs_PulseDigital">
 <radialGradient id="Grad_MidnightDial" cx="0.45" cy="0.38" r="0.68"><stop offset="0" stop-color="#1C2D57"/><stop offset="0.6" stop-color="#111D3D"/><stop offset="1" stop-color="#070E22"/></radialGradient>
 <linearGradient id="Grad_GuillocheSheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E4EAF4"/><stop offset="0.3" stop-color="#5D7099"/>
  <stop offset="0.5" stop-color="#CBD4E6"/><stop offset="0.75" stop-color="#3C4E78"/><stop offset="1" stop-color="#B8C4DA"/></linearGradient>
 <radialGradient id="Grad_SilverRing" cx="0.5" cy="0.5" r="0.5"><stop offset="0.86" stop-color="#7F8796"/><stop offset="0.93" stop-color="#CDD3DD"/><stop offset="1" stop-color="#5A616E"/></radialGradient>
 <linearGradient id="Grad_SilverSheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0.1" stop-color="#FFFFFF" stop-opacity="0.35"/><stop offset="0.45" stop-color="#FFFFFF" stop-opacity="0"/>
  <stop offset="0.8" stop-color="#000" stop-opacity="0.25"/></linearGradient>
 <linearGradient id="Grad_Champagne" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF5DE"/><stop offset="0.35" stop-color="#E9D19F"/>
  <stop offset="0.65" stop-color="#B9975C"/><stop offset="1" stop-color="#F4E1B6"/></linearGradient>
 <linearGradient id="Grad_ChampagneLine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#C9A866"/><stop offset="0.5" stop-color="#FFF1CF"/><stop offset="1" stop-color="#D8B978"/></linearGradient>
 <linearGradient id="Grad_PolishedSilver" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7F9FC"/><stop offset="0.42" stop-color="#D3D9E3"/>
  <stop offset="0.58" stop-color="#AEB7C6"/><stop offset="1" stop-color="#E9EDF3"/></linearGradient>
 <linearGradient id="Grad_SilverStreak" x1="0" y1="0" x2="1" y2="0.35"><stop offset="0.25" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.4" stop-color="#FFFFFF" stop-opacity="0.55"/>
  <stop offset="0.52" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
 %s
</defs>'''


def ecg(t):
    t = t % 1.0
    g = lambda c, w, a: a*math.exp(-((t-c)/w)**2)
    return g(0.14, 0.035, 0.18) + g(0.29, 0.012, -0.16) + g(0.32, 0.011, 1.0) + g(0.35, 0.014, -0.32) + g(0.55, 0.05, 0.30)


def guilloche_band(cx, cy, r_in, r_out, hr, lines=22, amp=6.0):
    N = max(6, round(hr/6)); d = []
    for k in range(lines):
        base = r_in + amp*0.4 + (r_out - r_in - amp*1.6)*k/(lines-1); ph = k*0.009; pts = []
        for i in range(1441):
            th = 2*math.pi*i/1440
            r = base + amp*ecg(N*th/(2*math.pi) + ph) + 0.4*math.sin(5*N*th + k*0.7)
            pts.append(f"{cx + r*math.sin(th):.2f} {cy - r*math.cos(th):.2f}")
        d.append("M" + "L".join(pts) + "Z")
    g = "Guilloche_HeartbeatBand"
    # champagne marker at each beat's peak, on the outer rim
    pk = ''.join(f'<circle cx="{polar(cx, cy, r_out + 3, (b + .32)/N*360)[0]:.2f}" cy="{polar(cx, cy, r_out + 3, (b + .32)/N*360)[1]:.2f}" r="2.8"/>' for b in range(N))
    return (f'<g id="{g}" fill="none"><g id="{g}_Lines_Light"><path d="{"".join(d[0::2])}" stroke="url(#Grad_GuillocheSheen)" stroke-width="0.75"/></g>'
            f'<g id="{g}_Lines_Dark"><path d="{"".join(d[1::2])}" stroke="#B9C4D6" stroke-width="0.55" opacity="0.8"/></g>'
            f'<g id="{g}_Rims"><circle cx="{cx}" cy="{cy}" r="{r_in-2}" stroke="#C9D0DC" stroke-width="0.9"/><circle cx="{cx}" cy="{cy}" r="{r_out+3}" stroke="#C9D0DC" stroke-width="0.9"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r_out+8}" stroke="#D5DCE6" stroke-width="3.2"/></g>'
            f'<g id="{g}_PeakMarkers_Champagne" fill="url(#Grad_Champagne)" stroke="#7A6235" stroke-width="0.5">{pk}</g></g>')


def step_line(cx, cy, r, frac, hl):
    frac = min(frac, 1.0)
    on = (f'<path d="{arc(cx, cy, r, 0, 360*frac)}" fill="none" stroke="url(#Grad_ChampagneLine)" stroke-width="3" stroke-linecap="round"/>'
          if frac < 1 else f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#Grad_ChampagneLine)" stroke-width="3"/>')
    x, y = polar(cx, cy, r, 0)
    return (f'<g id="Steps_ProgressLine"><circle id="Steps_Groove" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#0A1430" stroke-width="3.6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#4A5878" stroke-width="0.8"/>{on}'
            f'<g id="Steps_GoalMark"><path d="M{x} {y-5}L{x+4} {y}L{x} {y+5}L{x-4} {y}Z" fill="url(#Grad_Champagne)" stroke="{"#FFFFFF" if hl else "#7A6235"}" stroke-width="0.6"/></g></g>')


def clous_de_paris(cx, cy, R, c=7.0):
    n = int(R*1.5/c) + 2; f = {"N": [], "E": [], "S": [], "W": []}
    for i in range(-n, n):
        for j in range(-n, n):
            x0, y0 = cx + i*c, cy + j*c; xm, ym = x0 + c/2, y0 + c/2; x1, y1 = x0 + c, y0 + c
            if math.hypot(xm-cx, ym-cy) > R*1.5: continue
            f["N"].append(f"M{x0:.1f} {y0:.1f}L{x1:.1f} {y0:.1f}L{xm:.1f} {ym:.1f}Z"); f["E"].append(f"M{x1:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}L{xm:.1f} {ym:.1f}Z")
            f["S"].append(f"M{x1:.1f} {y1:.1f}L{x0:.1f} {y1:.1f}L{xm:.1f} {ym:.1f}Z"); f["W"].append(f"M{x0:.1f} {y1:.1f}L{x0:.1f} {y0:.1f}L{xm:.1f} {ym:.1f}Z")
    cols = {"N": "#25386A", "W": "#1B2C54", "E": "#132147", "S": "#0B1533"}
    body = ''.join(f'<g id="Clous_Facets_{k}"><path d="{"".join(v)}" fill="{cols[k]}"/></g>' for k, v in f.items())
    return (f'<g id="Dial_ClousDeParis" clip-path="url(#Clip_Clous)"><g id="Clous_Grid45" transform="rotate(45 {cx} {cy})">{body}</g>'
            f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#Grad_ClousFade)"/></g>')


def flinque(cx, cy, r0, r1, step=2.2):
    return f'<g id="Dial_FlinqueRings" fill="none" stroke="#22335E" stroke-width="0.6" opacity="0.9">' + ''.join(
        f'<circle cx="{cx}" cy="{cy}" r="{r0 + i*step:.1f}"/>' for i in range(int((r1-r0)/step)+1)) + '</g>'


def barleycorn_ring_round(cx, cy, R, Rd):
    rr = (R + Rd)/2
    circ = ''.join(f'<circle cx="{polar(cx,cy,rr,a)[0]:.2f}" cy="{polar(cx,cy,rr,a)[1]:.2f}" r="11"/>' for a in range(0, 360, 3))
    return f'''<g id="Ring_SilverBarleycorn">
 <circle id="Ring_Silver_Base" cx="{cx}" cy="{cy}" r="{R}" fill="url(#Grad_SilverRing)"/>
 <g id="Ring_Barleycorn_Engraving" clip-path="url(#Clip_RingBand)" fill="none" stroke="#404756" stroke-width="0.55" opacity="0.8">{circ}</g>
 <circle id="Ring_Silver_Sheen" cx="{cx}" cy="{cy}" r="{R}" fill="url(#Grad_SilverSheen)"/>
 <g id="Ring_PolishedRims" fill="none" stroke="#F0F3F8"><circle cx="{cx}" cy="{cy}" r="{R-1}" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="{Rd+0.8}" stroke-width="1.2"/></g>
</g>'''


def barleycorn_ring_rect(W, H, box):
    rx = 78; total, at = sw.rrect_sampler(14, 14, W-28, H-28, rx-14); n = 150
    circ = ''.join(f'<circle cx="{at(k*total/n)[0]:.2f}" cy="{at(k*total/n)[1]:.2f}" r="11"/>' for k in range(n))
    x0, y0, w, h, r = box
    return f'''<g id="Ring_SilverBarleycorn">
 <rect id="Ring_Silver_Base" width="{W}" height="{H}" rx="{rx}" fill="#8F96A4"/>
 <g id="Ring_Barleycorn_Engraving" clip-path="url(#Clip_RingBand)" fill="none" stroke="#404756" stroke-width="0.55" opacity="0.8">{circ}</g>
 <rect id="Ring_Silver_Sheen" width="{W}" height="{H}" rx="{rx}" fill="url(#Grad_SilverSheen)"/>
 <g id="Ring_PolishedRims" fill="none" stroke="#F0F3F8"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="{rx-1}" stroke-width="1.6"/>
  <rect x="{x0-0.8}" y="{y0-0.8}" width="{w+1.6}" height="{h+1.6}" rx="{r+0.8}" stroke-width="1.2"/></g>
</g>'''


def cartouche(cx, y, w, h, hl, aod):
    x = cx - w/2; r = 22
    if aod:
        return f'<g id="Time_Cartouche_AOD"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="none" stroke="#7D6C4A" stroke-width="1.2"/></g>'
    return (f'<g id="Time_Cartouche_PolishedSilver"><rect x="{x+1.5:.1f}" y="{y+4:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="#03081A" opacity="0.55"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="url(#Grad_PolishedSilver)"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="url(#Grad_SilverStreak)"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{r}" fill="none" stroke="url(#Grad_Champagne)" stroke-width="{3 if hl else 2.4}"/>'
            f'<rect x="{x+5:.1f}" y="{y+5:.1f}" width="{w-10:.1f}" height="{h-10}" rx="{r-5}" fill="none" stroke="#8A7446" stroke-width="0.6" opacity="0.8"/></g>')


def plaque(gid, x, y, w, h, inner, hl):
    return (f'<g id="{gid}"><rect x="{x+1.2:.1f}" y="{y+2.5:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="#03081A" opacity="0.5"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="url(#Grad_Champagne)" stroke="{"#FFFFFF" if hl else "#7A6235"}" stroke-width="{1.6 if hl else 0.6}"/>'
            f'{inner}</g>')


def slot(gid, x, y, w, h):
    return f'<g id="{gid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="#050B20" fill-opacity="0.6" stroke="url(#Grad_Champagne)" stroke-width="1.3"/></g>'


def face(W, H, kind, state, outlined, data, L):
    cx, cy = L["cx"], L["cy"]; aod = state == "aod"; hl = state == "complications"
    if kind == "round":
        Rd = 205
        clip = (f'<clipPath id="Clip_Screen"><circle cx="{cx}" cy="{cy}" r="{W/2}"/></clipPath>'
                f'<clipPath id="Clip_Dial"><circle cx="{cx}" cy="{cy}" r="{Rd}"/></clipPath>'
                f'<clipPath id="Clip_RingBand"><path d="M{cx-W/2} {cy}a{W/2} {W/2} 0 1 0 {W} 0a{W/2} {W/2} 0 1 0 {-W} 0ZM{cx-Rd} {cy}a{Rd} {Rd} 0 1 1 {2*Rd} 0a{Rd} {Rd} 0 1 1 {-2*Rd} 0Z" fill-rule="evenodd" clip-rule="evenodd"/></clipPath>')
        dial_el = f'<circle cx="{cx}" cy="{cy}" r="{Rd}"'
    else:
        x0, y0, w, h, r = L["box"]
        clip = (f'<clipPath id="Clip_Screen"><rect width="{W}" height="{H}" rx="78"/></clipPath>'
                f'<clipPath id="Clip_Dial"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{r}"/></clipPath>'
                f'<clipPath id="Clip_RingBand"><path d="M0 0H{W}V{H}H0ZM{x0} {y0+r}V{y0+h-r}A{r} {r} 0 0 0 {x0+r} {y0+h}H{x0+w-r}A{r} {r} 0 0 0 {x0+w} {y0+h-r}V{y0+r}A{r} {r} 0 0 0 {x0+w-r} {y0}H{x0+r}A{r} {r} 0 0 0 {x0} {y0+r}Z" clip-rule="evenodd"/></clipPath>')
        dial_el = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{r}"'
    b_in, b_out = L["band"]; pr = b_in - 7; cr = pr - 3
    clip += (f'<clipPath id="Clip_Clous"><circle cx="{cx}" cy="{cy}" r="{cr}"/></clipPath>'
             f'<radialGradient id="Grad_ClousFade" cx="0.5" cy="0.5" r="0.5"><stop offset="0.7" stop-color="#070E22" stop-opacity="0"/><stop offset="1" stop-color="#070E22" stop-opacity="0.6"/></radialGradient>')
    P = []; hr = data["hr"]
    if aod:
        P.append(f'<g id="BG_AOD_Black"><rect width="{W}" height="{H}" fill="#000"/></g>')
        N = max(6, round(hr/6)); rm = (b_in + b_out)/2; pts = []
        for i in range(1441):
            th = 2*math.pi*i/1440; rr = rm + 6*ecg(N*th/(2*math.pi)); pts.append(f"{cx + rr*math.sin(th):.2f} {cy - rr*math.cos(th):.2f}")
        P.append(f'<g id="Guilloche_FrozenEngraving_AOD"><path d="M{"L".join(pts)}Z" fill="none" stroke="#3A4C74" stroke-width="1"/></g>')
    else:
        P.append(barleycorn_ring_round(cx, cy, W/2, 205) if kind == "round" else barleycorn_ring_rect(W, H, L["box"]))
        P.append(f'<g id="BG_MidnightDial">{dial_el} fill="url(#Grad_MidnightDial)"/></g>')
        P.append(f'<g id="Dial_OuterFlinque" clip-path="url(#Clip_Dial)">{flinque(cx, cy, b_out+10, 300)}</g>')
        P.append(clous_de_paris(cx, cy, cr))
        P.append(guilloche_band(cx, cy, b_in, b_out, hr, L["lines"]))
        P.append(step_line(cx, cy, pr, data["steps"]/data["goal"], hl))
        P.append(f'<g id="BG_DialInnerShadow">{dial_el} fill="none" stroke="#03081A" stroke-width="3" opacity="0.7"/></g>')
    # day + date
    y = L["date_y"]; dw = TW(data["day"], "Jost-Medium", 22, 2); nw = TW(data["dnum"], "CormorantGaramond-Bold", 32); gap = 10; x0 = cx - (dw + gap + nw)/2
    P.append(f'<g id="Date_DayDate">{slot("Date_Slot_Highlight", x0-16, y-27, dw+gap+nw+32, 38) if hl else ""}'
             f'{T("Date_Day_Value", data["day"], "Jost-Medium", 22, x0, y, "#7F8796" if aod else C["dim"], anchor="start", tracking=2, outlined=outlined)}'
             f'{T("Date_Date_Value", data["dnum"], "CormorantGaramond-Bold", 32, x0+dw+gap, y+1, "#9AA2B2" if aod else "url(#Grad_Champagne)", anchor="start", outlined=outlined)}</g>')
    # time
    ty, th_, tw_, ts = L["cart"]; tv = f'{data["h"]:02d}:{data["m"]:02d}'; base = ty + th_/2 + ts*.35
    tm = T("Time_Value", tv, "Jost-Medium", ts, cx, base, "#9AA2B2" if aod else C["ink"], outlined=outlined)
    eng = "" if aod else T("Time_Engrave_Highlight", tv, "Jost-Medium", ts, cx, base + 1.2, "#FFFFFF", outlined=True, attrs='opacity="0.65"')
    P.append(f'<g id="Time_Digital">{cartouche(cx, ty, tw_, th_, hl, aod)}{eng}{tm}</g>')
    if not aod:
        # heart-rate + steps plaques
        y = L["pl_y"]; h = L["pl_h"]; vs = str(hr); sv = f'{data["steps"]:,}'
        w1 = 12 + 30 + 9 + TW(vs, "Jost-Medium", 22) + 13; w2 = 12 + 30 + 9 + TW(sv, "Jost-Medium", 22) + 13; g = 10; xa = cx - (w1 + g + w2)/2; xb = xa + w1 + g
        bl = y + h/2 + 22*.35
        hrp = (sw.icon_heart(xa + 12 + 1.2, y + h/2 - 13 + 2.4, C["heart"]) + T("HeartRate_Value", vs, "Jost-Medium", 22, xa + 51, bl, C["ink2"], anchor="start", outlined=outlined))
        stp = (sw.icon_steps(xb + 12 + 2.6, y + h/2 - 13.5 + 1.8, C["ink2"]) + T("Steps_Value", sv, "Jost-Medium", 22, xb + 51, bl, C["ink2"], anchor="start", outlined=outlined))
        P.append(f'<g id="Complication_HeartRate">{plaque("HeartRate_AppliedPlaque", xa, y, w1, h, hrp, hl)}</g>')
        P.append(f'<g id="Complication_Steps">{plaque("Steps_AppliedPlaque", xb, y, w2, h, stp, hl)}</g>')
        # battery
        y = L["bat_y"]; bv = f'{data["batt"]}%'; bw = 38 + 8 + TW(bv, "Jost-Medium", 22); x0 = cx - bw/2
        P.append(f'<g id="Complication_Battery">{slot("Battery_Slot_Highlight", x0-14, y-19, bw+28, 38) if hl else ""}'
                 f'{sw.icon_battery(x0, y-12, "#E3C88F", data["batt"]/100, "#C9AE76")}{T("Battery_Value", bv, "Jost-Medium", 22, x0+46, y+7.7, C["ivory"], anchor="start", outlined=outlined)}</g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>Guilloché Live · Pulse Digital — {state}</title>
{DEFS % clip}
<g id="PulseDigital_{state.capitalize()}_{W}x{H}" clip-path="url(#Clip_Screen)">
{"".join(P)}
</g>
</svg>'''


ROUND = dict(cx=233, cy=233, band=(160, 190), lines=22, date_y=140, cart=(156, 88, 84, 250), pl_y=262, pl_h=34, bat_y=330)
SQUARE = dict(cx=195, cy=225, box=(28, 28, 334, 394, 50), band=(130, 154), lines=18, date_y=150, cart=(162, 74, 68, 206), pl_y=248, pl_h=32, bat_y=308)
for L in (ROUND, SQUARE): L["cart"] = (L["cart"][0], L["cart"][1], L["cart"][3], L["cart"][2])  # (top, height, width, font size)
BASE = dict(day="MON", dnum="23", h=10, m=8, steps=6842, goal=10000, hr=72, batt=82)
DATA = {"active": BASE, "aod": BASE, "complications": dict(BASE, hr=118, steps=10248)}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for state, fn in [("active", "Active"), ("aod", "AOD"), ("complications", "Complications")]:
        for outlined, suf in [(False, "_LiveText"), (True, "")]:
            open(f"{OUT}/PulseDigital_466_{fn}{suf}.svg", "w", encoding="utf8").write(face(466, 466, "round", state, outlined, DATA[state], ROUND))
    for outlined, suf in [(False, "_LiveText"), (True, "")]:
        open(f"{OUT}/PulseDigital_390x450_Active{suf}.svg", "w", encoding="utf8").write(face(390, 450, "square", "active", outlined, BASE, SQUARE))
    print("ok")
