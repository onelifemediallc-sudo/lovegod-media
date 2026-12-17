"""Love God. scripture card designs 2, 6 and 10 (Dustin's design mix, Dec 16, 2026; in use from Fri Dec 18).

All 1080x1350 on the light paper background, our colors: teal #51B5A9, deep teal #2A7F76, yellow #F8E34C, Lora type.
Verses are exact KJV (looked up, never from memory).

    import designs
    designs.split(label, headline_lines, ref, verse_lines, hi, out)          # design 2, Split headline
    designs.waves(ref, verse_lines, hi, tag, out)                            # design 6, Waves
    designs.stacked(ref, stack, tag, out)                                    # design 10, Stacked type
        stack = [(text, size, color, weight), ...]  color 'T' (teal) or 'DT' (deep teal)
"""
import math, zlib
from PIL import Image, ImageDraw, ImageFont
import paper
W, H = paper.W, paper.H
T, DT, Y = paper.T, paper.DT, paper.Y
PAPER = (238, 237, 233)

def lora(s, w=600):
    f = ImageFont.truetype(paper.FD + "Lora-Variable.ttf", s); f.set_variation_by_axes([w]); return f
pop = paper.pop

def _fit(d, lines, start, maxw, floor, top, bottom, lhk=1.38):
    s = start
    while True:
        f = lora(s); lh = int(s * lhk)
        if max(d.textlength(l, font=f) for l in lines) <= maxw and len(lines) * lh <= bottom - top: return f, lh
        s -= 2
        if s < floor: raise ValueError("text too long for this design")

def _verse(d, lines, hi, y, f, lh, col=DT):
    for i, l in enumerate(lines):
        if i == hi:
            bw = d.textlength(l, font=f); d.rectangle((W / 2 - bw / 2 - 14, y - 6, W / 2 + bw / 2 + 14, y + lh - 8), fill=Y)
        d.text((W / 2, y), l, font=f, fill=col, anchor="ma"); y += lh
    return y

def _bar(d, l, y, f, maxw=900):
    bw = d.textlength(l, font=f)
    if bw > maxw: raise ValueError("bar line too wide: " + l)
    d.rectangle((W / 2 - bw / 2 - 16, y - 4, W / 2 + bw / 2 + 16, y + f.size + 16), fill=Y)
    d.text((W / 2, y), l, font=f, fill=DT, anchor="ma"); return y + f.size + 20

def split(label, headline, ref, verse, hi, out):
    """Design 2. label: small caps line e.g. 'THE KING'S TABLE · 2 SAMUEL 9'; headline: 1-3 lines (yellow, on deep teal)."""
    im = paper.paper_bg(zlib.crc32(out.encode())); d = ImageDraw.Draw(im)
    top = 560; d.rectangle((0, 0, W, top), fill=DT)
    d.rectangle((W / 2 - 50, 120, W / 2 + 50, 124), fill=Y)
    d.text((W / 2, 150), label, font=pop(30), fill=PAPER, anchor="ma")
    fh, lhh = _fit(d, headline, 78, 920, 48, 0, 300, 1.25)
    y = 215 + (300 - len(headline) * lhh) // 2
    for l in headline: d.text((W / 2, y), l, font=fh, fill=Y, anchor="ma"); y += lhh
    fv, lh = _fit(d, verse, 58, 900, 38, 0, 470)
    y = top + 80 + (470 - len(verse) * lh) // 2
    y = _verse(d, verse, hi, y, fv, lh)
    d.text((W / 2, y + 30), ref + " · KJV", font=pop(34), fill=T, anchor="ma")
    d.text((W / 2, H - 110), "Love God.", font=lora(40), fill=DT, anchor="ma")
    im.save(out)

def _wave_poly(y0, amp, per, phase, k):
    pts = [((x) * k, (y0 + amp * math.sin(2 * math.pi * x / per + phase)) * k) for x in range(0, W + 11, 10)]
    return pts + [(W * k, H * k), (0, H * k)]

def waves(ref, verse, hi, tag, out):
    """Design 6. Paper card, teal reference label, KJV verse with yellow key line, one tag line on yellow, waves at the bottom."""
    im = paper.paper_bg(zlib.crc32(out.encode())); k = 2
    lay = Image.new("RGBA", (W * k, H * k), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    g.polygon(_wave_poly(1090, 22, 360, 0.6, k), fill=T + (255,))
    g.polygon(_wave_poly(1150, 26, 300, 2.4, k), fill=DT + (255,))
    for i in range(3):  # small foam lines
        x0 = 140 + i * 330
        g.line([((x0 + t) * k, (1062 + 9 * math.sin(t / 18)) * k) for t in range(0, 120, 4)], fill=T + (255,), width=5 * k)
    lay = lay.resize((W, H), Image.LANCZOS); im.paste(lay, (0, 0), lay)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 130), ref, font=pop(44), fill=T, anchor="ma")
    d.text((W / 2, 192), "KING JAMES VERSION", font=pop(24), fill=T, anchor="ma")
    d.rectangle((W / 2 - 50, 245, W / 2 + 50, 249), fill=Y)
    ft = lora(46); tag_h = len(tag) * 70 + 40
    fv, lh = _fit(d, verse, 64, 880, 40, 300, 1010 - tag_h)
    y = 300 + (1010 - tag_h - 300 - len(verse) * lh) // 2
    y = _verse(d, verse, hi, y, fv, lh) + 36
    for l in tag: y = _bar(d, l, y, ft) + 4
    d.text((W / 2, H - 105), "Love God.", font=lora(44), fill=Y, anchor="ma")
    im.save(out)

def stacked(ref, stack, tag, out):
    """Design 10. The verse is the design: big stacked lines of different sizes/weights in teal and deep teal."""
    im = paper.paper_bg(zlib.crc32(out.encode())); d = ImageDraw.Draw(im)
    cols = {"T": T, "DT": DT}
    rows = [(t, lora(s, w), cols[c]) for t, s, c, w in stack]
    for t, f, _ in rows:
        if d.textlength(t, font=f) > 940: raise ValueError("stack line too wide: " + t)
    hs = [int(f.size * 1.12) for _, f, _ in rows]
    total = sum(hs); ft = lora(46); block = total + 70 + 60 + len(tag) * 70
    y = 180 + (H - 240 - 80 - block) // 2
    d.rectangle((90, y - 50, 190, y - 46), fill=Y)
    for (t, f, c), h in zip(rows, hs):
        d.text((90, y), t, font=f, fill=c); y += h
    y += 40; d.text((90, y), ref + " · KJV", font=pop(34), fill=T); y += 90
    for l in tag:
        bw = d.textlength(l, font=ft); d.rectangle((74, y - 4, 74 + bw + 32, y + 62), fill=Y); d.text((90, y), l, font=ft, fill=DT); y += 70
    d.text((W / 2, H - 110), "Love God.", font=lora(40), fill=DT, anchor="ma")
    im.save(out)
