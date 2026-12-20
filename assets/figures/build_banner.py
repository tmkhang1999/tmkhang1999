"""Build the profile banner: the career route as a flight path between stars, in the
portfolio's night palette. Same stops and geometry idea as js/cosmic-hero.js on the
portfolio, so the two read as one design. Run: python assets/figures/build_banner.py
Output: assets/cosmic-banner.svg (CSS animation only, so it plays inside GitHub's <img>)."""
import math
import os

W, H = 1200, 440
BG, SURF, INK, INK2 = "#1C1A19", "#262422", "#F7F3ED", "#BDB5AC"
PEACH, MINT, LAV, BUTTER = "#F8B79B", "#A7DFC1", "#D9CBEF", "#F7E4A1"
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

# Facts match the portfolio Experience page; edit there first.
STOPS = [("SUNY Oswego", "2019"), ("Pionero", "2021"), ("Viettel", "2023"), ("Vitex", "2023"),
         ("COSI MSc", "2024"), ("DXOMARK", "2025"), ("CIAI thesis", "2026")]
# Sky panel occupies the right part of the banner.
X0, X1, Y0, Y1 = 610, 1150, 70, 395
PTS = [(0.04, 0.92), (0.18, 0.78), (0.34, 0.68), (0.50, 0.56), (0.64, 0.42), (0.80, 0.30), (0.93, 0.10)]


def rng(seed):
    s = [seed]
    def f():
        s[0] = (s[0] * 9301 + 49297) % 233280
        return s[0] / 233280
    return f


def rings(cx, cy, r0, n, skew):
    out = []
    for i in range(1, n + 1):
        r = r0 + i * 18
        d = []
        for j in range(61):
            a = j / 60 * math.pi * 2
            k = r * (1 + 0.06 * math.sin(3 * a + skew) + 0.04 * math.sin(5 * a + skew * 2))
            d.append("%s%.1f %.1f" % ("L" if j else "M", cx + k * math.cos(a) * 1.4, cy + k * math.sin(a)))
        out.append('<path d="%sZ" fill="none" stroke="%s" stroke-width="%s" opacity="%.3f"/>'
                   % ("".join(d), INK, 0.6 if i % 3 else 1.1, 0.10 + 0.015 * (n - i)))
    return out


def planet(cx, cy, r, fill):
    return ['<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" stroke="%s" stroke-width="1.8"/>' % (cx, cy, r, fill, INK),
            '<path d="M%.1f %.1f a%d %d 0 0 0 %d 0 a%d %.1f 0 0 1 %d 0" fill="#000" opacity="0.18"/>'
            % (cx - r, cy, r, r, 2 * r, r, r * 0.55, -2 * r)]


def qlen(a, c, b, n=40):
    # Arc length of one quadratic segment, by sampling.
    pts = [((1-t)**2*a[0] + 2*(1-t)*t*c[0] + t*t*b[0], (1-t)**2*a[1] + 2*(1-t)*t*c[1] + t*t*b[1]) for t in (i / n for i in range(n + 1))]
    return sum(math.hypot(q[0]-p[0], q[1]-p[1]) for p, q in zip(pts, pts[1:]))


DRAW_S = 3.0  # seconds for the whole route; each star fades in when the line reaches it


