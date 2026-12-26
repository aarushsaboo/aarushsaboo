"""Regenerates the project cards and icons in this folder.
Needs: pip install fonttools uharfbuzz   (font: Bahnschrift, ships with Windows)
Text is converted to outlines so it looks the same on every device."""
import os
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
FACE = hb.Face(hb.Blob.from_file_path("C:/Windows/Fonts/bahnschrift.ttf"))


def text(s, x, y, size, fill, wght=700, wdth=100):
    font = hb.Font(FACE)
    font.set_variations({"wght": wght, "wdth": wdth})
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(font, buf)
    k = size / FACE.upem
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for g, p in zip(buf.glyph_infos, buf.glyph_positions):
        font.draw_glyph_with_pen(g.codepoint, TransformPen(pen, (k, 0, 0, -k, x + p.x_offset * k, y)))
        x += p.x_advance * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'


def anim(name, frames, dur, delay=0, ease="cubic-bezier(.2,.8,.2,1)", origin="50% 50%"):
    return (f"@keyframes {name}{{{frames}}}"
            f".{name}{{animation:{name} {dur}s {ease} {delay}s infinite both;transform-box:fill-box;transform-origin:{origin}}}")


# Each icon is drawn in a 480x480 box and returns (css, svg).
def focus():
    css = anim("play", "0%,18%{transform:translate(-62px,-62px) scale(.72)}42%,84%{transform:none}100%{transform:translate(-62px,-62px) scale(.72)}", 7)
    body, n = "", 0
    tiles = [(356, 62, "#ffd13d"), (356, 158, "#2fc6b0"), (356, 254, "#ff8fc4"), (356, 350, "#7f8cff"),
             (24, 330, "#2fc6b0"), (134, 330, "#fff3d6"), (244, 330, "#ffd13d")]
    for x, y, c in tiles:
        dx, dy = (170, 30) if x == 356 else (0, 190)
        css += anim(f"t{n}", f"0%,{12+n}%{{transform:none;opacity:1}}{30+n}%,86%{{transform:translate({dx}px,{dy}px) rotate({(-1)**n*14}deg);opacity:0}}100%{{transform:none;opacity:1}}", 7)
        body += (f'<g class="t{n}" opacity="0">{rect(x, y, 100, 56, c, 8)}<circle cx="{x+72}" cy="{y+30}" r="15" fill="#14110f" opacity=".35"/>'
                 f'{rect(x+8, y+36, 40, 10, "#fff", 3)}{rect(x, y+63, 84, 7, "#ffc4bb", 3)}{rect(x, y+75, 52, 7, "#ff8f82", 3)}</g>')
        n += 1
    body += (f'<g class="play">{rect(30, 110, 420, 260, "#1a0705", 34)}'
             '<path d="M204 186v108a10 10 0 0 0 15 9l92-54a10 10 0 0 0 0-18l-92-54a10 10 0 0 0-15 9z" fill="#fff"/>'
             f'{rect(62, 332, 356, 8, "#5c2a24", 4)}{rect(62, 332, 150, 8, "#ff3b2b", 4)}<circle cx="212" cy="336" r="11" fill="#ff3b2b"/></g>')
    return css, body


def farm():
    css = (anim("sig", "0%{stroke-dashoffset:300}24%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:300}", 7, ease="ease-in-out")
           + anim("stem", "0%,20%{stroke-dashoffset:210}42%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:210}", 7, ease="ease-in-out")
           + anim("la", "0%,36%{transform:scale(0)}52%,92%{transform:none}100%{transform:scale(0)}", 7, origin="100% 100%")
           + anim("lb", "0%,42%{transform:scale(0)}58%,92%{transform:none}100%{transform:scale(0)}", 7, origin="0% 100%"))
    body = ('<circle cx="240" cy="180" r="150" fill="#f7c83b"/>'
            f'<g transform="rotate(-4 240 360)">{rect(66, 296, 348, 160, "#fff8e4", 14)}'
            f'{rect(94, 392, 292, 6, "#0c4a31", 3)}{rect(94, 414, 130, 10, "#c9c2a5", 5)}{rect(286, 414, 100, 10, "#c9c2a5", 5)}'
            '<path class="sig" d="M104 380c14-46 34-46 30-12s20 6 32-10 16 26 34 6 20-6 40-22" fill="none" stroke="#0c4a31" stroke-width="8" stroke-linecap="round" stroke-dasharray="300"/></g>'
            '<path class="stem" d="M242 344C250 290 236 240 240 146" fill="none" stroke="#0c4a31" stroke-width="16" stroke-linecap="round" stroke-dasharray="210"/>'
            '<path class="la" d="M238 206C150 214 96 170 88 84c92-4 148 40 150 122z" fill="#49b265"/>'
            '<path class="lb" d="M242 172c-4-84 44-134 138-142 6 92-46 142-138 142z" fill="#0c7a47"/>')
    return css, body


