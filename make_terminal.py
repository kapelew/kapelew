"""Generates terminal.svg: a small terminal that types itself out once.

Icons in icons/ come from https://github.com/tandpfun/skill-icons (MIT).
"""
import re
from html import escape

INTRO = [
    ("whoami", ["software engineer"]),
    ("cat focus.txt", ["web development", "devops", "optimizing the work/nap ratio"]),
]
STACK = [
    ("frontend/", [("ts", "TypeScript"), ("js", "JavaScript"), ("angular", "Angular"), ("react", "React"), ("nextjs", "Next.js"), ("tailwind", "Tailwind"), ("reactivex", "RxJS")]),
    ("backend/", [("java", "Java"), ("spring", "Spring"), ("python", "Python"), ("postgres", "Postgres"), ("supabase", "Supabase"), ("git", "Git")]),
    ("devops/", [("linux", "Linux"), ("bash", "Bash"), ("redhat", "Red Hat"), ("docker", "Docker"), ("kubernetes", "Kubernetes"), ("jenkins", "Jenkins"), ("vercel", "Vercel")]),
]
PROMPT = "kapelew@github:~$ "
W, CHAR, LINE, LEFT, TOP, BAR = 800, 13.2, 34, 30, 84, 42
ICON, STEP, ROW, ICONS_X = 52, 87, 98, 172
H = TOP + LINE * (sum(1 + len(a) for _, a in INTRO) + 1) + ROW * len(STACK) + 44
BG = "#050b09"

out = []
t, y = .5, TOP


def text(s, x, cls, delay):
    out.append(f'<text class="{cls} s" x="{x:.1f}" y="{y}" textLength="{len(s.rstrip()) * CHAR:.1f}" '
               f'style="animation-delay:{delay:.2f}s">{escape(s.rstrip())}</text>')


def command(cmd):
    global t, y
    x = LEFT + len(PROMPT) * CHAR
    text(PROMPT, LEFT, "p", t)
    t += .4
    text(cmd, x, "c", t)
    typing = len(cmd) * .07
    out.append(f'<rect class="k" x="{x:.1f}" y="{y-24}" width="{W}" height="32" style="--w:{len(cmd) * CHAR:.1f}px;'
               f'animation:type {typing:.2f}s steps({len(cmd)}) {t:.2f}s both"/>')
    t += typing + .3
    y += LINE


def icon(name, x, top):
    svg = open(f"icons/{name}.svg", encoding="utf-8").read()
    box = re.search(r'viewBox="([^"]+)"', svg)[1]
    body = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S)[1]
    # unikalne id, bo wszystkie ikony trafiają do jednego pliku
    for i in set(re.findall(r'\bid="([^"]+)"', body)):
        body = re.sub(rf'(id="|url\(#|href="#){re.escape(i)}(?=["\)])', rf"\g<1>{name}-{i}", body)
    return f'<svg x="{x}" y="{top}" width="{ICON}" height="{ICON}" viewBox="{box}" fill="none">{body}</svg>'


for cmd, answer in INTRO:
    command(cmd)
    for line in answer:
        text(line, LEFT, "o", t)
        t += .15
        y += LINE
    t += .3

command("ls ~/stack")
y -= 12
for folder, items in STACK:
    y += 34
    text(folder, LEFT, "o", t)
    y -= 34
    for n, (name, label) in enumerate(items):
        x = ICONS_X + n * STEP
        out.append(f'<g class="s" style="animation-delay:{t:.2f}s"><g filter="url(#g)">{icon(name, x, y)}</g>'
                   f'<text class="l" x="{x + ICON / 2}" y="{y + ICON + 18}">{label}</text></g>')
        t += .06
    t += .1
    y += ROW
y += 22
text(PROMPT, LEFT, "p", t)
out.append(f'<rect class="u" x="{LEFT + len(PROMPT) * CHAR:.1f}" y="{y-19}" width="12" height="24" style="animation-delay:{t:.2f}s,0s"/>')

names = ", ".join(label for _, items in STACK for _, label in items)
head = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" role="img" aria-label="Software engineer. Stack: {names}">
<style>
text{{font:22px ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace}}
.p{{fill:#1c8a63}}.c{{fill:#c9f7e2}}.o{{fill:#35c28d}}
.l{{font-size:13px;fill:#2a9d74;text-anchor:middle}}
.s{{animation:show .01s linear both}}
.k{{fill:{BG}}}
.u{{fill:#35c28d;animation:show .01s linear both,blink 1.1s steps(1) infinite}}
@keyframes show{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes type{{to{{transform:translateX(var(--w))}}}}
@keyframes blink{{50%{{fill-opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.s,.u{{animation:none}}.k{{display:none}}}}
</style>
<filter id="g" color-interpolation-filters="sRGB"><feColorMatrix values=".28 .36 .14 0 .0  .55 .5 .24 0 .05  .42 .42 .2 0 .03  0 0 0 1 0"/></filter>
<clipPath id="c"><rect width="{W}" height="{H}" rx="14"/></clipPath>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>'''
out.append(f'<rect width="{W}" height="{BAR}" fill="#0b1a15"/>')
for i, color in enumerate(("#1c8a63", "#14624a", "#0e4534")):
    out.append(f'<circle cx="{26 + i * 22}" cy="{BAR / 2}" r="6.5" fill="{color}"/>')
out.append(f'</g><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="none" stroke="#14402f" stroke-width="2"/></svg>')
open("terminal.svg", "w", encoding="utf-8").write("\n".join([head, *out]))
