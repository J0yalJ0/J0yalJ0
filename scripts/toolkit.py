"""Build an animated, self-hosted "toolkit" SVG for the GitHub profile README.

App-icon style tiles: brand-colour gradient, real white logo (Simple Icons, CC0),
glossy highlight, shadow. Tiles pop in one by one, then float and get a shine sweep.
Usage: python toolkit.py <icons_dir> <out.svg>
"""
import re, sys, os, html

icons_dir, out = sys.argv[1], sys.argv[2]

ROWS = [
    ("Languages", [("Python", "python", "#3776AB"), ("R", "r", "#276DC3"),
                   ("SQL", "SQL", "#00758F"), ("TypeScript", "typescript", "#3178C6")]),
    ("ML &amp; AI", [("scikit-learn", "scikitlearn", "#F7931E"), ("XGBoost", "XG", "#189FDD"),
                 ("PyTorch", "pytorch", "#EE4C2C"), ("TensorFlow", "tensorflow", "#FF6F00"),
                 ("LangChain", "langchain", "#2E8B74"), ("SHAP", "SHAP", "#FF0D57")]),
    ("Data", [("Pandas", "pandas", "#5A49D6"), ("NumPy", "numpy", "#4DABCF"),
              ("Plotly", "plotly", "#7A76FF"), ("PostgreSQL", "postgresql", "#4169E1")]),
    ("Deploy &amp; tools", [("FastAPI", "fastapi", "#009688"), ("Streamlit", "streamlit", "#FF4B4B"),
                        ("React", "react", "#149ECA"), ("Docker", "docker", "#2496ED"),
                        ("MLflow", "mlflow", "#0194E2")]),
]

def icon_paths(slug):
    f = os.path.join(icons_dir, slug + ".svg")
    if not os.path.exists(f):
        return None
    txt = open(f, encoding="utf-8").read()
    ds = re.findall(r'<path[^>]*\sd="([^"]+)"', txt)
    # keep only path-data characters, so nothing else from the file is copied in
    return [d for d in ds if re.fullmatch(r"[0-9A-Za-z.,\-\s]+", d)]