def docs():
    css, body = "", '<g transform="rotate(7 220 230)">' + rect(80, 40, 270, 350, "#8ea0ff", 18) + "</g>" + rect(60, 36, 280, 356, "#fff", 18)
    body += rect(90, 70, 130, 18, "#1b2a8f", 6)
    marks = {1: 190, 4: 150, 6: 206}
    for i in range(8):
        y = 112 + i * 32
        if i in marks:
            n = list(marks).index(i)
            css += anim(f"m{n}", f"0%,{8+n*12}%{{transform:scaleX(0)}}{20+n*12}%,92%{{transform:none}}100%{{transform:scaleX(0)}}", 7, origin="0% 50%")
            body += rect(84, y - 8, marks[i] + 12, 28, "#ffd23b", 5, f'class="m{n}"')
        body += rect(90, y, marks.get(i, [220, 0, 204, 220, 0, 214, 0, 120][i]), 12, "#1b2a8f" if i in marks else "#c6cdf3", 5)
    css += anim("ans", "0%,46%{transform:scale(0)}58%,92%{transform:none}100%{transform:scale(0)}", 7, origin="100% 100%")
    body += ('<g class="ans"><path d="M206 290h226a22 22 0 0 1 22 22v96a22 22 0 0 1-22 22h-10l8 32-44-32H206a22 22 0 0 1-22-22v-96a22 22 0 0 1 22-22z" fill="#0c1240"/>'
             + rect(210, 318, 214, 13, "#fff", 6) + rect(210, 342, 170, 13, "#fff", 6)
             + "".join(rect(210 + i * 46, 374, 36, 32, "#ffd23b", 8) + text(str(i + 1), 221 + i * 46, 398, 24, "#0c1240") for i in range(3)) + "</g>")
    return css, body


def lecture():
    css, body = "", ""
    hs = [40, 84, 130, 74, 160, 200, 120, 176, 96, 150, 64, 110, 46]
    for i, h in enumerate(hs):
        css += anim(f"w{i}", f"0%,100%{{transform:scaleY({.35 + (i * 7 % 5) / 10})}}50%{{transform:none}}", 1.1 + (i * 5 % 4) / 5, -i * .13, "ease-in-out")
        body += rect(36 + i * 32, 130 - h / 2, 20, h, "#fff" if i in (5, 7) else "#3a1002", 10, f'class="w{i}"')
    for i, w in enumerate([400, 340, 384, 210]):
        css += anim(f"l{i}", f"0%,{6+i*14}%{{transform:scaleX(0)}}{20+i*14}%,92%{{transform:none}}100%{{transform:scaleX(0)}}", 8, ease="linear", origin="0% 50%")
        body += rect(36, 272 + i * 46, w, 24, "#fff" if i == 3 else "#3a1002", 8, f'class="l{i}"')
    css += "@keyframes cur{50%{opacity:0}}.cur{animation:cur 1s steps(1) infinite}"
    return css, body + rect(262, 402, 10, 40, "#3a1002", 3, 'class="cur"')


def csv():
    css, body = "", rect(30, 30, 420, 420, "#fffaf0", 20)
    for c, h in enumerate([2, 3, 3, 5, 4, 6]):
        x = 48 + c * 65
        for r in range(6):
            y = 48 + r * 65
            body += rect(x, y, 59, 59, "#f3e6c0", 8) + rect(x + 12, y + 26, 22 + (c * 11 + r * 17) % 16, 8, "#c8b27a", 4)
            if r >= 6 - h:
                n = f"c{c}{r}"
                a = 6 + c * 5 + (5 - r) * 3
                css += anim(n, f"0%,{a}%{{transform:scale(0)}}{a+8}%,92%{{transform:none}}100%{{transform:scale(0)}}", 7)
                body += rect(x, y, 59, 59, "#e8432e" if c == 5 else "#1d1a14", 8, f'class="{n}"')
    css += anim("tr", "0%,54%{stroke-dashoffset:520}72%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:520}", 7, ease="ease-in-out")
    return css, body + '<path class="tr" d="M56 306L424 34" stroke="#2f6bff" stroke-width="14" stroke-linecap="round" stroke-dasharray="520" fill="none"/>'


