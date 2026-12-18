#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#f97316"; ACCENT2 = "#fbbf24"
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (20, 10, 3)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(int(20+18*y/H), int(10+8*y/H), int(3+4*y/H)))
    d.ellipse([-180, -220, 460, 340], fill=hx(ACCENT) + (60,))
    d.ellipse([840, 430, 1380, 920], fill=hx(ACCENT2) + (42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1546 · Whistleblower Guide", font=font(25, True), fill=(255, 247, 237))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x+16, 52), lab, font=font(20, True), fill=(67, 20, 7) if i == 0 else (255, 237, 213))
    d.text((52, 118), "Megaphone beacon · channel fit", font=font(30, True), fill=(255, 247, 237))
    # hero: megaphone + radiating arcs
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 255, 255, 14), outline=(255, 255, 255, 50), width=2)
    cx, cy = 300, 430
    for i, r in enumerate([150, 205, 260]):
        alpha = int(70 + 150 * (0.5 + 0.5 * math.sin(t * 6.28 - i * 1.1)))
        d.arc([cx-r+90, cy-r, cx+r+90, cy+r], start=-52, end=52, fill=hx(ACCENT) + (alpha,), width=16)
    d.polygon([(150, 385), (400, 285), (400, 575), (150, 475)], fill=hx(ACCENT))
    d.ellipse([378, 285, 424, 575], fill=(124, 45, 18))
    d.rounded_rectangle([105, 378, 158, 482], 16, fill=hx(ACCENT2))
    d.rounded_rectangle([175, 470, 218, 620], 16, fill=(255, 237, 213))
    d.text((92, 640), "VERIFY THE OFFICIAL CHANNEL", font=font(21, True), fill=hx(ACCENT2))
    # side cards
    cards = [("BEST-FIT CHANNEL", "Audit body"), ("RETALIATION RISK", "67 · high"), ("EVIDENCE READY", "50%")]
    for i, (lab, val) in enumerate(cards):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y+112], 28, fill=(255, 255, 255, 16), outline=(255, 255, 255, 45))
        d.text((762, y+18), lab, font=font(18, True), fill=hx(ACCENT))
        d.text((762, y+48), val, font=font(36, True), fill=(255, 255, 255))
    # channel bars
    for i, (lab, v) in enumerate([("audit", 100), ("ombudsman", 97), ("prosecutor", 82)]):
        y = 590 + i * 34
        d.text((732, y), lab, font=font(17, True), fill=(255, 237, 213))
        d.rounded_rectangle([850, y+2, 1152, y+20], 9, fill=(255, 255, 255, 35))
        d.rounded_rectangle([850, y+2, 850 + 302 * v / 100 * (0.82 + 0.18 * t), y+20], 9, fill=hx(ACCENT))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__":
    main()
