import resvg_py, sys, glob, os
for p in sys.argv[1:]:
    W = 1398 if "466" in p else 1170
    png = resvg_py.svg_to_bytes(svg_path=p, zoom=3.0)
    out = p.replace(".svg", ".png")
    open(out, "wb").write(bytes(png)); print(out)