def shield():
    css, body = "", ""
    msgs = [(-6, 70, 1, "#fff"), (-14, 250, 1, "#ffdf57"), (372, 40, -1, "#ffdf57"), (380, 214, -1, "#fff"), (356, 372, -1, "#fff")]
    for i, (x, y, d, c) in enumerate(msgs):
        css += anim(f"b{i}", f"0%{{transform:translate({-d*150}px,-20px);opacity:0}}18%{{opacity:1}}38%{{transform:translate({d*26}px,0)}}48%,60%{{transform:none;opacity:1}}84%,100%{{transform:translate({-d*70}px,170px) rotate({-d*50}deg);opacity:0}}", 5, -i * 1.0, "ease-in-out")
        body += (f'<g class="b{i}">{rect(x, y, 114, 66, c, 16)}<path d="M{x+(84 if d>0 else 14)} {y+60}h20l{8 if d>0 else -8} 24z" fill="{c}"/>'
                 f'<path d="M{x+36} {y+22}l22 22m0-22l-22 22" stroke="#d8264b" stroke-width="9" stroke-linecap="round"/>{rect(x+70, y+28, 28, 10, "#d8264b", 5)}</g>')
    css += anim("sh", "0%,100%{transform:none}50%{transform:scale(1.035)}", 2.5, ease="ease-in-out")
    s = "M240 36l146 50v136c0 104-60 172-146 214C154 394 94 326 94 222V86z"
    body += (f'<clipPath id="k"><path d="{s}"/></clipPath><g class="sh"><path d="{s}" fill="#ff5c8f" stroke="#4d0a2b" stroke-width="22" stroke-linejoin="round"/>'
             '<g clip-path="url(#k)"><path d="M160 214c-10-86 24-122 80-122s90 36 80 122l12 90H148z" fill="#4d0a2b"/>'
             '<path d="M120 440c0-90 46-134 120-134s120 44 120 134z" fill="#fff"/><path d="M214 256h52v62a26 26 0 0 1-52 0z" fill="#f2b48c"/>'
             '<ellipse cx="240" cy="208" rx="52" ry="62" fill="#ffcfa8"/><path d="M186 200c4-52 42-66 64-62 34 4 44 34 44 62-34 0-54-14-66-32-8 16-22 28-42 32z" fill="#4d0a2b"/>'
             '<path d="M222 236q18 16 36 0" stroke="#4d0a2b" stroke-width="6" stroke-linecap="round" fill="none"/></g></g>')
    return css, body


# slug, icon, background, ink, title lines, description lines, art on the right?, height
CARDS = [
    ("focus-mode", focus, "#ff3b2b", "#fff", ["YouTube", "Focus Mode"], ["The clutter goes.", "The video stays."], True, 700),
    ("bsec", farm, "#0f6b45", "#fff8e4", ["BSEC", "Technologies"], ["Farmers and buyers meet,", "sign and track payments."], False, 580),
    ("document-assistant", docs, "#3350f0", "#fff", ["Document", "Assistant"], ["Ask your documents. Get", "answers with sources."], True, 580),
    ("lecture-assistant", lecture, "#ff7033", "#3a1002", ["Lecture", "Assistant"], ["Lectures become text.", "Text becomes audio."], False, 580),
    ("csv-analysis", csv, "#ffc72e", "#1d1a14", ["CSV Data", "Analysis"], ["Drop in a spreadsheet,", "see what it says."], True, 580),
    ("trend-terra", shield, "#ffb0d2", "#4d0a2b", ["Trend-", "Terra"], ["A safer internet for", "women influencers."], False, 580),
]
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def write(name, w, h, css, body):
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><style>{css}{STILL}</style>{body}</svg>\n')


for slug, art, bg, ink, title, desc, right, H in CARDS:
    css, svg = art()
    hero = H > 600
    size, ts = (560, 122) if hero else (480, 116)
    ax = 1200 - size - 44 if right else 50
    tx = 64 if right else 590
    y = (H - (len(title) * ts * .98 + 120 + (90 if hero else 0))) / 2 + ts * .74
    t = ""
    for line in title:
        t += text(line, tx, y, ts, ink, 700, 75); y += ts * .98
    y -= 28
    for line in desc:
        t += text(line, tx, y, 42, ink, 400, 88); y += 52
    if hero:
        t += text("40+", tx, y + 62, 84, "#1a0705", 700, 75) + text("users on the", tx + 136, y + 28, 32, ink, 400, 88) + text("Chrome Web Store", tx + 136, y + 62, 32, ink, 400, 88)
    clip = f'<clipPath id="c"><rect width="1200" height="{H}" rx="36"/></clipPath>'
    write(slug + ".svg", 1200, H, css, f'{clip}<g clip-path="url(#c)">{rect(0, 0, 1200, H, bg)}<svg x="{ax}" y="{(H-size)/2}" width="{size}" height="{size}" viewBox="0 0 480 480" overflow="visible">{svg}</svg>{t}</g>')
    write(slug + "-icon.svg", 640, 640, css, f'<clipPath id="c"><rect width="640" height="640" rx="150"/></clipPath><g clip-path="url(#c)">{rect(0, 0, 640, 640, bg)}<svg x="90" y="90" width="460" height="460" viewBox="0 0 480 480" overflow="visible">{svg}</svg></g>')
