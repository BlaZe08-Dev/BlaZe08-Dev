#!/usr/bin/env python3
"""Build the showcase cards in assets/projects/ from projects.json.

Run it after editing a card's text:  python scripts/build_project_cards.py
Needs only the standard library.
"""
import json
from html import escape
from pathlib import Path

OUTPUT = Path("assets/projects")
SAGE, RED, AMBER = "#8da697", "#ed3426", "#eda231"
WHITE, SOFT, DIM, LINE = "#fafaf9", "#c6c4ba", "#8f8e85", "#4e4d44"

# Each scene fills a 410x124 area and shows what the project does.
SCENES = {
"vista": f'''
<g class="m" font-size="11.5" fill="{SOFT}"><text x="28" y="35">app/</text><text x="42" y="54">layout.tsx</text><text x="42" y="73">page.tsx</text><text x="42" y="92">loading.tsx</text></g>
<g fill="none" stroke="{LINE}" stroke-width="1.5"><path d="M126 63H148V40H166M148 63V88H166"/><path d="M258 40H276V63H292M276 63V88H258"/></g>
<g class="flow" fill="none" stroke="{SAGE}" stroke-width="2"><path d="M126 63H148V40H166"/><path d="M258 40H276V63H292"/></g>
<g class="flow" fill="none" stroke="{RED}" stroke-width="2"><path d="M126 63H148V88H166"/><path d="M258 88H276V63H292"/></g>
<rect x="166" y="26" width="92" height="28" rx="6" fill="#1b231e" stroke="{SAGE}"/><text x="212" y="44.500" text-anchor="middle" font-size="12" fill="{WHITE}">webpack</text>
<rect x="166" y="74" width="92" height="28" rx="6" fill="#2a1714" stroke="{RED}"/><text x="212" y="92.500" text-anchor="middle" font-size="12" fill="{WHITE}">Flashpack</text>
<rect x="292" y="22" width="92" height="82" rx="6" fill="#0c0c0b" stroke="{LINE}"/><path d="M292 36H384" stroke="{LINE}"/><circle cx="301" cy="29" r="2" fill="{RED}"/><circle cx="308" cy="29" r="2" fill="{AMBER}"/><circle cx="315" cy="29" r="2" fill="{SAGE}"/>
<g fill="{SAGE}"><rect class="s1" x="301" y="45" width="74" height="16" rx="3"/><rect class="s2" x="301" y="67" width="34" height="28" rx="3"/><rect class="s3" x="341" y="67" width="34" height="28" rx="3"/></g>''',
"migrationx": f'''
<rect x="24" y="24" width="122" height="78" rx="6" fill="#0c0c0b" stroke="{LINE}"/><g class="m" font-size="11" fill="{SOFT}"><text x="34" y="45"><tspan fill="{AMBER}">ALTER TABLE</tspan></text><text x="34" y="62">orders</text><text x="34" y="79"><tspan fill="{AMBER}">ALTER COLUMN</tspan></text><text x="34" y="94">id TYPE bigint</text></g>
<path d="M146 63H160V39H174M160 63V87H174M274 39H290V63H304M274 87H290V63" fill="none" stroke="{LINE}" stroke-width="1.5"/><path class="flow" d="M146 63H160V39H174M160 63V87H174M274 39H290V63H304M274 87H290V63" fill="none" stroke="{SAGE}" stroke-width="2"/>
<rect x="174" y="24" width="100" height="30" rx="6" fill="#1b231e" stroke="{SAGE}"/><text x="224" y="43" text-anchor="middle" font-size="12" fill="{WHITE}">Read the SQL</text>
<rect x="174" y="72" width="100" height="30" rx="6" fill="#1b231e" stroke="{SAGE}"/><text x="224" y="91" text-anchor="middle" font-size="12" fill="{WHITE}">Run it safely</text>
<g class="pulse"><path d="M345 34L377 88H313Z" fill="#2a1714" stroke="{RED}" stroke-width="2" stroke-linejoin="round"/></g><path d="M345 53V70M345 77V79" stroke="{WHITE}" stroke-width="3" stroke-linecap="round"/><text x="345" y="106" text-anchor="middle" font-size="12" fill="#ff9b8d">Table rewrite</text>''',
"crimeintel": f'''
<g fill="none" stroke="{LINE}" stroke-width="1.5"><path d="M70 40L142 74L214 36L286 82L352 44M142 74L96 98M214 36L142 74L206 98L286 82M206 98L214 36M286 82L346 98"/></g>
<path class="trace" pathLength="1" d="M70 40L142 74L206 98L286 82L352 44" fill="none" stroke="{RED}" stroke-width="2.500"/>
<g fill="#1b231e" stroke="{SAGE}" stroke-width="2"><circle cx="96" cy="98" r="8"/><circle cx="214" cy="36" r="11"/><circle cx="346" cy="98" r="8"/></g>
<g fill="#2a1714" stroke="{RED}" stroke-width="2"><circle cx="70" cy="40" r="11"/><circle cx="142" cy="74" r="14"/><circle cx="206" cy="98" r="9"/><circle cx="286" cy="82" r="13"/><circle cx="352" cy="44" r="11"/></g>
<g fill="{WHITE}"><circle cx="142" cy="70" r="4"/><path d="M134.500 81a7.500 6 0 0 1 15 0Z"/><circle cx="286" cy="78" r="4"/><path d="M278.500 89a7.500 6 0 0 1 15 0Z"/></g>
<circle class="ring" cx="286" cy="82" r="20" fill="none" stroke="{AMBER}" stroke-width="2"/>''',
"harmoniq": f'''
<g class="spin" style="transform-origin:76px 63px"><circle cx="76" cy="63" r="40" fill="#0c0c0b" stroke="{LINE}"/><circle cx="76" cy="63" r="32" fill="none" stroke="#2a2a27"/><circle cx="76" cy="63" r="25" fill="none" stroke="#2a2a27"/><circle cx="76" cy="63" r="15" fill="{RED}"/><path d="M76 23A40 40 0 0 1 110 42L89 55A15 15 0 0 0 76 48Z" fill="{WHITE}" opacity=".08"/><circle cx="76" cy="63" r="3" fill="#0c0c0b"/></g>
<g fill="{SAGE}">''' + "".join(
    f'<rect class="bar" style="animation-delay:-{(i * 7 % 11) / 7:.2f}s;transform-origin:0 82px" x="{146 + i * 10}" y="{82 - h}" width="6" height="{h}" rx="3"/>'
    for i, h in enumerate([18, 30, 44, 26, 38, 56, 48, 30, 42, 54, 36, 22, 40, 52, 34, 46, 28, 38, 50, 32, 24, 36, 20, 14])) + f'''</g>
<rect x="146" y="96" width="236" height="4" rx="2" fill="#383731"/><rect class="grow" style="transform-origin:146px 0" x="146" y="96" width="236" height="4" rx="2" fill="{RED}"/>''',
"bustruth": f'''
<path d="M28 88H382" stroke="{LINE}" stroke-width="2" stroke-dasharray="7 7"/>
<g class="drive"><rect x="34" y="50" width="78" height="32" rx="6" fill="{AMBER}"/><g fill="#0c0c0b"><rect x="41" y="56" width="13" height="11" rx="2"/><rect x="58" y="56" width="13" height="11" rx="2"/><rect x="75" y="56" width="13" height="11" rx="2"/><path d="M93 56H105Q108 56 108 60V67H93Z"/><circle cx="51" cy="83" r="7"/><circle cx="95" cy="83" r="7"/></g><g fill="{SOFT}"><circle cx="51" cy="83" r="2.500"/><circle cx="95" cy="83" r="2.500"/></g></g>
<path d="M222 90V46" stroke="{SOFT}" stroke-width="3" stroke-linecap="round"/><rect x="209" y="26" width="26" height="22" rx="4" fill="{SAGE}"/><text x="222" y="41.500" text-anchor="middle" font-size="12" font-weight="700" fill="#0c0c0b">B</text>
<rect x="262" y="22" width="120" height="56" rx="8" fill="#0c0c0b" stroke="{LINE}"/><text x="274" y="41" font-size="12" fill="{SOFT}">App says 4 min</text><text x="274" y="61" font-size="13" font-weight="700" fill="{WHITE}">Expect 6 to 11</text><rect x="274" y="67" width="96" height="4" rx="2" fill="#383731"/><rect class="pulse" x="302" y="67" width="44" height="4" rx="2" fill="{AMBER}"/>
<text x="28" y="111" font-size="12" fill="{DIM}">Example route</text>''',
"flakeprint": f'''
<g font-size="12" fill="{SOFT}"><text x="28" y="50">Attempt 1</text><text x="28" y="86">Attempt 2</text></g><g fill="{SAGE}">''' + "".join(
    f'<rect x="{102 + i * 26}" y="{y}" width="18" height="18" rx="4"{" opacity=" + chr(34) + ".45" + chr(34) if i != 6 else ""}/>'
    for y in (37, 73) for i in range(11) if not (i == 6 and y == 37)) + f'''</g>
<rect class="pulse" x="258" y="37" width="18" height="18" rx="4" fill="{RED}"/><path d="M263 42L271 50M271 42L263 50" stroke="{WHITE}" stroke-width="2" stroke-linecap="round"/><path d="M262 82L266 86L273 78" fill="none" stroke="#0c0c0b" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="250" y="28" width="34" height="72" rx="8" fill="none" stroke="{AMBER}" stroke-width="2"/><text x="267" y="115" text-anchor="middle" font-size="12" fill="{AMBER}">Same code, new result</text>''',
"kavachpay": f'''
<rect x="28" y="22" width="176" height="82" rx="9" fill="#0c0c0b" stroke="{LINE}"/><text x="42" y="43" font-size="12" fill="{SOFT}">Collect request</text><text x="42" y="68" font-size="22" font-weight="800" fill="{WHITE}">₹4,999 <tspan fill="#ff7a6b" font-size="14">out</tspan></text><rect x="42" y="78" width="66" height="17" rx="5" fill="{RED}"/><text x="75" y="90.500" text-anchor="middle" font-size="11" font-weight="700" fill="{WHITE}">Stop</text><rect x="114" y="78" width="66" height="17" rx="5" fill="none" stroke="{LINE}"/><text x="147" y="90.500" text-anchor="middle" font-size="11" fill="{SOFT}">Approve</text>
<path class="flow" d="M206 63H254" stroke="{SAGE}" stroke-width="2"/>
<path d="M262 88A52 52 0 0 1 366 88" fill="none" stroke="#383731" stroke-width="11" stroke-linecap="round"/><path d="M262 88A52 52 0 0 1 288 43" fill="none" stroke="{SAGE}" stroke-width="11" stroke-linecap="round"/><path d="M288 43A52 52 0 0 1 340 43" fill="none" stroke="{AMBER}" stroke-width="11"/><path d="M340 43A52 52 0 0 1 366 88" fill="none" stroke="{RED}" stroke-width="11" stroke-linecap="round"/>
<g class="needle" style="transform-origin:314px 88px"><path d="M314 88V50" stroke="{WHITE}" stroke-width="3" stroke-linecap="round"/></g><circle cx="314" cy="88" r="5" fill="{WHITE}"/><text x="314" y="111" text-anchor="middle" font-size="12" fill="#ff9b8d">High risk</text>''',
"webthreatdetection": f'''
<rect x="28" y="24" width="354" height="30" rx="8" fill="#0c0c0b" stroke="{LINE}"/><circle cx="45" cy="39" r="5" fill="none" stroke="{DIM}" stroke-width="2"/><path d="M49 43L53 47" stroke="{DIM}" stroke-width="2"/><text x="64" y="43.500" class="m" font-size="13" fill="{SOFT}">paypa<tspan fill="#ff7a6b" font-weight="700">1</tspan>-login.example/verify</text>
<rect class="scan" x="30" y="25" width="3" height="28" fill="{AMBER}"/>
<g font-size="12" fill="{SOFT}"><circle cx="35" cy="75" r="5" fill="{RED}"/><text x="48" y="79">Looks like another brand</text><circle cx="35" cy="98" r="5" fill="{AMBER}"/><text x="48" y="102">Domain is very new</text><circle cx="217" cy="75" r="5" fill="{SAGE}"/><text x="230" y="79">Certificate is logged</text><circle cx="217" cy="98" r="5" fill="{RED}"/><text x="230" y="102">Password form posts away</text></g>''',
"loopsatellite": f'''
<g fill="none" stroke="{LINE}"><path d="M28 98H262"/><path d="M28 24V98"/></g>
<path d="M30 78C50 30 68 30 86 56S118 96 136 66S166 30 186 56S216 92 234 66L258 46" fill="none" stroke="{DIM}" stroke-width="2" stroke-dasharray="4 5"/>
<path class="line" pathLength="1" d="M30 78C50 30 68 30 86 56S118 96 136 66S158 42 172 62S200 92 222 92L258 93" fill="none" stroke="{SAGE}" stroke-width="3"/>
<circle class="pulse" cx="196" cy="84" r="6" fill="{RED}"/><text x="145" y="115" text-anchor="middle" font-size="12" fill="{DIM}">Water surface: expected and measured</text>
<path d="M292 50C300 28 346 24 366 40S384 88 356 98S296 92 288 76Z" fill="#1b231e" stroke="{SAGE}" stroke-dasharray="4 4"/><path class="breathe" style="transform-origin:334px 66px" d="M306 58C312 42 340 40 352 50S360 80 344 86S310 82 304 74Z" fill="#3f6f7a"/>''',
"loopspill": f'''
<g fill="none" stroke="#2b3936" stroke-width="1.500">''' + "".join(
    f'<path d="M24 {y}q22 -8 45 0t45 0t45 0t45 0t45 0t45 0t45 0t45 0"/>' for y in (32, 50, 68, 86, 104)) + f'''</g>
<path class="breathe" style="transform-origin:92px 72px" d="M48 74C54 52 80 58 96 52S136 58 138 72S116 90 98 86S46 98 48 74Z" fill="#050505" stroke="{RED}" stroke-width="2"/>
<path class="flow" d="M250 46C216 34 190 72 142 70" fill="none" stroke="{AMBER}" stroke-width="2.500"/><circle cx="256" cy="48" r="5" fill="{AMBER}"/><circle class="ring" cx="256" cy="48" r="13" fill="none" stroke="{AMBER}" stroke-width="2"/>
<g fill="{RED}"><path d="M276 40H322L314 54H284Z"/><rect x="290" y="29" width="12" height="11"/></g><g fill="{LINE}"><path d="M330 76H366L360 87H336Z"/><rect x="341" y="67" width="10" height="9"/></g>
<text x="330" y="36" font-size="12" font-weight="700" fill="#ff9b8d">Rank 1</text><text x="348" y="104" text-anchor="middle" font-size="12" fill="{DIM}">Rank 2</text>''',
}