def shade(hex_, f):
    h = hex_.lstrip("#"); r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = (max(0, min(255, int(c * f))) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"

W = 900
LABEL_W = 170
TILE = 64              # icon size
STEP = 112             # horizontal distance between tiles
ROW_H = 118
TOP = 34
H = TOP + ROW_H * len(ROWS) + 6

defs, body, css = [], [], []
i = 0
for r, (label, items) in enumerate(ROWS):
    y = TOP + r * ROW_H
    body.append(f'<text class="lbl" x="26" y="{y + TILE / 2 + 5}">{label}</text>')
    body.append(f'<rect x="26" y="{y + TILE / 2 + 14}" width="34" height="3" rx="1.5" fill="url(#accent)"/>')
    for c, (name, slug, color) in enumerate(items):
        x = LABEL_W + c * STEP + (STEP - TILE) / 2
        gid = f"g{i}"
        defs.append(f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
                    f'<stop offset="0" stop-color="{shade(color, 1.18)}"/>'
                    f'<stop offset="1" stop-color="{shade(color, 0.62)}"/></linearGradient>')
        paths = icon_paths(slug)
        if paths:
            s = 34 / 24
            logo = (f'<g transform="translate({(TILE - 34) / 2},{(TILE - 34) / 2}) scale({s:.4f})" fill="#fff">'
                    + "".join(f'<path d="{d}"/>' for d in paths) + "</g>")
        else:
            fs = 22 if len(slug) <= 2 else 15
            logo = (f'<text x="{TILE / 2}" y="{TILE / 2 + fs * 0.36}" text-anchor="middle" '
                    f'font-size="{fs}" font-weight="800" fill="#fff" letter-spacing="0.5">{slug}</text>')
        delay_in = 0.08 * i
        delay_float = (i * 0.37) % 3
        delay_shine = 1.6 + (i % 7) * 0.55
        body.append(f'''<g transform="translate({x:.1f},{y})">
 <g class="pop" style="animation-delay:{delay_in:.2f}s">
  <g class="float" style="animation-delay:{delay_float:.2f}s">
   <rect x="3" y="6" width="{TILE}" height="{TILE}" rx="16" fill="#000" opacity=".45" filter="url(#blur)"/>
   <rect width="{TILE}" height="{TILE}" rx="16" fill="url(#{gid})"/>
   <rect width="{TILE}" height="{TILE}" rx="16" fill="url(#gloss)"/>
   <g clip-path="url(#tileclip)"><rect class="shine" x="-60" y="-10" width="26" height="{TILE + 20}" fill="url(#shine)" style="animation-delay:{delay_shine:.2f}s"/></g>
   <rect x=".5" y=".5" width="{TILE - 1}" height="{TILE - 1}" rx="15.5" fill="none" stroke="#fff" stroke-opacity=".22"/>
   {logo}
   <text class="name" x="{TILE / 2}" y="{TILE + 22}" text-anchor="middle">{html.escape(name)}</text>
  </g>
 </g>
</g>''')
        i += 1

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Toolkit: Python, R, SQL, TypeScript, scikit-learn, XGBoost, PyTorch, TensorFlow, LangChain, SHAP, Pandas, NumPy, Plotly, PostgreSQL, FastAPI, Streamlit, React, Docker, MLflow">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f172a"/><stop offset=".55" stop-color="#1e1b4b"/><stop offset="1" stop-color="#0b2530"/></linearGradient>
 <linearGradient id="accent" x1="0" x2="1"><stop offset="0" stop-color="#7c3aed"/><stop offset="1" stop-color="#06b6d4"/></linearGradient>
 <linearGradient id="border" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7c3aed" stop-opacity=".9"/><stop offset=".5" stop-color="#06b6d4" stop-opacity=".25"/><stop offset="1" stop-color="#a78bfa" stop-opacity=".8"/></linearGradient>
 <linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".32"/><stop offset=".45" stop-color="#fff" stop-opacity=".06"/><stop offset=".46" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>
 <linearGradient id="shine" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <radialGradient id="orb1"><stop offset="0" stop-color="#7c3aed" stop-opacity=".45"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
 <radialGradient id="orb2"><stop offset="0" stop-color="#06b6d4" stop-opacity=".35"/><stop offset="1" stop-color="#06b6d4" stop-opacity="0"/></radialGradient>
 <clipPath id="tileclip"><rect width="{TILE}" height="{TILE}" rx="16"/></clipPath>
 <clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
 <filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
 {"".join(defs)}
</defs>
<style>
 .lbl{{font:700 15px -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;fill:#e9e5ff;letter-spacing:.3px}}
 .name{{font:600 12px -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;fill:#cbd5e1}}
 text{{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
 .pop{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .7s cubic-bezier(.34,1.56,.64,1) forwards}}
 .float{{animation:float 3.2s ease-in-out infinite}}
 .shine{{animation:shine 6s ease-in-out infinite}}
 .orb1{{animation:drift1 14s ease-in-out infinite}}
 .orb2{{animation:drift2 17s ease-in-out infinite}}
 @keyframes pop{{0%{{opacity:0;transform:translateY(18px) scale(.6)}}100%{{opacity:1;transform:translateY(0) scale(1)}}}}
 @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-5px)}}}}
 @keyframes shine{{0%,70%{{transform:translateX(0)}}88%,100%{{transform:translateX(160px)}}}}
 @keyframes drift1{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(120px,40px)}}}}
 @keyframes drift2{{0%,100%{{transform:translate(0,0)}}50%{{transform:translate(-140px,-30px)}}}}
</style>
<g clip-path="url(#card)">
 <rect width="{W}" height="{H}" fill="url(#bg)"/>
 <circle class="orb1" cx="160" cy="90" r="220" fill="url(#orb1)"/>
 <circle class="orb2" cx="{W - 140}" cy="{H - 80}" r="240" fill="url(#orb2)"/>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="17" fill="none" stroke="url(#border)" stroke-width="1.5"/>
{"".join(body)}
</svg>'''
open(out, "w", encoding="utf-8", newline="\n").write(svg)
print("tiles:", i, "size:", len(svg))
