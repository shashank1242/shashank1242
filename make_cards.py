#!/usr/bin/env python3
"""Generate the animated intro and project cards (*.svg) used in README.md."""
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
SANS = "font-family=\"system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif\""
MONO = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
STILL = "@media (prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}"
rng = random.Random(7)


def write(name, label, h, css, body):
    (HERE / name).write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {h}" width="900" height="{h}" role="img" aria-label="{label}">
<style>{css}{STILL}</style>
<defs><clipPath id="c"><rect width="900" height="{h}" rx="16"/></clipPath>
<linearGradient id="g"><stop stop-color="#39d353"/><stop offset=".5" stop-color="#d9ff8f"/><stop offset="1" stop-color="#39d353"/></linearGradient></defs>
<g clip-path="url(#c)"><rect width="900" height="{h}" fill="#0d1117"/>
{body}
</g></svg>
''')


def intro():
    lines = ["I make AI agents do wild things.", "One sentence in. A physics simulation out.",
             "I turned a codebase into a universe.", "I built an AI that knows you're lying.",
             "My commit graph literally says MONEY."]
    n, each = len(lines), 3
    on, off = 100 / n * .12, 100 / n * .9
    css = (f".l{{opacity:0;animation:show {n * each}s infinite}}"
           f"@keyframes show{{0%{{opacity:0;transform:translateY(12px)}}{on:.1f}%,{off:.1f}%{{opacity:1;transform:none}}"
           f"{100 / n:.1f}%,100%{{opacity:0;transform:translateY(-12px)}}}}"
           ".s{animation:slide 5s linear infinite}@keyframes slide{from{transform:translateX(-900px)}to{transform:translateX(900px)}}")
    # Start half a second in, so paused (reduced-motion) viewers still see the first line.
    text = "".join(f'<text class="l" style="animation-delay:{i * each - (.5 if i == 0 else 0)}s" x="450" y="178" {MONO} '
                   f'font-size="25" text-anchor="middle" fill="#c9d1d9"><tspan fill="#39d353">$ </tspan>{t}</text>'
                   for i, t in enumerate(lines))
    write("intro.svg", "Shashank: I make AI agents do wild things", 225, css, f'''
<text x="450" y="116" {SANS} font-size="98" font-weight="900" letter-spacing="6" text-anchor="middle" fill="url(#g)">SHASHANK</text>
{text}<rect class="s" y="221" width="900" height="4" fill="url(#g)"/>''')


def card(name, title, hook, lines, tag, colour, css, art):
    body = "".join(f'<text x="44" y="{150 + i * 31}" {SANS} font-size="21" fill="#aab4c0">{t}</text>' for i, t in enumerate(lines))
    write(name, f"{title}: {hook}", 260, css, f'''{art}