STYLE = '''text{font-family:-apple-system,"Segoe UI",Inter,Arial,sans-serif}.m,.m text{font-family:ui-monospace,Consolas,"DejaVu Sans Mono",monospace}
.flow{stroke-dasharray:4 8;animation:flow 1.4s linear infinite}.pulse{animation:pulse 2s ease-in-out infinite}.spin{animation:spin 9s linear infinite}.bar{animation:bar 1.1s ease-in-out infinite alternate}.grow{animation:grow 9s linear infinite}
.trace,.line{stroke-dasharray:1;animation:draw 6s ease-in-out infinite}.ring{animation:ring 2.4s ease-out infinite}.s1,.s2,.s3{animation:stream 4s ease-out infinite}.s2{animation-delay:.5s}.s3{animation-delay:1s}
.drive{animation:drive 5s ease-in-out infinite alternate}.needle{transform:rotate(58deg);animation:needle 5s ease-in-out infinite}.scan{animation:scan 3.4s ease-in-out infinite alternate}.breathe{animation:breathe 5s ease-in-out infinite alternate}
@keyframes flow{to{stroke-dashoffset:-24}}@keyframes pulse{50%{opacity:.35}}@keyframes spin{to{transform:rotate(360deg)}}@keyframes bar{from{transform:scaleY(.3)}}@keyframes grow{from{transform:scaleX(.04)}}
@keyframes draw{0%{stroke-dashoffset:1}45%,100%{stroke-dashoffset:0}}@keyframes ring{from{opacity:1}to{opacity:0;stroke-width:9px}}@keyframes stream{0%{opacity:.12}25%,100%{opacity:1}}@keyframes drive{to{transform:translateX(84px)}}
@keyframes needle{0%{transform:rotate(-70deg)}35%,85%{transform:rotate(58deg)}100%{transform:rotate(-70deg)}}@keyframes scan{to{transform:translateX(347px)}}@keyframes breathe{to{transform:scale(.8)}}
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


def build(name, card):
    lines = wrap(card["text"], 14, 364)
    if len(lines) > 3:
        raise SystemExit(f"{name}: the text needs {len(lines)} lines and only 3 fit; shorten it")
    team = card["kind"] == "TEAM"
    color, tint = (AMBER, "#292820") if team else (SAGE, "#202d25")
    body = "".join(f'<text x="22" y="{186 + i * 20}" font-size="14" fill="{SOFT}">{escape(line)}</text>'
                   for i, line in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="410" height="272" viewBox="0 0 410 272" role="img" aria-labelledby="t d">
<title id="t">{escape(name)}</title><desc id="d">{escape(card["text"])}</desc>
<defs><style>{STYLE}</style><clipPath id="c"><rect x="1" y="1" width="408" height="270" rx="14"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="410" height="272" fill="#10100f"/><rect width="410" height="124" fill="#171715"/>{SCENES[card["file"]]}<path d="M0 124H410" stroke="#383731"/></g>
<rect x="1" y="1" width="408" height="270" rx="14" fill="none" stroke="{LINE}" stroke-width="1.500"/>
<text x="22" y="158" font-size="21" font-weight="800" fill="{WHITE}">{escape(name)}</text>
<rect x="340" y="141" width="48" height="21" rx="10.500" fill="{tint}"/><text x="364" y="155.500" text-anchor="middle" font-size="11" font-weight="700" fill="{color}">{"Team" if team else "Solo"}</text>
{body}
<text x="22" y="254" font-size="12.500" fill="{SAGE}">{escape(card["stack"])}</text>
</svg>
'''


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for item in json.loads(Path("projects.json").read_text(encoding="utf-8"))["projects"]:
        if "card" in item:
            path = OUTPUT / f'{item["card"]["file"]}.svg'
            path.write_text(build(item["name"], item["card"]), encoding="utf-8")
            print(path)


if __name__ == "__main__":
    main()
