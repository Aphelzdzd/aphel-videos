"""Stickman actors on top of a Map Shorts map.

usage (same as geo_render2.py, run from the Map Shorts workspace):
  MAP_ENGINE=<map-shorts>/engine python geo_stick.py specs/<id>.json --preview 0,1.2,3.4
  MAP_ENGINE=<map-shorts>/engine python geo_stick.py specs/<id>.json

Extra spec key:
  "stickmen": [{
     "color": "orange", "label": "IKAW", "hat": "salakot" | "cap" | null, "scale": 1.0,
     "at": "Kung", "until": "Taiwan",            # optional: first word to search from / word to leave on
     "keys": [
       {"at": "Kung",   "pos": [21.12, 121.95], "pose": "stand"},            # pos = lat, lon on the map
       {"at": "totoo",  "pose": "cheer", "face": "happy", "say": "TOTOO!"},  # keeps the last pos
       {"at": "Japan",  "pos": [24.4, 122.9], "pose": "stand", "move": "jump", "hit": true},
       {"at": "lang",   "xy": [540, 1000], "pose": "shock", "face": "shock"} # xy = screen pixels
     ]}]
  off: [dx, dy] pixels beside the point (per key, or once for the whole actor).
  Philippine province shape:  "shapes": {"albay": {"province": "Albay", "label": "ALBAY", "color": [255,170,40], "opacity": 0.45}}
  Picture on the map:         "stickers": [{"at": "bulkan", "icon": "volcano", "pos": [13.257, 123.685], "size": 190,
                               "until": "word" (optional), "to": [lat, lon] + "dur" (optional travel), "wiggle": true}]
                              icon = a file name in assets/icons without .png; "xy" works instead of "pos"
  move: "walk" | "run" | "jump" (default: snap).  hit: impact star + shake + sound on landing.
"""
import json
import math
import os
import sys

sys.path.insert(0, os.environ.get("MAP_ENGINE") or sys.exit("set MAP_ENGINE to the map-shorts engine folder"))
import geo_render2 as GR  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from render import H, W, clamp, ease_out_back, font as _font, merc, smoother, text_img  # noqa: E402

COL = {"orange": (255, 140, 30), "blue": (60, 150, 255), "green": (60, 210, 110),
       "red": (240, 60, 60), "yellow": (255, 215, 40), "purple": (175, 105, 255), "grey": (190, 190, 190)}
INK = (18, 18, 24, 255)
SS = 2          # supersampling
SNAP = 0.20     # seconds for a pose change
PREP = 0.12     # wind-up before a jump

# angles in degrees, 0 = down, + = screen right. (upper arm L, forearm L, upper arm R, forearm R,
#                                                 thigh L, shin L, thigh R, shin R, lean, crouch)
POSES = {
    "stand": (-22, -12, 22, 12, -13, -8, 13, 8, 0, 0),
    "cheer": (-145, -165, 145, 165, -18, -10, 18, 10, 0, 0),
    "point": (-25, -10, 98, 95, -14, -8, 16, 10, 4, 0),
    "pointL": (-98, -95, 25, 10, -16, -10, 14, 8, -4, 0),
    "shock": (-125, -170, 125, 170, -24, -12, 24, 12, -8, 0),
    "think": (-30, 60, 40, 165, -12, -8, 12, 8, 5, 0),
    "shrug": (-55, -125, 55, 125, -13, -8, 13, 8, 0, 0),
    "sad": (-6, -2, 6, 2, -8, -5, 8, 5, 12, 6),
    "crouch": (-50, -20, 50, 20, -52, 28, 52, -28, 8, 26),
    "fly": (-120, -140, 120, 140, -45, -80, 35, 70, 8, 0),
    "look": (-25, -10, 120, 215, -14, -8, 14, 8, 6, 0),
}


FONT = os.path.join(os.path.dirname(os.path.abspath(GR.__file__)), "fonts", "Montserrat-Italic.ttf")


def font(size):
    return _font(FONT, size, 900)