<rect width="7" height="260" fill="{colour}"/>
<text x="44" y="68" {SANS} font-size="44" font-weight="800" fill="#fff">{title}</text>
<text x="44" y="106" {SANS} font-size="24" font-weight="600" fill="{colour}">{hook}</text>
{body}<text x="44" y="234" {MONO} font-size="15" fill="{colour}">{tag}</text>''')


def pendulum(seconds=14, dt=.002):
    """Tip of a double pendulum (unit masses and rods), integrated with RK4."""
    def f(s):
        a, b, u, v = s
        d, g = a - b, 9.81
        k = 1 + math.sin(d) ** 2
        p = -v * v * math.sin(d) - 2 * g * math.sin(a)
        q = u * u * math.sin(d) - g * math.sin(b)
        return u, v, (p - math.cos(d) * q) / k, (2 * q - math.cos(d) * p) / k
    s, out = (1.9, 2.4, 0.0, 0.0), []
    for i in range(int(seconds / dt)):
        if i % 12 == 0:
            out.append((705 + 57 * (math.sin(s[0]) + math.sin(s[1])), 115 + 57 * (math.cos(s[0]) + math.cos(s[1]))))
        k1 = f(s); k2 = f([x + dt / 2 * k for x, k in zip(s, k1)])
        k3 = f([x + dt / 2 * k for x, k in zip(s, k2)]); k4 = f([x + dt * k for x, k in zip(s, k3)])
        s = [x + dt / 6 * (a + 2 * b + 2 * c + d) for x, a, b, c, d in zip(s, k1, k2, k3, k4)]
    return out


def omnific():
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pendulum())
    css = (".t{stroke-dasharray:16 84;animation:go 14s linear infinite}@keyframes go{from{stroke-dashoffset:0}to{stroke-dashoffset:-100}}")
    card("omnific.svg", "OMNIFIC", "Type a sentence. Get a physics simulation.",
         ["AI agents research it, write the math,", "run the solver and build it in 3D."],
         "python / next.js / three.js / temporal", "#58c4ff", css,
         f'<path d="{d}" fill="none" stroke="#1d3a4d" stroke-width="1.5"/>'
         f'<path class="t" d="{d}" pathLength="100" fill="none" stroke="#58c4ff" stroke-width="3.5" stroke-linecap="round"/>'
         '<circle cx="705" cy="115" r="5" fill="#fff"/>')


def cic():
    css = "g.o{transform-origin:725px 130px;animation:spin linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
    art = "".join(f'<circle cx="{rng.uniform(540, 895):.0f}" cy="{rng.uniform(5, 255):.0f}" r="{rng.uniform(.6, 1.6):.1f}" fill="#8b949e"/>' for _ in range(45))
    for r, n, secs in ((42, 4, 14), (76, 7, 24), (110, 11, 38)):
        nodes = ""
        for i in range(n):
            a = math.tau * (i + rng.uniform(-.2, .2)) / n
            x, y = 725 + r * math.cos(a), 130 + r * math.sin(a)
            nodes += (f'<path d="M725 130L{x:.0f} {y:.0f}" stroke="#c297ff" stroke-opacity=".16"/>'
                      f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(3.5, 7):.1f}" fill="{rng.choice(["#c297ff", "#58c4ff", "#ff9bd2", "#39d353"])}"/>')
        art += f'<circle cx="725" cy="130" r="{r}" fill="none" stroke="#2b2440"/><g class="o" style="animation-duration:{secs}s">{nodes}</g>'
    card("cic-ide.svg", "CIC IDE", "Your codebase is now a universe.",
         ["Fly through your code in 2D or 3D while", "Claude, Codex and Gemini build in parallel."],
         "typescript / node.js / mcp / tree-sitter", "#c297ff", css, art + '<circle cx="725" cy="130" r="11" fill="#fff"/>')


def interrobot():
    def wave(x):
        k = x % 300
        return 105 + math.sin(k / 300 * math.tau * 6) * 9 + math.sin(k / 300 * math.tau * 17) * 48 * math.exp(-((k - 170) / 38) ** 2)
    d = "M" + "L".join(f"{560 + x} {wave(x):.1f}" for x in range(0, 603, 3))
    css = (".w{animation:roll 4s linear infinite}@keyframes roll{to{transform:translateX(-300px)}}"
           ".m{transform-origin:560px 0;animation:lie 8s ease-in-out infinite alternate}@keyframes lie{from{transform:scaleX(.18)}to{transform:scaleX(.96)}}"
           ".b{animation:blink 1s steps(2,jump-none) infinite}@keyframes blink{from{opacity:1}to{opacity:.25}}")
    card("interrobot.svg", "INTERROBOT", "The AI that knows you're lying.",
         ["It catches your contradictions, tracks a", "deception score and turns up the heat."],
         "python / fastapi / openai / pgmpy", "#ff6b6b", css,
         '<clipPath id="v"><rect x="560" y="35" width="300" height="140"/></clipPath><rect x="560" y="35" width="300" height="140" fill="#160f14" stroke="#3b2027"/>'
         f'<g clip-path="url(#v)"><path class="w" d="{d}" fill="none" stroke="#ff6b6b" stroke-width="2.5" stroke-linejoin="round"/></g>'
         '<circle class="b" cx="578" cy="53" r="5" fill="#ff6b6b"/>'
         f'<text x="560" y="203" {MONO} font-size="14" fill="#ff9d9d">DECEPTION SCORE</text>'
         '<rect x="560" y="214" width="300" height="14" fill="#2a171b"/><rect class="m" x="560" y="214" width="300" height="14" fill="#ff6b6b"/>')


if __name__ == "__main__":
    intro(), omnific(), cic(), interrobot()
