from html import escape

KW, ST, FN, TX = '#ff7ab2', '#f0d478', '#7fd1ff', '#dbe4f5'
code = [
    [('class ', KW), ('Engineer', FN), (':', TX)],
    [('    name  = ', TX), ('"Raza Ullah"', ST)],
    [('    role  = ', TX), ('"Software Engineer"', ST)],
    [('    stack = [', TX), ('"Python"', ST), (', ', TX), ('"Django"', ST), (']', TX)],
    [('', TX)],
    [('    def ', KW), ('work', FN), ('(self):', TX)],
    [('        return ', KW), ('automate', FN), ('(tasks)', TX)],
]
lines, clips = [], []
for i, parts in enumerate(code):
    y = 150 + i * 29
    n = sum(len(t) for t, _ in parts)
    if not n:
        lines.append(f'<text class="num" x="706" y="{y}">{i+1}</text>')
        continue
    begin = 0.8 + i * 0.55
    clips.append(f'<clipPath id="c{i}"><rect x="690" y="{y-20}" width="0" height="28">'
                 f'<animate attributeName="width" from="0" to="440" begin="{begin}s" dur="0.9s" fill="freeze"/></rect></clipPath>')
    spans = ''.join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    lines.append(f'<text class="code" xml:space="preserve" x="722" y="{y}" clip-path="url(#c{i})">{spans}</text>'
                 f'<text class="num" x="706" y="{y}">{i+1}</text>')

sparks = ''.join(f'<circle class="sp" cx="{x}" cy="{y}" r="{r}" style="animation-delay:-{d}s"/>'
                 for x, y, r, d in [(58,70,2,0),(330,42,1.6,1),(590,96,2.4,2),(640,352,1.8,3),(468,372,2,4),(1158,64,2.2,2.5),(250,360,1.4,1.5),(120,330,2.4,3.5)])

chips = ''
x = 72
for t, w in [('PYTHON', 98), ('DJANGO', 102), ('SCRAPY', 100), ('AUTOMATION', 140)]:
    chips += (f'<g><rect class="chip" x="{x}" y="318" width="{w}" height="34" rx="17"/>'
              f'<text class="ct" x="{x+w/2}" y="340">{t}</text></g>')
    x += w + 12

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="400" viewBox="0 0 1200 400" role="img" aria-label="Raza Ullah, Software Engineer, Python Automation">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1e3a9f"/><stop offset=".55" stop-color="#4327a8"/><stop offset="1" stop-color="#7a2a9c"/></linearGradient>
<linearGradient id="gold" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="600" y2="0" spreadMethod="reflect">
<stop offset="0" stop-color="#f2c14e"/><stop offset=".35" stop-color="#ffd86b"/><stop offset=".5" stop-color="#fff6d0"/><stop offset=".65" stop-color="#ffd86b"/><stop offset="1" stop-color="#f2c14e"/>
<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="1200 0" dur="7s" repeatCount="indefinite"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffd86b" stop-opacity=".28"/><stop offset="1" stop-color="#ffd86b" stop-opacity="0"/></radialGradient>
<radialGradient id="blue"><stop offset="0" stop-color="#22d3ee" stop-opacity=".35"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
{''.join(clips)}
</defs>
<style>
.name{{font:700 76px Georgia,'Times New Roman',serif;fill:url(#gold)}}
.role{{font:600 33px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#fff;letter-spacing:5px}}
.auto{{font:400 23px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#dbe4ff;letter-spacing:9px}}
.over{{font:600 14px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#ffd86b;letter-spacing:6px}}
.code{{font:17px Consolas,Menlo,monospace}}
.num{{font:13px Consolas,Menlo,monospace;fill:#9aa6e8;text-anchor:end}}
.chip{{fill:#ffd86b;fill-opacity:.08;stroke:#ffd86b;stroke-opacity:.65}}
.ct{{font:600 13px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#f0d478;letter-spacing:2px;text-anchor:middle}}
.in{{animation:in 1.1s ease-out both}}
@keyframes in{{from{{opacity:0;transform:translateX(-34px)}}to{{opacity:1;transform:none}}}}
.sp{{fill:#f0d478;animation:tw 4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.12}}50%{{opacity:.95}}}}
.run{{fill:none;stroke:#fff1b8;stroke-width:2.5;stroke-linecap:round;stroke-dasharray:190 2930;animation:run 6s linear infinite}}
@keyframes run{{to{{stroke-dashoffset:-3120}}}}
.o1{{animation:o 11s ease-in-out infinite alternate}}
.o2{{animation:o 14s ease-in-out infinite alternate-reverse}}
@keyframes o{{to{{transform:translate(90px,-30px)}}}}
.cur{{animation:blink 1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
</style>
<rect width="1200" height="400" rx="22" fill="url(#bg)"/>
<circle class="o1" cx="180" cy="90" r="230" fill="url(#glow)"/>
<circle class="o2" cx="860" cy="300" r="250" fill="url(#blue)"/>
<rect x="14" y="14" width="1172" height="372" rx="16" fill="none" stroke="#ffd86b" stroke-opacity=".35"/>
<rect class="run" x="14" y="14" width="1172" height="372" rx="16"/>
{sparks}
<g class="in"><path d="M72 76h40" stroke="#ffd86b" stroke-width="2"/><text class="over" x="126" y="81">PORTFOLIO</text></g>
<g class="in" style="animation-delay:.2s"><text class="name" x="68" y="166">Raza Ullah</text></g>
<g class="in" style="animation-delay:.45s"><text class="role" x="72" y="224" textLength="520" lengthAdjust="spacing">SOFTWARE ENGINEER</text></g>
<g class="in" style="animation-delay:.7s"><text class="auto" x="72" y="272" textLength="440" lengthAdjust="spacing">PYTHON AUTOMATION</text></g>
<g class="in" style="animation-delay:.95s">{chips}</g>
<rect x="670" y="66" width="474" height="286" rx="16" fill="#1a1a5e" fill-opacity=".72" stroke="#ffd86b" stroke-opacity=".45"/>
<path d="M670 106h474" stroke="#ffd86b" stroke-opacity=".22"/>
<circle cx="696" cy="86" r="6" fill="#ff5f57"/><circle cx="717" cy="86" r="6" fill="#febc2e"/><circle cx="738" cy="86" r="6" fill="#28c840"/>
<text class="num" x="958" y="91" style="text-anchor:middle">engineer.py</text>
{''.join(lines)}
<rect class="cur" x="722" y="336" width="10" height="3" fill="#f0d478"/>
</svg>'''
open('cover.svg', 'w', encoding='utf-8', newline='\n').write(svg)
