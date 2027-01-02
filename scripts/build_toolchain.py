"""Draw the keyboard-style toolchain image, assets/toolchain.svg.

To add a tool: save its icon from https://github.com/tandpfun/skill-icons (MIT)
in assets/toolchain/, add a line to GROUPS, then run
    python3 scripts/build_toolchain.py
Each group fills two rows of keys, and the keys resize to fit.
"""
import base64
from html import escape
from pathlib import Path

ICONS = Path("assets/toolchain")
OUT = Path("assets/toolchain.svg")

# (name, description, key colour, key edge colour, [(icon file, label), ...])
GROUPS = [
    ("Languages", "Core programming", "#ed3426", "#8f1c13", [
        ("GoLang", "Go"), ("Python-Dark", "Python"), ("TypeScript", "TypeScript"),
        ("JavaScript", "JavaScript"), ("Rust", "Rust"), ("Dart-Dark", "Dart"), ("C", "C"),
        ("Bash-Dark", "Bash"), ("HTML", "HTML"), ("CSS", "CSS")]),
    ("Applications", "Web, mobile, backend", "#8da697", "#51655a", [
        ("React-Dark", "React"), ("NextJS-Dark", "Next.js"), ("Vite-Dark", "Vite"),
        ("TailwindCSS-Dark", "Tailwind"), ("NodeJS-Dark", "Node.js"), ("Flask-Dark", "Flask"),
        ("FastAPI", "FastAPI"), ("Flutter-Dark", "Flutter"), ("Firebase-Dark", "Firebase"),
        ("Supabase-Dark", "Supabase")]),
    ("Systems", "Data, testing, workflow", "#eda231", "#95621a", [
        ("PostgreSQL-Dark", "Postgres"), ("Docker", "Docker"), ("Linux-Dark", "Linux"),
        ("Git", "Git"), ("Github-Dark", "GitHub"), ("GithubActions-Dark", "Actions"),
        ("Vercel-Dark", "Vercel"), ("VSCode-Dark", "VS Code"),
        ("ScikitLearn-Dark", "scikit-learn"), ("Vitest-Dark", "Vitest")]),
]

WIDTH, HEIGHT = 1200, 603  # same height as the GitBuddy card when shown at 59% next to 40%
EDGE, GAP, KEY_HEIGHT, ROW = 30, 12, 76, 94
FONT = 'font-family="Inter,\'Segoe UI\',Arial,sans-serif"'


def key(x, y, width, top, side):
    shape = f'x="{x:.1f}" width="{width:.1f}" height="{KEY_HEIGHT}" rx="16"'
    return (f'<rect {shape} y="{y + 11}" fill="{side}"/>'
            f'<rect {shape} y="{y}" fill="{top}" stroke="#fff" stroke-opacity=".13" stroke-width="2"/>')


def icon(name, x, y, size):
    data = base64.b64encode((ICONS / f"{name}.svg").read_bytes()).decode()
    return f'<image href="data:image/svg+xml;base64,{data}" x="{x:.1f}" y="{y}" width="{size}" height="{size}"/>'


def build():
    everything = "; ".join(f"{g[0]}: {', '.join(label for _, label in g[4])}" for g in GROUPS)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="t d">',
        f'<title id="t">Engineering toolchain</title><desc id="d">{escape(everything)}</desc>',
        '<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#10100f"/><stop offset=".6" stop-color="#151514"/><stop offset="1" stop-color="#070708"/></linearGradient></defs>',
        f'<rect x="1.5" y="1.5" width="{WIDTH - 3}" height="{HEIGHT - 3}" rx="33" fill="url(#bg)" stroke="#4e4d44" stroke-width="2.5"/>',
    ]
    for g, (name, about, colour, side, tools) in enumerate(GROUPS):
        half = (len(tools) + 1) // 2
        for r, row in enumerate((tools[:half], tools[half:])):
            y = 26 + (g * 2 + r) * ROW
            label_width = 340 if r == 0 else 268  # the difference staggers the rows
            if r == 0:
                parts.append(key(EDGE, y, label_width, colour, side))
                parts.append(f'<text x="{EDGE + 24}" y="{y + 48}" {FONT} font-weight="700" font-size="29" fill="#10100f">{escape(name)}</text>')
            else:
                parts.append(key(EDGE, y, label_width, "#1d1d1b", "#0a0a0a"))
                parts.append(f'<text x="{EDGE + 22}" y="{y + 46}" {FONT} font-size="20" fill="#aaa99f">{escape(about)}</text>')
            x = EDGE + label_width + GAP
            width = (WIDTH - EDGE - x - GAP * (len(row) - 1)) / max(len(row), 1)
            for file, label in row:
                parts.append(key(x, y, width, "#2a2a27", "#0c0c0b"))
                parts.append(icon(file, x + (width - 42) / 2, y + 6, 42))
                parts.append(f'<text x="{x + width / 2:.1f}" y="{y + 67}" text-anchor="middle" {FONT} font-weight="500" font-size="20" fill="#f1f0ea">{escape(label)}</text>')
                x += width + GAP
    OUT.write_text("\n".join(parts) + "\n</svg>\n", encoding="utf-8")


if __name__ == "__main__":
    build()
