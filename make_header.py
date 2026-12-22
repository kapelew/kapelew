"""Generates kapelew.svg: Matrix-style digital rain that decodes into the name."""
import random

random.seed(11)
FONT = {
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
}
GLYPHS = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜ0123456789"
W, H, WORD, LOOP = 1000, 300, "KAPELEW", 16
CW, CH = 10.4, 13
# Okno jak w terminal.svg, który ma szerokość 800, stąd skala 1.25.
S = W / 800
BAR, RAIN_Y = 42 * S, 118
FULL = RAIN_Y + H
PROMPT, COMMAND, CHAR = "kapelew@github:~$", "cmatrix", 13.2 * S

out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {FULL}" role="img" aria-label="kapelew">
<style>
text{{font-family:"Hiragino Sans","Yu Gothic","Noto Sans CJK JP","MS Gothic",ui-monospace,monospace;text-anchor:middle}}
.t{{font:27.5px ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace;text-anchor:start}}
.r{{font-size:14px;fill:#12805a;animation:f var(--s) linear var(--t) infinite both}}
.h{{fill:#c9f7e2}}
.n{{font-size:12.5px;font-weight:700;fill:#35c28d;animation:d {LOOP}s linear var(--t) infinite both}}
@keyframes f{{from{{transform:translateY(var(--a))}}to{{transform:translateY(var(--b))}}}}
@keyframes d{{0%{{opacity:0}}1%{{opacity:1;fill:#f0fff8}}6%,80%{{opacity:1;fill:#35c28d}}88%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.r,.n{{animation:none}}}}
</style>
<clipPath id="c"><rect width="{W}" height="{FULL}" rx="{14 * S}"/></clipPath>
<g clip-path="url(#c)"><rect width="{W}" height="{FULL}" fill="#050b09"/>
<rect width="{W}" height="{BAR}" fill="#0b1a15"/>
<text class="t" x="{30 * S}" y="105" fill="#1c8a63" textLength="{len(PROMPT) * CHAR:.1f}">{PROMPT}</text>
<text class="t" x="{30 * S + (len(PROMPT) + 1) * CHAR:.1f}" y="105" fill="#c9f7e2" textLength="{len(COMMAND) * CHAR:.1f}">{COMMAND}</text>''']
for i, color in enumerate(("#1c8a63", "#14624a", "#0e4534")):
    out.append(f'<circle cx="{(26 + i * 22) * S}" cy="{BAR / 2}" r="{6.5 * S}" fill="{color}"/>')
# zagnieżdżone svg przycina deszcz do obszaru pod komendą
out.append(f'<svg y="{RAIN_Y}" width="{W}" height="{H}">')

for col in range(62):
    x = 8 + col * 16
    size = random.randint(7, 16)
    speed = random.uniform(4, 10)
    y = random.randint(20, H - 40)
    spans = "".join(
        f'<tspan x="{x}" dy="16" ' + ('class="h"' if i == size - 1 else f'opacity="{.08 + .5 * i / size:.2f}"')
        + f'>{random.choice(GLYPHS)}</tspan>' for i in range(size))
    top = y - size * 16
    out.append(f'<text class="r" y="{top}" style="--a:{-y-10}px;--b:{H+size*16-y+10}px;--s:{speed:.1f}s;--t:-{random.uniform(0, speed):.1f}s">{spans}</text>')

x0 = (W - ((len(WORD) * 6 - 1) * 2 - 1) * CW) / 2
y0 = (H - 13 * CH) / 2 + 5
for n, letter in enumerate(WORD):
    for r, row in enumerate(FONT[letter]):
        for c, bit in enumerate(row):
            if bit == "0":
                continue
            for i in (0, 1):
                for j in (0, 1):
                    gx, gy = (n * 6 + c) * 2 + i, r * 2 + j
                    start = random.Random(gx).uniform(0, 1.6) + gy * .07 - .9
                    out.append(f'<text class="n" x="{x0 + gx * CW:.1f}" y="{y0 + gy * CH:.0f}" style="--t:{start:.2f}s">{random.choice(GLYPHS)}</text>')
out.append(f'</svg></g><rect x="{S}" y="{S}" width="{W - 2 * S}" height="{FULL - 2 * S}" rx="{13 * S}" '
           f'fill="none" stroke="#14402f" stroke-width="{2 * S}"/></svg>')
open("kapelew.svg", "w", encoding="utf-8").write("\n".join(out))
