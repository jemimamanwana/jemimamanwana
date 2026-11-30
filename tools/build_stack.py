"""Build the stack panel: rows of chips, one colour per row, borrowed from the domain palette.

Static on purpose: it reads the same in every viewer, the hero carries the motion.
Plain SVG + CSS, so it renders inside GitHub's <img>.
"""
import sys
from html import escape
from pathlib import Path

W = 880
BG = "#0b0f17"
FONT = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"

# row label, colour, tools
ROWS = [
    ("Languages & frameworks", "#60a5fa",
     ["JavaScript", "TypeScript", "Python", "Dart", "PHP", "React", "React Native (Expo)", "Flutter",
      "Node.js / Express", "FastAPI"]),
    ("AI & data", "#22d3ee", ["PyTorch", "Computer vision", "LLM integrations", "Chart.js"]),
    ("Data, cloud & tools", "#34d399",
     ["PostgreSQL", "Supabase", "MySQL", "Docker", "Linux", "Vercel", "Git"]),
]
LEFT, LABEL_H, CHIP_H, GAP, ROW_GAP = 28, 22, 30, 8, 18
NARROW, WIDE = set("ijlrtfI.,/() "), set("mwMWGOQCDHNU")


def chip_w(text):
    """Approximate width of 13px semibold text, by character class, plus the dot and padding."""
    px = sum(4.0 if c in NARROW else 10.5 if c in WIDE else 8.4 if c.isupper() else 7.0 for c in text)
    return round(px + 25 + 15)


def layout():
    """Wrap each row's chips to the panel width; return drawables and the total height."""
    parts, y = [], 26
    for label, color, tools in ROWS:
        parts.append(f'<text x="{LEFT}" y="{y + 12}" class="row" fill="{color}">{escape(label)}</text>')
        y += LABEL_H
        x = LEFT
        for t in tools:
            w = chip_w(t)
            if x + w > W - LEFT:
                x, y = LEFT, y + CHIP_H + GAP
            parts.append(
                f'<g><rect x="{x}" y="{y}" width="{w}" height="{CHIP_H}" rx="15" fill="{color}14" stroke="{color}55"/>'
                f'<circle cx="{x + 15}" cy="{y + CHIP_H / 2}" r="3" fill="{color}"/>'
                f'<text x="{x + 25}" y="{y + 19.5}" class="t">{escape(t)}</text></g>')
            x += w + GAP
        y += CHIP_H + ROW_GAP
    return "".join(parts), y + 8


def svg():
    body, h = layout()
    css = f"""
text{{font-family:{FONT}}}
.row{{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase}}
.t{{font-size:13px;font-weight:500;fill:#e6edf3}}
"""
    label = "Stack. " + " ".join(f"{l}: {', '.join(t)}." for l, _, t in ROWS)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>{css}</style>
<rect width="{W}" height="{h}" rx="6" fill="{BG}"/>
{body}
</svg>
"""


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("stack.svg")
    out.write_text(svg(), encoding="utf-8")
    print(out)
