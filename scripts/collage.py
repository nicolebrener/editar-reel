"""Collage b-roll: <project>/collage.json -> fx/<name>.html + fx/<name>.js (for reel.json "html" inserts).

usage: collage.py <project>

Any "src" that starts with "lib/" comes from the skill's scrap library (assets/collage: Pinterest paper,
tape, push pins, corkboard, polaroid frame, fabrics, backgrounds, illustrated little people) and is copied
into <project>/assets/collage/ on the way. Other paths are relative to the project.

Real scraps (Pinterest PNGs: paper, tape, stamps, polaroids, fabric) that land in stop-motion steps
(no eased bounces), plus handwriting in Caveat and marker strokes drawn on.

Layer kinds (times "t" are seconds after the insert starts):
  bg      {src}                                    full-frame cover image
  img     {src, x, y, w, rot, t}                   a scrap
  photo   {src, frame, x, y, w, rot, t, inset}     a still inside a frame PNG (polaroid)
  text    {text, x, y, w, size, rot, color, t, write, font, align, weight}
  cal     {x, y, w, rot, t, month, first, days, today, marks}   iOS-style month (white, like a screenshot)
  calscroll {x, y, w, rot, t, year, months:[{label,first,days,today,target,marks}], land, s0, sdur}  the iPhone calendar scrolling month to month
  line    {x, y, w, rot, t, dur, color, width}     marker strike-through
  ring    {x, y, w, h, rot, t, dur, color, width}  marker circle
"""
import json
import math
import os
import sys

import shutil

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(SKILL, 'assets', 'collage')
HERE = None   # the project, set in main


def lib(path):
    """lib/x.png -> assets/collage/x.png, copied from the skill library into the project once."""
    if not isinstance(path, str) or not path.startswith('lib/'):
        return path
    rel = path[4:]
    dst = os.path.join(HERE, 'assets', 'collage', rel)
    if not os.path.exists(dst):
        srcf = os.path.join(LIB, rel)
        if not os.path.exists(srcf):
            sys.exit(f'collage: no está en la biblioteca: {path}')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(srcf, dst)
    return 'assets/collage/' + rel


def css_box(L, extra=''):
    s = f'left:{L["x"]}px;top:{L["y"]}px;'
    if 'w' in L:
        s += f'width:{L["w"]}px;'
    return s + extra


def cal_html(L):
    days = L.get('days', 31)
    first = L.get('first', 0)          # weekday of day 1, 0 = Sunday
    today = L.get('today')
    marks = {int(k): v for k, v in L.get('marks', {}).items()}
    head = ''.join(f'<span class="wd{" sun" if i == 0 else ""}">{d}</span>'
                   for i, d in enumerate(['D', 'L', 'M', 'M', 'J', 'V', 'S']))
    cells = ''
    prev = L.get('prevDays', 30)
    for k in range(first):
        cells += f'<div class="cd mute">{prev - first + k + 1}</div>'
    for d in range(1, days + 1):
        wd = (first + d - 1) % 7
        cls = 'cd' + (' sun' if wd == 0 else '') + (' today' if d == today else '')
        bar = ''.join(f'<i style="background:{c}"></i>' for c in marks.get(d, []))
        num = f'<b>{d}</b>' if d == today else str(d)
        cells += f'<div class="{cls}">{num}<span class="bars">{bar}</span></div>'
    return (f'<div class="cal">'
            f'<div class="ch"><span class="ham"><i></i><i></i><i></i></span><span class="mo">{L.get("month", "DIC.")}</span>'
            f'<span class="ic"><span class="lens"></span><span class="sq">{today or 1}</span></span></div>'
            f'<div class="wk">{head}</div><div class="grid">{cells}</div></div>')


def month_grid(m):
    first, days = m['first'], m['days']
    cells = ''.join('<div class="cd"></div>' for _ in range(first))
    for d in range(1, days + 1):
        wd = (first + d - 1) % 7
        cls = 'cd' + (' sun' if wd == 0 else '') + (' today' if d == m.get('today') else '') + \
            (' goal' if d == m.get('target') else '')
        bar = ''.join(f'<i style="background:{c}"></i>' for c in m.get('marks', {}).get(str(d), []))
        num = f'<b>{d}</b>' if d in (m.get('today'), m.get('target')) else str(d)
        cells += f'<div class="{cls}">{num}<span class="bars">{bar}</span></div>'
    return f'<div class="mb"><div class="ml">{m["label"]}</div><div class="grid">{cells}</div></div>'


