"""Builds the site's close-up renderer (close/closeup.js) with the Day 4 village.
Same drawing code as the video engine (closeup_original.js + parts/day4.js + the frame function of parts/render_api.js),
with the site's original public API (IWClose). Output: out/site/close/closeup.js
Run: python3 engine/build_site_closeup.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)); R = lambda f: open(os.path.join(H, f)).read()
orig = R('closeup_original.js').replace("const NIGHT = false;", "let NIGHT = false;")
o = orig.replace("// ---------------------------------------------------------------- data\n", R('parts/day4.js') + "\n// ---------------------------------------------------------------- data\n", 1)
o = o.replace("  // the endless river\n", "  drawGround4(t, box);\n  // the endless river\n", 1)
for a, b in [
    ("  for (const h of H2) if (inBox(h.x, h.y, box, 30)) { ctx.moveTo(h.x + 19, h.y + 3); ctx.ellipse(h.x, h.y + 3, 19, 16, 0, 0, 2 * PI); }",
     "  for (const h of H2) if (!h.cleared && inBox(h.x, h.y, box, 30)) { ctx.moveTo(h.x + 19, h.y + 3); ctx.ellipse(h.x, h.y + 3, 19, 16, 0, 0, 2 * PI); }\n  for (const h of H2) if (h.cleared && inBox(h.x, h.y, box, 40)) { ctx.moveTo(h.x + 30, h.y + 3); ctx.ellipse(h.x, h.y + 3, 30, 26, 0, 0, 2 * PI); }"),
    ("for (const h of H2) if (h.burned && inBox(h.x, h.y, box, 40))", "for (const h of H2) if (h.burned && !h.cleared && inBox(h.x, h.y, box, 40))"),
    ("  for (const [rr, c] of [[5.5, [1, 0.35, 0.05]], [3.8, [1, 0.65, 0.15]], [2.0, [1, 0.95, 0.6]]])", "  if (!ST.fireOut) for (const [rr, c] of [[5.5, [1, 0.35, 0.05]], [3.8, [1, 0.65, 0.15]], [2.0, [1, 0.95, 0.6]]])"),
]:
    assert a in o, a
    o = o.replace(a, b)
frame = R('parts/render_api.js')
frame = frame[:frame.index("// ---------------------------------------------------------------- public API (headless video renderer)")]
frame = frame.replace("ctx.fillStyle = '#0d140b'; ctx.fillRect(0, 0, vw, vh);", "ctx.clearRect(0, 0, vw, vh);")
api = orig[orig.index("// ---------------------------------------------------------------- public API"):]
api = api.replace("const [w, c] = await Promise.all([fetch(paths.world).then(r => r.json()), fetch(paths.close).then(r => r.json())]);\n      WD = w; C3 = c;",
                  "const [w, c, d] = await Promise.all([paths.world, paths.close, paths.day4].map(p => p ? fetch(p).then(r => r.json()) : null));\n      WD = w; C3 = c; D4 = d;")
api = api.replace("      buildData();\n", "      buildData(); day4Data();\n")
assert "D4 = d;" in api and "day4Data();" in api
o = o[:o.index("// ---------------------------------------------------------------- frame\nfunction render(t)")] + frame + api
o = "/* Infinite Wood close-up renderer: the hand-drawn village, as of the end of Day 4 (rebuilt 2 Nov 2026, positions measured in the Day 4 video).\n   Drawn live on a canvas over the map when you zoom in on the village. */\n" + o[o.index("(function () {"):]
out = os.path.join(H, '..', 'out', 'site', 'close'); os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'closeup.js'), 'w').write(o); print('site closeup.js', len(o))