def build():
    P = [(X0 + px * (X1 - X0), Y0 + py * (Y1 - Y0)) for px, py in PTS]
    ctrl = [((a[0] + b[0]) / 2 + 24, (a[1] + b[1]) / 2 + 16) for a, b in zip(P, P[1:])]
    segs = [qlen(a, c, b) for a, c, b in zip(P, ctrl, P[1:])]
    L = sum(segs)
    reach = [0.0]
    for v in segs:
        reach.append(reach[-1] + v)
    o = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" role="img" font-family="%s">' % (W, H, W, FONT),
         '<title>Minh Khang Tran: computer vision research and AI systems</title>',
         '<desc>A night sky with a peach route joining seven stars, one per step of the career path: '
         'SUNY Oswego 2019, Pionero 2021, Viettel 2023, Vitex 2023, COSI MSc 2024, DXOMARK 2025 and the CIAI thesis 2026.</desc>',
         '<style>',
         '.tw{animation:tw 4s ease-in-out infinite}',
         '@keyframes tw{0%,100%{opacity:.85}50%{opacity:.2}}',
         '.route{stroke-dasharray:%d;stroke-dashoffset:%d;animation:draw %.1fs linear .4s forwards}' % (L + 2, L + 2, DRAW_S),
         '@keyframes draw{to{stroke-dashoffset:0}}',
         '.stop{opacity:0;animation:fade .5s ease-out forwards}',
         '@keyframes fade{to{opacity:1}}',
         '@media (prefers-reduced-motion: reduce){.tw,.route,.stop{animation:none}.route{stroke-dashoffset:0}.stop{opacity:1}}',
         '</style>',
         '<rect width="%d" height="%d" rx="14" fill="%s"/>' % (W, H, BG)]
    rnd = rng(11)
    for i in range(170):
        x, y, r, op = rnd() * W, rnd() * H, rnd() * 1.4 + 0.3, 0.2 + rnd() * 0.5
        cls = ' class="tw" style="animation-delay:%.1fs"' % (rnd() * 4) if i % 7 == 0 else ""
        o.append('<circle cx="%.1f" cy="%.1f" r="%.2f" fill="%s" opacity="%.2f"%s/>' % (x, y, r, INK if i % 11 else PEACH, op, cls))
    o += rings(1100, 300, 26, 6, 1.3) + planet(1100, 300, 30, LAV)
    o += rings(700, 430, 20, 5, 2.1) + planet(700, 430, 22, MINT)
    o.append('<circle cx="930" cy="395" r="11" fill="%s" stroke="%s" stroke-width="1.4"/>' % (BUTTER, INK))

    # Left: who, in three lines.
    o.append('<text x="64" y="128" font-size="46" font-weight="700" fill="%s">Minh Khang Tran</text>' % INK)
    o.append('<text x="64" y="172" font-size="24" fill="%s">Computer vision research &amp; AI systems</text>' % INK2)
    x = 64
    for word in ("LLM agents", "OCR & VLMs", "Computer vision"):
        w = 13.2 * len(word) + 30
        o.append('<rect x="%d" y="206" width="%d" height="38" rx="19" fill="%s" fill-opacity="0.16" stroke="%s" stroke-opacity="0.55"/>' % (x, w, PEACH, PEACH))
        o.append('<text x="%.1f" y="231" font-size="19" font-weight="600" text-anchor="middle" fill="%s">%s</text>' % (x + w / 2, INK, word.replace("&", "&amp;")))
        x += w + 12
    o.append('<text x="64" y="292" font-size="18" fill="%s">MSc COSI (Erasmus Mundus) &#183; Paris</text>' % INK2)
    o.append('<text x="64" y="320" font-size="18" fill="%s">Open to ML and Research Engineer roles</text>' % INK2)

    d = "M%.1f %.1f" % P[0]
    for c, b in zip(ctrl, P[1:]):
        d += " Q%.1f %.1f %.1f %.1f" % (c[0], c[1], b[0], b[1])
    o.append('<path d="%s" fill="none" stroke="%s" stroke-width="1.1" opacity="0.25" stroke-dasharray="3 7"/>' % (d, INK))
    o.append('<path class="route" d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (d, PEACH))
    for k, ((name, year), (x, y)) in enumerate(zip(STOPS, P)):
        last = k == len(STOPS) - 1
        g = ['<g class="stop" style="animation-delay:%.2fs">' % (0.3 + DRAW_S * reach[k] / L)]
        if last:
            g.append('<circle cx="%.1f" cy="%.1f" r="26" fill="%s" opacity="0.14"/>' % (x, y, PEACH))
            g.append('<circle cx="%.1f" cy="%.1f" r="16" fill="%s" opacity="0.22"/>' % (x, y, PEACH))
        g.append('<circle cx="%.1f" cy="%.1f" r="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, 9 if last else 6, PEACH if last else INK, BG))
        # Label sits above-left of its star: the route arrives from below-left and leaves up-right.
        g.append('<text x="%.1f" y="%.1f" text-anchor="end" fill="%s"><tspan font-size="%d" font-weight="600">%s</tspan>'
                 '<tspan font-size="16" font-family="%s" fill="%s" dx="8">%s</tspan></text>'
                 % (x - 12, y - 14, INK, 21 if last else 18, name, MONO, INK2, year))
        g.append('</g>')
        o += g
    o.append('</svg>')
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cosmic-banner.svg")
    with open(out, "w") as fh:
        fh.write("\n".join(o) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    build()
