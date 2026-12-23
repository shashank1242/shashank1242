#!/usr/bin/env python3
"""Generate money-rain.svg: $1 bills falling past a MONEY contribution graph."""
import random
from pathlib import Path

FONT = {
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "O": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
    "E": ["####", "#...", "#...", "###.", "#...", "#...", "####"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
}
W, H, STEP, SIZE = 900, 300, 22, 18
ROWS = [".".join(FONT[c][r] for c in "MONEY") for r in range(7)]
COLS = 39
rng = random.Random(1)


def squares():
    left, top = (W - COLS * STEP + STEP - SIZE) / 2, (H - 7 * STEP + STEP - SIZE) / 2
    pad = (COLS - len(ROWS[0])) // 2
    for c in range(COLS):
        for r in range(7):
            on = 0 <= c - pad < len(ROWS[0]) and ROWS[r][c - pad] == "#"
            fill = rng.choice(["#39d353", "#39d353", "#2fbf4a"]) if on else "#161b22"
            yield f'<rect x="{left + c * STEP:g}" y="{top + r * STEP:g}" width="{SIZE}" height="{SIZE}" rx="4" fill="{fill}"/>'


def bills(n, scale, speed):
    for i in range(n):
        x = (i + rng.uniform(.2, .8)) * W / n
        fall, sway, flip = rng.uniform(*speed), rng.uniform(2.4, 4), rng.uniform(2.2, 4.2)
        size, tilt = rng.uniform(*scale), rng.uniform(-28, 28)
        # Negative delays start every bill mid-fall, so the sky is never empty.
        yield (f'<g transform="translate({x:.0f} 0)">'
               f'<g class="fall" style="animation-duration:{fall:.1f}s;animation-delay:-{(i * .618 % 1) * fall:.1f}s">'
               f'<g class="sway" style="animation-duration:{sway:.1f}s;animation-delay:-{rng.uniform(0, sway):.1f}s">'
               f'<g transform="rotate({tilt:.0f}) scale({size:.2f})">'
               f'<g class="flip" style="animation-duration:{flip:.1f}s;animation-delay:-{rng.uniform(0, flip):.1f}s">'
               '<use href="#bill"/></g></g></g></g></g>')


NL = "\n"
SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="One-dollar bills falling past the word MONEY">
<style>
.fall{{animation:fall linear infinite}}
.sway{{animation:sway ease-in-out infinite alternate}}
.flip{{animation:flip ease-in-out infinite alternate}}
@keyframes fall{{from{{transform:translateY(-60px)}}to{{transform:translateY({H + 60}px)}}}}
@keyframes sway{{from{{transform:translateX(-26px) rotate(-14deg)}}to{{transform:translateX(26px) rotate(14deg)}}}}
@keyframes flip{{from{{transform:scaleY(1)}}to{{transform:scaleY(.3)}}}}
@media (prefers-reduced-motion:reduce){{.fall,.sway,.flip{{animation-play-state:paused}}}}
</style>
<defs>
<clipPath id="card"><rect width="{W}" height="{H}" rx="14"/></clipPath>
<g id="bill" font-family="Georgia,'Times New Roman',serif" font-weight="700" text-anchor="middle" fill="#1f5c38">
<rect x="-46" y="-20" width="92" height="40" rx="3" fill="#cfe8c9" stroke="#2f7a4b" stroke-width="1.5"/>
<rect x="-41" y="-15.500" width="82" height="31" rx="2" fill="none" stroke="#5fa777"/>
<ellipse rx="13" ry="13.500" fill="#a9d3a6" stroke="#2f7a4b"/>
<text y="6.500" font-size="19">$</text>
<text x="-31" y="5.500" font-size="16">1</text><text x="31" y="5.500" font-size="16">1</text>
</g>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="#0d1117"/>
<g opacity=".5">
{NL.join(bills(9, (.5, .65), (9, 13)))}
</g>
{NL.join(squares())}
{NL.join(bills(9, (.75, 1.05), (5.5, 8.5)))}
</g>
</svg>
'''
Path(__file__).with_name("money-rain.svg").write_text(SVG)
