import sys
lines = ["Building ML that catches fraud", "Forecasting money before it's spent",
         "Multi-agent LLM workflows", "From notebook to production"]
W, H, size = 560, 50, 21
cw = size * 0.6           # monospace char width
seg = 4.0                 # seconds per line
T = seg * len(lines)
pct = lambda t: f"{t / T * 100:.3f}%"
css, body = [], []
for i, s in enumerate(lines):
    n = len(s); w = n * cw; x0 = (W - w) / 2
    t0 = i * seg; t1 = t0 + 1.5; t2 = t1 + 1.7; t3 = t2 + 0.5
    css.append(f"""
@keyframes c{i}{{0%{{width:0}}{pct(t0)}{{width:0;animation-timing-function:steps({n},end)}}
{pct(t1)}{{width:{w + 2:.1f}px}}{pct(t2)}{{width:{w + 2:.1f}px;animation-timing-function:steps({n},end)}}
{pct(t3)}{{width:0}}100%{{width:0}}}}
@keyframes k{i}{{0%{{transform:translateX(0);opacity:0}}{pct(max(t0 - 0.01, 0))}{{opacity:0}}{pct(t0)}{{transform:translateX(0);opacity:1;animation-timing-function:steps({n},end)}}
{pct(t1)}{{transform:translateX({w + 2:.1f}px)}}{pct(t2)}{{transform:translateX({w + 2:.1f}px);animation-timing-function:steps({n},end)}}
{pct(t3)}{{transform:translateX(0);opacity:1}}{pct(min(t3 + 0.01, T))}{{opacity:0}}100%{{opacity:0}}}}
#r{i}{{animation:c{i} {T}s infinite}} #k{i}{{animation:k{i} {T}s infinite, blink .8s step-end infinite}}""")
    esc = s.replace("&", "&amp;").replace("'", "&#39;")
    body.append(f"""<clipPath id="p{i}"><rect id="r{i}" x="{x0:.1f}" y="0" width="0" height="{H}"/></clipPath>
<text x="{x0:.1f}" y="{H/2 + size*0.35:.1f}" clip-path="url(#p{i})">{esc}</text>
<rect id="k{i}" x="{x0 + 1:.1f}" y="{H/2 - size*0.6:.1f}" width="2" height="{size*1.2:.1f}" fill="#06b6d4" opacity="0"/>""")
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{' · '.join(lines).replace("'", '&#39;')}">
<style>
text{{font-family:'Fira Code','SFMono-Regular',Consolas,'Liberation Mono',Menlo,'Courier New',monospace;font-size:{size}px;font-weight:500;fill:#a78bfa;white-space:pre}}
@keyframes blink{{50%{{fill-opacity:0}}}}
{''.join(css)}
</style>
{''.join(body)}
</svg>"""
open(sys.argv[1], "w", encoding="utf-8").write(svg)