def paste_c(base, im, cx, cy, scale=1.0):
    """Centred paste that also works when the image hangs over the frame edge."""
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    box = (max(0, -x), max(0, -y), min(im.width, base.width - x), min(im.height, base.height - y))
    if box[0] < box[2] and box[1] < box[3]:
        base.alpha_composite(im.crop(box), (x + box[0], y + box[1]))


def _dir(a, n):
    r = math.radians(a)
    return math.sin(r) * n, math.cos(r) * n


def _mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


class Stick:
    def __init__(self, geo, spec):
        self.g, self.s = geo, spec
        self.color = COL.get(spec.get("color", "orange"), COL["orange"])
        self.keys, idx, last = [], geo.find(spec["at"], 0) if spec.get("at") else 0, None
        pos = None
        for k in spec["keys"]:           # same rule as the map events: keys in spoken order,
            if k["at"] != last:          # neighbours with the same "at" share one word
                i = geo.find(k["at"], idx)
                idx, last = i + 1, k["at"]
            k = dict(k)
            k["t"] = max(0.0, (geo.words[i]["t"] if i > 0 else 0.0) + k.get("shift", 0.0))
            if "pos" in k:
                pos = ("ll", *merc(*k["pos"]))
            elif "xy" in k:
                pos = ("xy", *k["xy"])
            k["p"] = pos or ("xy", 540, 1100)
            self.keys.append(k)
        self.t0 = self.keys[0]["t"]
        self.t1 = geo.D
        if spec.get("until"):
            self.t1 = geo.words[geo.find(spec["until"], idx)]["t"]
        if geo.outro_t is not None:
            self.t1 = min(self.t1, geo.outro_t)

    def screen(self, k, cam):
        """Feet position on screen; "off" = pixels beside the map point, so its label stays readable."""
        p, (ox, oy) = k["p"], k.get("off") or self.s.get("off") or (0, 0)
        if p[0] == "xy":
            return p[1], p[2]
        cx, cy, z = cam
        n, x = 2 ** z, p[1]
        x += round((cx - x) / 256.0) * 256.0
        return W / 2 + (x - cx) * n + ox, H / 2 + (p[2] - cy) * n + oy

    @staticmethod
    def travel(k):
        return k.get("dur", {"jump": 0.55, "run": 0.7, "walk": 1.1}.get(k.get("move"), SNAP))

    def landings(self):
        return [k["t"] + (self.travel(k) if k.get("move") else 0.0) for k in self.keys if k.get("hit")]

    def draw(self, base, t, cam):
        if not self.t0 <= t < self.t1:
            return
        i = max(j for j, k in enumerate(self.keys) if k["t"] <= t)
        k, prev = self.keys[i], self.keys[i - 1] if i else None
        x, y = self.screen(k, cam)
        pose, dy = POSES[k.get("pose", "stand")], 0.0
        old = POSES[prev.get("pose", "stand")] if prev else POSES["crouch"]
        el, dur, mv = t - k["t"], self.travel(k), k.get("move")
        if mv and prev:                                  # travel, then settle into the pose
            x0, y0 = self.screen(prev, cam)
            u = clamp((el - (PREP if mv == "jump" else 0)) / max(0.01, dur - (PREP if mv == "jump" else 0)), 0, 1)
            v = u if mv != "jump" else smoother(u)
            x, y = x0 + (x - x0) * v, y0 + (y - y0) * v
            if mv == "jump":
                dy = -math.sin(math.pi * u) * max(150, 0.35 * math.hypot(x - x0, y - y0))
                cur = POSES["crouch"] if el < PREP else POSES["fly"]
            else:
                c = math.sin(el * (9 if mv == "walk" else 17))
                cur = (-35 * c, -35 * c + 30, 35 * c, 35 * c + 30, 30 * c, 30 * c - 14, -30 * c, -30 * c - 14, 8, 0)
                dy = -abs(c) * 8
            if el >= dur:
                w = (el - dur) / SNAP                    # land: crouch first, then snap up
                cur = _mix(POSES["crouch"], pose, clamp(ease_out_back(clamp(w, 0, 1)), 0, 1.15))
        else:
            cur = _mix(old, pose, clamp(ease_out_back(clamp(el / SNAP, 0, 1)), 0, 1.15))
        b = math.sin(t * 5.2) * 2.2                      # idle breathing
        s = self.s.get("scale", 1.0) * (ease_out_back(clamp((t - self.t0) / 0.18, 0, 1)) if self.t0 > 0.05 else 1)
        if s <= 0.05:
            return
        self.figure(base, x, y, dy, cur, s, b, k.get("face", "eyes"), t)
        for tl in self.landings():
            if 0 <= t - tl < 0.28:
                self.burst(base, *self.screen(k, cam), (t - tl) / 0.28, s)
        top = y + dy - 285 * s
        if self.s.get("label") and t - self.t0 < self.s.get("label_for", 2.2):
            im = text_img(self.s["label"], font(40), fill=(*self.color, 255), stroke=5, stroke_fill=INK, shadow=3)
            paste_c(base, im, x, top - 12)
        if k.get("say") and el > (dur if mv else 0):
            self.say(base, k["say"], x, top - (62 if self.s.get("label") else 24), el - (dur if mv else 0))

    def figure(self, base, x, y, dy, a, s, breathe, face, t):
        """(x, y) = the ground point between the feet."""
        R = int(330 * s)
        lay = Image.new("RGBA", (2 * R * SS, 2 * R * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        u = s * SS
        ox, foot = R * SS, (R + 250 * s) * SS
        leg, arm, tor, hr = 47 * u, 40 * u, 74 * u, 31 * u
        drop = max(math.cos(math.radians(a[4])) + math.cos(math.radians(a[5])),
                   math.cos(math.radians(a[6])) + math.cos(math.radians(a[7]))) * leg
        hip = (ox, foot - drop)
        lx, ly = _dir(180 - a[8], tor)
        neck = (hip[0] + lx, hip[1] + ly + breathe * u * 0.5)
        hx, hy = _dir(180 - a[8] * 1.4, hr * 1.02)
        head = (neck[0] + hx, neck[1] + hy)
        sh = (neck[0] + (hip[0] - neck[0]) * 0.12, neck[1] + (hip[1] - neck[1]) * 0.12)

        def limb(o, a1, a2, n):
            p1 = (o[0] + _dir(a1, n)[0], o[1] + _dir(a1, n)[1])
            return [o, p1, (p1[0] + _dir(a2, n)[0], p1[1] + _dir(a2, n)[1])]
        lines = [limb(hip, a[4], a[5], leg), limb(hip, a[6], a[7], leg), [hip, neck],
                 limb(sh, a[0], a[1], arm), limb(sh, a[2], a[3], arm)]
        for w, c in ((25 * u, INK), (14 * u, (*self.color, 255))):
            for ln in lines:
                d.line(ln, fill=c, width=int(w), joint="curve")
                for p in ln:
                    d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=c)
        e = 6 * u
        d.ellipse([head[0] - hr - e, head[1] - hr - e, head[0] + hr + e, head[1] + hr + e], fill=INK)
        d.ellipse([head[0] - hr, head[1] - hr, head[0] + hr, head[1] + hr], fill=(255, 250, 240, 255))
        self.face(d, head, hr, face, t)
        self.hat(d, head, hr)
        if dy > -20:
            shd = Image.new("RGBA", base.size, (0, 0, 0, 0))
            ImageDraw.Draw(shd).ellipse([x - 62 * s, y - 13 * s, x + 62 * s, y + 13 * s], fill=(0, 0, 0, 95))
            base.alpha_composite(shd)
        lay = lay.resize((2 * R, 2 * R), Image.LANCZOS)
        paste_c(base, lay, x, y + dy - 250 * s)

    @staticmethod
    def face(d, h, r, kind, t):
        blink = (t % 2.7) < 0.11 and kind != "shock"
        for sx in (-0.36, 0.36):
            ex, ey, q = h[0] + sx * r, h[1] - 0.08 * r, r * (0.24 if kind == "shock" else 0.15)
            if blink:
                d.line([ex - q, ey, ex + q, ey], fill=INK, width=int(r * 0.1))
            else:
                d.ellipse([ex - q, ey - q * 1.3, ex + q, ey + q * 1.3], fill=INK)
        m = [h[0] - 0.34 * r, h[1] + 0.18 * r, h[0] + 0.34 * r, h[1] + 0.66 * r]
        w = int(r * 0.12)
        if kind == "happy":
            d.chord(m, 0, 180, fill=INK)
        elif kind == "sad":
            d.arc([m[0], m[1] + 0.2 * r, m[2], m[3] + 0.2 * r], 180, 360, fill=INK, width=w)
        elif kind == "shock":
            d.ellipse([h[0] - 0.17 * r, h[1] + 0.32 * r, h[0] + 0.17 * r, h[1] + 0.76 * r], fill=INK)
        else:
            d.arc([m[0], m[1] - 0.1 * r, m[2], m[3] - 0.1 * r], 20, 160, fill=INK, width=w)

    def hat(self, d, h, r):
        kind = self.s.get("hat")
        w = int(r * 0.16)
        if kind == "salakot":
            tri = [(h[0] - 1.5 * r, h[1] - 0.42 * r), (h[0], h[1] - 1.75 * r), (h[0] + 1.5 * r, h[1] - 0.42 * r)]
            d.polygon(tri, fill=(226, 178, 98, 255))
            d.line(tri + [tri[0]], fill=INK, width=w, joint="curve")
        elif kind == "cap":
            d.chord([h[0] - 1.08 * r, h[1] - 1.2 * r, h[0] + 1.08 * r, h[1] + 0.5 * r], 180, 360, fill=(*self.color, 255), outline=INK, width=w)
            d.rounded_rectangle([h[0], h[1] - 0.48 * r, h[0] + 1.6 * r, h[1] - 0.24 * r], r * 0.12, fill=(*self.color, 255), outline=INK, width=w // 2)

    @staticmethod
    def burst(base, x, y, u, s):
        lay = Image.new("RGBA", base.size, (0, 0, 0, 0))
        d, r = ImageDraw.Draw(lay), (40 + 120 * u) * s
        al = int(255 * (1 - u))
        for rr, c in ((1.0, (255, 226, 40, al)), (0.55, (255, 255, 255, al))):
            d.polygon([(x + math.cos(i * math.pi / 9) * r * rr * (1 if i % 2 else 0.5),
                        y + math.sin(i * math.pi / 9) * r * rr * 0.6 * (1 if i % 2 else 0.5)) for i in range(18)], fill=c)
        base.alpha_composite(lay)

    @staticmethod
    def say(base, text, x, y, el):
        im = text_img(text, font(46), fill=INK, stroke=0, shadow=0)
        w, h = im.width + 44, im.height + 26
        b = Image.new("RGBA", (w + 8, h + 34), (0, 0, 0, 0))
        d = ImageDraw.Draw(b)
        d.polygon([(w / 2 - 18, h - 4), (w / 2 + 18, h - 4), (w / 2, h + 28)], fill=INK)
        d.rounded_rectangle([0, 0, w, h], 26, fill=(255, 255, 255, 255), outline=INK, width=6)
        d.polygon([(w / 2 - 11, h - 7), (w / 2 + 11, h - 7), (w / 2, h + 14)], fill=(255, 255, 255, 255))
        b.alpha_composite(im, ((w - im.width) // 2, (h - im.height) // 2))
        x = clamp(x, w / 2 + 20, W - w / 2 - 20)         # never off-screen
        paste_c(base, b, x, max(330, y - h / 2), ease_out_back(clamp(el / 0.16, 0, 1)) or 0.01)


HERE = os.path.dirname(os.path.abspath(__file__))


class Sticker:
    """An icon pinned to a map point (or the screen), popping in on its word."""

    def __init__(self, geo, s, idx):
        self.s = s
        self.i = geo.find(s["at"], idx)
        self.t0 = max(0.0, (geo.words[self.i]["t"] if self.i else 0.0) + s.get("shift", 0.0))
        self.t1 = geo.words[geo.find(s["until"], self.i + 1)]["t"] if s.get("until") else geo.scene_end(self.t0)
        if geo.outro_t is not None:
            self.t1 = min(self.t1, geo.outro_t)
        p = os.path.join(HERE, "assets", "icons", s["icon"] + ".png")
        if not os.path.exists(p):
            raise SystemExit(f"no icon {s['icon']!r} in assets/icons")
        n = s.get("size", 180)
        self.im = Image.open(p).convert("RGBA").resize((n, n), Image.LANCZOS)
        self.a = ("xy", *s["xy"]) if "xy" in s else ("ll", *merc(*s["pos"]))
        self.b = ("ll", *merc(*s["to"])) if s.get("to") else None

    def draw(self, base, t, cam):
        if not self.t0 <= t < self.t1:
            return
        if self.a[0] == "xy":
            x, y = self.a[1:]
        else:
            wx, wy = self.a[1:]
            if self.b:
                u = smoother(clamp((t - self.t0) / self.s.get("dur", 1.4), 0, 1))
                wx, wy = wx + (self.b[1] - wx) * u, wy + (self.b[2] - wy) * u
            cx, cy, z = cam
            wx += round((cx - wx) / 256.0) * 256.0
            x, y = W / 2 + (wx - cx) * 2 ** z, H / 2 + (wy - cy) * 2 ** z
        im = self.im.rotate(6 * math.sin(t * 7), Image.BICUBIC) if self.s.get("wiggle") else self.im
        pop = ease_out_back(clamp((t - self.t0) / 0.2, 0, 1)) * min(1.0, max(0.0, (self.t1 - t) / 0.12))
        if pop > 0.03:
            paste_c(base, im, x, y, pop)


_init, _over, _shake, _audio, _build = GR.Geo2.__init__, GR.Geo2.overlays, GR.Geo2.shake, GR.Geo2.audio, GR.Geo2.build_shapes


def init(self, path):
    _init(self, path)
    self.sticks = [Stick(self, s) for s in self.spec.get("stickmen", [])]
    self.stickers, i = [], 0
    for d in self.spec.get("stickers", []):      # in spoken order, like the map events
        self.stickers.append(Sticker(self, d, i))
        i = self.stickers[-1].i
    self.hits = sorted(t for s in self.sticks for t in s.landings())


def build_shapes(self):
    """Adds {"province": name}: served to the map engine as an extra 'mapunit'."""
    want = [d for d in self.spec["shapes"].values() if "province" in d]
    if want:
        ph = json.load(open(os.path.join(HERE, "data", "ph_provinces.geojson"), encoding="utf-8"))["features"]
        mu = json.load(open(os.path.join(GR.ROOT, "data", "mapunits10m.geojson"), encoding="utf-8"))
        names = {f["properties"]["name"] for f in ph}
        for d in want:
            if d["province"] not in names:
                raise SystemExit(f"no province {d['province']!r} (try: python ph.py {d['province'][:4]})")
            d["mapunit"] = "PH:" + d["province"]
            d.setdefault("min_area", 0.0005)
        mu["features"] += [{"properties": {"GEOUNIT": "PH:" + f["properties"]["name"]}, "geometry": f["geometry"]} for f in ph]
        self._mu = mu
    _build(self)


def overlays(self, base, t, cx, cy, z):
    _over(self, base, t, cx, cy, z)
    for s in self.stickers:
        s.draw(base, t, (cx, cy, z))
    for s in self.sticks:
        s.draw(base, t, (cx, cy, z))


def shake(self, t):
    x, y = _shake(self, t)
    for h in self.hits:
        if 0 <= t - h < 0.35:
            a = 13 * (1 - (t - h) / 0.35)
            x, y = x + math.sin((t - h) * 95) * a, y + math.cos((t - h) * 80) * a
    return x, y


def audio(self, path):
    """A landing sound on the same frame as each hit; the events list is restored afterwards."""
    keep = self.events
    self.events = keep + [{"t": h, "stamp": ""} for h in self.hits] \
        + [{"t": s.t0, "show": ""} for s in self.stickers]        # audio only: stamp + boom, pop
    try:
        return _audio(self, path)
    finally:
        self.events = keep


GR.Geo2.__init__, GR.Geo2.overlays, GR.Geo2.shake, GR.Geo2.audio = init, overlays, shake, audio
GR.Geo2.build_shapes = build_shapes
GR.__file__ = os.path.abspath(__file__)   # chunk workers must run this file, not the plain renderer

if __name__ == "__main__":
    GR.main()
