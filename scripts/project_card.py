"""Draws the showcase cards. Used by update_showcase.py."""
from html import escape

SAGE, RED, AMBER = "#8da697", "#ed3426", "#eda231"
WHITE, SOFT, LINE = "#fafaf9", "#c6c4ba", "#4e4d44"

# Each scene fills a 410x124 area and shows what the project does.
SCENES = {
"migrationx": f'''
<rect x="24" y="24" width="122" height="78" rx="6" fill="#0c0c0b" stroke="{LINE}"/><g class="m" font-size="11" fill="{SOFT}"><text x="34" y="45"><tspan fill="{AMBER}">ALTER TABLE</tspan></text><text x="34" y="62">orders</text><text x="34" y="79"><tspan fill="{AMBER}">ALTER COLUMN</tspan></text><text x="34" y="94">id TYPE bigint</text></g>
<path d="M146 63H160V39H174M160 63V87H174M274 39H290V63H304M274 87H290V63" fill="none" stroke="{LINE}" stroke-width="1.5"/><path class="flow" d="M146 63H160V39H174M160 63V87H174M274 39H290V63H304M274 87H290V63" fill="none" stroke="{SAGE}" stroke-width="2"/>
<rect x="174" y="24" width="100" height="30" rx="6" fill="#1b231e" stroke="{SAGE}"/><text x="224" y="43" text-anchor="middle" font-size="12" fill="{WHITE}">Read the SQL</text>
<rect x="174" y="72" width="100" height="30" rx="6" fill="#1b231e" stroke="{SAGE}"/><text x="224" y="91" text-anchor="middle" font-size="12" fill="{WHITE}">Run it safely</text>
<g class="pulse"><path d="M345 34L377 88H313Z" fill="#2a1714" stroke="{RED}" stroke-width="2" stroke-linejoin="round"/></g><path d="M345 53V70M345 77V79" stroke="{WHITE}" stroke-width="3" stroke-linecap="round"/><text x="345" y="106" text-anchor="middle" font-size="12" fill="#ff9b8d">Table rewrite</text>''',
"harmoniq": f'''
<g class="spin" style="transform-origin:76px 63px"><circle cx="76" cy="63" r="40" fill="#0c0c0b" stroke="{LINE}"/><circle cx="76" cy="63" r="32" fill="none" stroke="#2a2a27"/><circle cx="76" cy="63" r="25" fill="none" stroke="#2a2a27"/><circle cx="76" cy="63" r="15" fill="{RED}"/><path d="M76 23A40 40 0 0 1 110 42L89 55A15 15 0 0 0 76 48Z" fill="{WHITE}" opacity=".08"/><circle cx="76" cy="63" r="3" fill="#0c0c0b"/></g>
<g fill="{SAGE}">''' + "".join(
    f'<rect class="bar" style="animation-delay:-{(i * 7 % 11) / 7:.2f}s;transform-origin:0 82px" x="{146 + i * 10}" y="{82 - h}" width="6" height="{h}" rx="3"/>'
    for i, h in enumerate([18, 30, 44, 26, 38, 56, 48, 30, 42, 54, 36, 22, 40, 52, 34, 46, 28, 38, 50, 32, 24, 36, 20, 14])) + f'''</g>
<rect x="146" y="96" width="236" height="4" rx="2" fill="#383731"/><rect class="grow" style="transform-origin:146px 0" x="146" y="96" width="236" height="4" rx="2" fill="{RED}"/>''',
# Used until a project gets a scene of its own: a terminal building it.
"default": f'''
<rect x="28" y="22" width="354" height="82" rx="8" fill="#0c0c0b" stroke="{LINE}"/><path d="M28 40H382" stroke="{LINE}"/><circle cx="42" cy="31" r="3" fill="{RED}"/><circle cx="53" cy="31" r="3" fill="{AMBER}"/><circle cx="64" cy="31" r="3" fill="{SAGE}"/>
<g fill="{SAGE}"><rect class="s1" x="42" y="53" width="150" height="7" rx="3"/><rect class="s2" x="42" y="69" width="230" height="7" rx="3" opacity=".7"/><rect class="s3" x="42" y="85" width="104" height="7" rx="3"/></g><rect class="pulse" x="152" y="83" width="7" height="11" fill="{AMBER}"/>''',
}

STYLE = '''text{font-family:-apple-system,"Segoe UI",Inter,Arial,sans-serif}.m,.m text{font-family:ui-monospace,Consolas,"DejaVu Sans Mono",monospace}
.flow{stroke-dasharray:4 8;animation:flow 1.4s linear infinite}.pulse{animation:pulse 2s ease-in-out infinite}.spin{animation:spin 9s linear infinite}.bar{animation:bar 1.1s ease-in-out infinite alternate}.grow{animation:grow 9s linear infinite}
.s1,.s2,.s3{animation:stream 4s ease-out infinite}.s2{animation-delay:.5s}.s3{animation-delay:1s}
@keyframes flow{to{stroke-dashoffset:-24}}@keyframes pulse{50%{opacity:.35}}@keyframes spin{to{transform:rotate(360deg)}}@keyframes bar{from{transform:scaleY(.3)}}@keyframes grow{from{transform:scaleX(.04)}}@keyframes stream{0%{opacity:.12}25%,100%{opacity:1}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}'''


def text_width(text, size):
    """Rough width of sans-serif text, erring wide, so lines never touch the edge."""
    narrow, wide = "iljtfrI.,:;'|()- ", "mwMW@"
    return sum(.32 if c in narrow else .88 if c in wide else .68 if c.isupper() else .56 for c in text) * size


def wrap(text, size, width):
    lines = [""]
    for word in text.split():
        candidate = f"{lines[-1]} {word}".strip()
        if text_width(candidate, size) > width:
            lines.append(word)
        else:
            lines[-1] = candidate
    return lines


def build(name, text, stack, scene="default"):
    lines = wrap(text, 14, 364)
    if len(lines) > 3:
        lines = lines[:3]
        lines[2] = lines[2].rsplit(" ", 1)[0].rstrip(".,;:") + "…"
    body = "".join(f'<text x="22" y="{186 + i * 20}" font-size="14" fill="{SOFT}">{escape(line)}</text>'
                   for i, line in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="410" height="272" viewBox="0 0 410 272" role="img" aria-labelledby="t d">
<title id="t">{escape(name)}</title><desc id="d">{escape(text)}</desc>
<defs><style>{STYLE}</style><clipPath id="c"><rect x="1" y="1" width="408" height="270" rx="14"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="410" height="272" fill="#10100f"/><rect width="410" height="124" fill="#171715"/>{SCENES.get(scene, SCENES["default"])}<path d="M0 124H410" stroke="#383731"/></g>
<rect x="1" y="1" width="408" height="270" rx="14" fill="none" stroke="{LINE}" stroke-width="1.500"/>
<text x="22" y="158" font-size="21" font-weight="800" fill="{WHITE}">{escape(name)}</text>
{body}
<text x="22" y="254" font-size="12.500" fill="{SAGE}">{escape(stack)}</text>
</svg>
'''
