"""Build the profile header: an animated SVG banner in the same style as the results carousel.

Left: a greeting that cycles through the five languages I speak, then my name and role.
Right: a small map of the two cities I build from, Gaborone and Maseru, placed by their real
coordinates, with a dashed arc that keeps flowing between them.
Plain SVG + CSS keyframes, so it animates inside GitHub's <img> and pauses for reduced motion.
"""
import random, sys
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from projects import CLUSTERS

W, H = 880, 260
BG = "#0b0f17"
GOLD = "#fcd34d"
FONT = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"

NAME = "Jemima Manwana"
ROLE = "Software engineer · Founder of JayTech Digital & Tirelomate"
TAGLINE = "Web, mobile and AI products for Southern Africa"

# hello in every language I speak
GREETINGS = [
    ("Lumela", "Sesotho"),
    ("Hello", "English"),
    ("Bonjour", "French"),
    ("Mbote", "Lingala"),
    ("Hola", "Spanish"),
]
GREET_S = 2.6                 # seconds each greeting stays on screen

# name, longitude, latitude, label side
CITIES = [("Gaborone", 25.91, -24.65, 1), ("Maseru", 27.48, -29.31, 1)]
MAP = dict(x0=590, y0=28, lon=(21.0, 31.0), lat=(-21.5, -32.0), scale=24)  # px per degree


def project(lon, lat):
    return (MAP["x0"] + (lon - MAP["lon"][0]) * MAP["scale"],
            MAP["y0"] + (MAP["lat"][0] - lat) * MAP["scale"])


def stars(seed=7, n=46):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        r = rnd.choice([0.6, 0.8, 1.0, 1.2])
        twinkle = f' class="tw" style="animation-delay:-{rnd.uniform(0, 6):.1f}s"' if i % 4 == 0 else ""
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#8b949e" opacity="{rnd.uniform(.15, .45):.2f}"{twinkle}/>')
    return "".join(out)


def greetings():
    n = len(GREETINGS)
    total = n * GREET_S
    on = 100 / n
    fade = on * 0.14
    keys = (f"@keyframes greet{{0%{{opacity:0;transform:translateY(6px)}}{fade:.2f}%{{opacity:1;transform:none}}"
            f"{on - fade:.2f}%{{opacity:1;transform:none}}{on:.2f}%{{opacity:0;transform:translateY(-6px)}}100%{{opacity:0}}}}")
    items = "".join(
        f'<text class="greet g{i}" x="56" y="62" style="animation-delay:{i * GREET_S - GREET_S / 2:.2f}s">'
        f'<tspan class="hi">{escape(word)}</tspan><tspan class="lang" dx="10">{escape(lang.lower())}</tspan></text>'
        for i, (word, lang) in enumerate(GREETINGS))
    return keys, total, items


def graticule():
    out = []
    for lat in (-25, -30):
        _, y = project(MAP["lon"][0], lat)
        out.append(f'<line x1="{MAP["x0"]}" y1="{y:.0f}" x2="{W - 24}" y2="{y:.0f}" class="grid"/>'
                   f'<text x="{W - 26}" y="{y - 5:.0f}" class="deg" text-anchor="end">{-lat}°S</text>')
    for lon in (25, 30):
        x, _ = project(lon, 0)
        out.append(f'<line x1="{x:.0f}" y1="18" x2="{x:.0f}" y2="{H - 18}" class="grid"/>'
                   f'<text x="{x + 5:.0f}" y="{H - 22}" class="deg">{lon}°E</text>')
    return "".join(out)


def cities():
    (a, ax, ay), (b, bx, by) = [(c[0], *project(c[1], c[2])) for c in CITIES]
    # a gentle bow to the right between the two cities
    mx, my = (ax + bx) / 2 + 70, (ay + by) / 2
    arc = f'<path d="M{ax:.1f},{ay:.1f} Q{mx:.1f},{my:.1f} {bx:.1f},{by:.1f}" class="arc"/>'
    dots = []
    for name, lon, lat, _ in CITIES:
        x, y = project(lon, lat)
        coords = f"{abs(lat):.2f}°S {lon:.2f}°E"
        dots.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" class="ping" style="transform-origin:{x:.1f}px {y:.1f}px"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.2" fill="{GOLD}" stroke="{BG}" stroke-width="2"/>'
            f'<text x="{x - 14:.1f}" y="{y - 2:.1f}" class="city" text-anchor="end">{name}</text>'
            f'<text x="{x - 14:.1f}" y="{y + 13:.1f}" class="coord" text-anchor="end">{coords}</text>')
    return arc + "".join(dots)


def domain_strip():
    """The seven domain colours from the project map, as a quiet row of beads."""
    out, x = [], 56
    for i, (label, color) in enumerate(CLUSTERS.values()):
        out.append(f'<rect x="{x}" y="214" width="34" height="4" rx="2" fill="{color}" class="bead" '
                   f'style="animation-delay:{i * 0.35:.2f}s"><title>{escape(label)}</title></rect>')
        x += 40
    return "".join(out)


def svg():
    keys, total, greet = greetings()
    css = f"""
text{{font-family:{FONT}}}
.greet{{opacity:0;animation:greet {total:.1f}s ease-in-out infinite}}
.hi{{font:600 17px {MONO};fill:{GOLD}}}
.lang{{font:400 13px {MONO};fill:#6e7681}}
.name{{font-size:46px;font-weight:700;letter-spacing:-.02em;fill:#f0f6fc}}
.role{{font-size:16px;font-weight:500;fill:#c9d1d9}}
.tag{{font-size:14px;fill:#8b949e}}
.grid{{stroke:#21262d;stroke-width:1;stroke-dasharray:2 5}}
.deg{{font:400 10px {MONO};fill:#484f58}}
.city{{font-size:13px;font-weight:650;fill:#fde68a}}
.coord{{font:400 10px {MONO};fill:#6e7681}}
.arc{{fill:none;stroke:{GOLD};stroke-width:1.4;stroke-dasharray:3 6;opacity:.75;animation:flow 1.6s linear infinite}}
.ping{{fill:none;stroke:{GOLD};stroke-width:1.2;animation:ping 2.8s cubic-bezier(.16,1,.3,1) infinite}}
.tw{{animation:tw 5s ease-in-out infinite}}
.bead{{opacity:.55;animation:bead 4.9s ease-in-out infinite}}
{keys}
@keyframes flow{{to{{stroke-dashoffset:-18}}}}
@keyframes ping{{0%{{transform:scale(1);opacity:.9}}100%{{transform:scale(4);opacity:0}}}}
@keyframes tw{{50%{{opacity:.9}}}}
@keyframes bead{{0%,100%{{opacity:.45}}10%{{opacity:1}}25%{{opacity:.45}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.g0{{opacity:1}}}}
"""
    label = f"{NAME}. {ROLE}. {TAGLINE}. Based in Gaborone and Maseru."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>{css}</style>
<defs><radialGradient id="glow" cx="30%" cy="45%" r="60%"><stop offset="0" stop-color="#151c2b"/><stop offset="1" stop-color="{BG}"/></radialGradient></defs>
<rect width="{W}" height="{H}" rx="6" fill="url(#glow)"/>
{stars()}
{graticule()}
{cities()}
{greet}
<text x="54" y="118" class="name">{escape(NAME)}</text>
<text x="56" y="152" class="role">{escape(ROLE)}</text>
<text x="56" y="180" class="tag">{escape(TAGLINE)}</text>
{domain_strip()}
</svg>
"""


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("hero.svg")
    out.write_text(svg(), encoding="utf-8")
    print(out)