def month_h(m):
    return 100 + -(-(m['first'] + m['days']) // 7) * 96


def calscroll_html(L):
    head = ''.join(f'<span class="wd{" sun" if i == 0 else ""}">{d}</span>'
                   for i, d in enumerate(['D', 'L', 'M', 'M', 'J', 'V', 'S']))
    rail = ''.join(month_grid(m) for m in L['months'])
    return (f'<div class="cal"><div class="ch"><span class="ham"><i></i><i></i><i></i></span><span class="mo">{L.get("year", "")}</span>'
            f'<span class="ic"><span class="lens"></span><span class="sq">{L.get("todayNum", 11)}</span></span></div>'
            f'<div class="wk">{head}</div><div class="vp" style="height:{L.get("vh", 660)}px"><div class="rail">{rail}</div></div></div>')


CSS = """
#{ID} .vp{overflow:hidden;position:relative}
#{ID} .ml{height:100px;font:800 52px Inter,sans-serif;color:#111;padding-left:24px;display:flex;align-items:center}
#{ID} .cd.goal b{display:inline-block;background:#111;color:#fff;border-radius:8px;padding:2px 10px;font-weight:600}
#{ID} .L{position:absolute;transform-origin:50% 50%}
#{ID} .L img{display:block;width:100%;height:auto}
#{ID} .bg{position:absolute;inset:0;background-size:cover;background-position:center}
#{ID} .tx{font-family:Caveat,cursive;font-weight:700;line-height:.95;white-space:pre-line}
#{ID} .tx.type{font-family:Inter,sans-serif;font-weight:800;line-height:1.1;letter-spacing:-0.01em}
#{ID} .tx .c{opacity:0}
#{ID} .ph{position:relative}
#{ID} .ph .still{position:absolute;object-fit:cover}
#{ID} .cal{background:#fbfbfb;padding:26px 22px 18px;box-shadow:0 2px 0 rgba(0,0,0,.04)}
#{ID} .ch{display:flex;align-items:center;justify-content:space-between;padding:0 24px 54px}
#{ID} .ham{display:flex;flex-direction:column;gap:9px}
#{ID} .ham i{display:block;width:34px;height:3px;background:#111}
#{ID} .mo{font:800 52px Inter,sans-serif;color:#111;letter-spacing:-.01em}
#{ID} .ic{display:flex;gap:30px;align-items:center}
#{ID} .lens{width:30px;height:30px;border:3.5px solid #111;border-radius:50%;position:relative}
#{ID} .lens:after{content:"";position:absolute;width:13px;height:3.5px;background:#111;right:-12px;bottom:-5px;transform:rotate(45deg)}
#{ID} .sq{width:40px;height:44px;border:3px solid #111;border-radius:8px;font:600 26px Inter,sans-serif;display:flex;align-items:center;justify-content:center}
#{ID} .wk,#{ID} .grid{display:grid;grid-template-columns:repeat(7,1fr)}
#{ID} .wd{text-align:center;font:600 24px Inter,sans-serif;color:#333;padding-bottom:22px}
#{ID} .sun{color:#8A8D94 !important}
#{ID} .cd{height:96px;text-align:center;font:500 28px Inter,sans-serif;color:#111;position:relative;padding-top:6px;box-sizing:border-box}
#{ID} .cd.mute{color:#d6d6d6}
#{ID} .cd.today b{display:inline-block;background:#111;color:#fff;border-radius:8px;padding:2px 10px;font-weight:600}
#{ID} .cd.today{outline:3px solid #6b6b6b;outline-offset:-8px;border-radius:14px}
#{ID} .bars{position:absolute;left:12px;right:12px;top:52px;display:flex;flex-direction:column;gap:5px}
#{ID} .bars i{display:block;height:6px;border-radius:3px}
#{ID} svg.mk{position:absolute;overflow:visible}
"""


def build(name, spec):
    html, js = [f'<style>{CSS}</style>'], []
    js.append('tl.set("#{ID} .L",{opacity:0},{T0});')
    for n, L in enumerate(spec['layers']):
        for key in ('src', 'frame'):
            if key in L:
                L[key] = lib(L[key])
        k = L['kind']
        cid = f'l{n}'
        t = L.get('t', 0)
        rot = L.get('rot', 0)
        z = L.get('z', n + 1)
        if k == 'bg':
            html.append(f'<div class="bg" style="background-image:url({L["src"]});z-index:0"></div>')
            continue
        if k == 'img':
            inner = f'<img src="{L["src"]}" alt="">'
        elif k == 'photo':
            ins = L.get('inset', [0.09, 0.07, 0.82, 0.68])   # left, top, width, height as fractions of the frame
            inner = (f'<div class="ph"><img class="still" src="{L["src"]}" alt="" style="left:{ins[0]*100}%;'
                     f'top:{ins[1]*100}%;width:{ins[2]*100}%;height:{ins[3]*100}%">'
                     f'<img src="{L["frame"]}" alt="" style="position:relative"></div>')
        elif k == 'text':
            chars = ''.join('<br>' if ch == '\n' else f'<span class="c">{ch}</span>' for ch in L['text'])
            cls = 'tx' + (' type' if L.get('font') == 'type' else '')
            inner = (f'<div class="{cls}" style="font-size:{L.get("size", 90)}px;color:{L.get("color", "#111")};'
                     f'text-align:{L.get("align", "left")}">{chars}</div>')
        elif k == 'cal':
            inner = cal_html(L)
        elif k == 'calscroll':
            inner = calscroll_html(L)
        elif k in ('line', 'ring'):
            w = L['w']
            h = L.get('h', 40)
            col = L.get('color', '#111')
            sw = L.get('width', 9)
            if k == 'line':
                d = f'M4 {h/2+4} C {w*0.3} {h/2-6}, {w*0.6} {h/2+8}, {w-4} {h/2-2}'
            else:
                d = (f'M{w*0.55} 6 C {w*0.95} 2, {w+6} {h*0.45}, {w*0.8} {h*0.85} C {w*0.55} {h+8}, 0 {h*0.95}, 4 {h*0.5}'
                     f' C 6 {h*0.15}, {w*0.4} 0, {w*0.7} 10')
            inner = (f'<svg class="mk" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><path d="{d}" fill="none" '
                     f'stroke="{col}" stroke-width="{sw}" stroke-linecap="round" pathLength="1" '
                     f'stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
        html.append(f'<div class="L {cid}" style="{css_box(L)}z-index:{z};transform:rotate({rot}deg)">{inner}</div>')
        sel = f'#{{ID}} .{cid}'
        T = f'{{T0}}+{t:.3f}'
        if k == 'calscroll':
            off = sum(month_h(m) for m in L['months'][:L.get('land', len(L['months']) - 1)])
            js.append(f'tl.fromTo("{sel} .rail",{{y:0}},{{y:-{off},duration:{L.get("sdur", 0.8)},ease:"power3.out",'
                      f'immediateRender:false}},{T}+{L.get("s0", 0.15)});')
            js.append(f'tl.set("{sel} .rail",{{y:0}},{{T0}});')
        if k in ('line', 'ring'):
            js.append(f'tl.set("{sel}",{{opacity:1}},{T});')
            js.append(f'tl.fromTo("{sel} path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{L.get("dur", 0.35)},'
                      f'ease:"none",immediateRender:false}},{T});')
            continue
        # stop-motion landing: two hand-placed frames, no easing
        j = L.get('jolt', 2.5)
        js.append(f'tl.set("{sel}",{{opacity:1,rotation:{rot + j},scale:1.035,x:{L.get("dx", 0)},y:{L.get("dy", -14)}}},{T});')
        js.append(f'tl.set("{sel}",{{rotation:{rot},scale:1,x:0,y:0}},{T}+0.067);')
        if L.get('wobble'):   # a hand nudging it again
            js.append(f'tl.set("{sel}",{{rotation:{rot - 1.2}}},{T}+{L["wobble"]});')
        if L.get('float'):    # floats on twos (8 fps steps), not an eased tween: keeps the stop-motion feel
            amp, ph = L['float'], L.get('phase', 0)
            for s in range(int(L.get('until', 2.0) / 0.125)):
                tt = 0.2 + s * 0.125
                y = amp * math.sin(ph + tt * 2 * math.pi / 1.6)
                r = rot + 0.25 * amp / 10 * math.sin(ph + tt * 2 * math.pi / 2.3)
                js.append(f'tl.set("{sel}",{{y:{y:.1f},rotation:{r:.2f}}},{T}+{tt:.3f});')
        if k == 'text':
            nch = len([c for c in L['text'] if c != '\n'])
            if L.get('write', True):
                dur = L.get('dur', min(1.0, 0.045 * nch))
                for ci in range(nch):
                    js.append(f'tl.set("{sel} .c:nth-of-type({ci + 1})",{{opacity:1}},{T}+{dur * ci / max(1, nch):.3f});')
            else:
                js.append(f'tl.set("{sel} .c",{{opacity:1}},{T});')
            js.append(f'tl.set("{sel} .c",{{opacity:0}},{{T0}});')
    js.append('tl.set("#{ID} .L",{opacity:0},{T1});')
    # set the per-char hide before the reveals (order matters for seeking)
    hides = [l for l in js if '.c",{opacity:0},{T0}' in l]
    rest = [l for l in js if l not in hides]
    js = rest[:1] + hides + rest[1:]
    os.makedirs(os.path.join(HERE, 'fx'), exist_ok=True)
    with open(os.path.join(HERE, 'fx', name + '.html'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(html))
    with open(os.path.join(HERE, 'fx', name + '.js'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(js))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('uso: collage.py <proyecto>')
    HERE = os.path.abspath(os.path.expanduser(sys.argv[1]))
    spec = json.load(open(os.path.join(HERE, 'collage.json'), encoding='utf-8'))
    for name, s in spec.items():
        build(name, s)
        print('fx/' + name)
