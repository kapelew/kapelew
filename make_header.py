"""Generates header.svg: particles gather into the name, light up, then scatter."""
import math
import random

random.seed(7)
FONT = {
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
}
W, H, STEP, WORD = 1000, 300, 9.6, "KAPELEW"
cols = (len(WORD) * 6 - 1) * 2
x0, y0 = (W - (cols - 1) * STEP) / 2, (H - 13 * STEP) / 2

dots = []
for n, letter in enumerate(WORD):
    for r, row in enumerate(FONT[letter]):
        for c, bit in enumerate(row):
            if bit == "1":
                for i in (0, 1):
                    for j in (0, 1):
                        dots.append((x0 + ((n * 6 + c) * 2 + i) * STEP, y0 + (r * 2 + j) * STEP))

out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="kapelew">
<style>
.p{{fill:#1f9a6d;animation:m 14s cubic-bezier(.3,0,.15,1) infinite both;animation-delay:var(--t)}}
.b{{fill:#0f6b4c;opacity:.45;animation:d 14s ease-in-out infinite alternate}}
@keyframes m{{0%,100%{{transform:translate(var(--x),var(--y));fill:#0b5a40}}30%,78%{{transform:none;fill:#1f9a6d}}24%{{fill:#14805a}}}}
@keyframes d{{to{{transform:translate(var(--x),var(--y))}}}}
@media (prefers-reduced-motion:reduce){{.p,.b{{animation:none}}}}
</style>
<rect width="{W}" height="{H}" rx="14" fill="#0a1210"/>''']
for _ in range(60):
    out.append(f'<circle class="b" cx="{random.uniform(15, W-15):.0f}" cy="{random.uniform(15, H-15):.0f}" r="{random.uniform(.8, 2):.1f}" style="--x:{random.uniform(-50, 50):.0f}px;--y:{random.uniform(-35, 35):.0f}px"/>')
for x, y in dots:
    tx, ty = random.uniform(12, W - 12), random.uniform(12, H - 12)
    delay = -2.6 + 1.2 * x / W + random.uniform(0, .5)
    out.append(f'<circle class="p" cx="{x:.1f}" cy="{y:.1f}" r="3.5" style="--x:{tx-x:.0f}px;--y:{ty-y:.0f}px;--t:{delay:.2f}s"/>')
out.append("</svg>")
open("header.svg", "w").write("\n".join(out))
