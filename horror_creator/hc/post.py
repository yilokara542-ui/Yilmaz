"""Nachgang (numpy/OpenCV, kein neues Rendern): Tiefennebel mit Schwaden, Himmel mit Papierstruktur, sanftes Leuchten,
Farbgebung nach Bild 3, Schwebstaub, Kamerafahrt durch Ausschnitt.  Look-Änderungen kosten so Sekunden statt Stunden."""
import os

import cv2
import numpy as np

TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "craft")
FAR = 100.0                       # Mist-Pass: 0..100 m
SKY_BG = np.array((.225, .245, .30), np.float32) * 1.15
LOOK = dict(fog_start=6.0, fog=.030, fog_max=.93, fog_lo=(.080, .092, .112), fog_hi=(.112, .127, .156), wisp=.55,
            sky_top=(.082, .088, .112), sky_hor=(.140, .146, .170), glow=.10, warm=.16, expo=2.0, sat=.96, lift=(.0125, .0120, .0130), vig=.22, dust=60, grain=.0045)


def _noise(n, beta, seed):
    r = np.random.default_rng(seed)
    f = np.fft.fft2(r.standard_normal((n, n)))
    k = np.hypot(*np.meshgrid(np.fft.fftfreq(n) * n, np.fft.fftfreq(n) * n)); k[0, 0] = 1
    a = np.fft.ifft2(f * k ** -beta).real
    a = (a - np.percentile(a, 1)) / (np.percentile(a, 99) - np.percentile(a, 1))
    return np.clip(a, 0, 1).astype(np.float32)


def tonemap(x):
    """weiche Filmkurve: matte Lichter, offene Schatten"""
    x = np.maximum(x, 0)
    y = x * (2.51 * x * .6 + .03) / (x * (2.43 * x * .6 + .59) + .14)
    return np.clip(y, 0, 1)


class Post:
    def __init__(self, w, h, look=None, seed=3):
        self.w, self.h, self.L = w, h, {**LOOK, **(look or {})}
        self.n1, self.n2 = _noise(512, 1.9, seed), _noise(512, 1.5, seed + 1)
        st = cv2.imread(os.path.join(TEX, "stone.png"))[:, :, 2].astype(np.float32) / 255
        self.paper = cv2.resize(st, (900, 900)); self.paper = np.tile(self.paper, (h // 900 + 1, w // 900 + 2))[:h, :w] - self.paper.mean()
        r = np.random.default_rng(seed)
        self.dust = r.uniform(0, 1, (self.L["dust"], 5))
        yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
        L = self.L
        a = np.clip(yy / .62, 0, 1)
        self.sky = np.asarray(L["sky_top"], np.float32) * (1 - a[..., None]) + np.asarray(L["sky_hor"], np.float32) * a[..., None]
        self.fogc = np.asarray(L["fog_hi"], np.float32) * (1 - a[..., None] * .55) + np.asarray(L["fog_lo"], np.float32) * (a[..., None] * .55)
        ox, oy = np.meshgrid(np.linspace(-1, 1, w, dtype=np.float32), np.linspace(-1, 1, h, dtype=np.float32))
        self.vig = 1 - L["vig"] * np.clip(ox ** 2 * .8 + oy ** 2 * .7 - .25, 0, 1.2)
        self.rng = r

    def _wisp(self, t, d):
        """zwei Nebelschichten, die unterschiedlich schnell ziehen"""
        def lay(n, sc, vx, vy):
            M = np.float32([[sc, 0, 0], [0, sc * 1.9, 0]])
            big = cv2.resize(np.roll(n, (int(vy * t), int(vx * t)), (0, 1)), None, fx=1, fy=1)
            return cv2.warpAffine(big, M, (self.w // 4, self.h // 4), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        a = lay(self.n1, .85, 9, 1.5) * .6 + lay(self.n2, .5, -15, 2.5) * .4
        return cv2.resize(a, (self.w, self.h), interpolation=cv2.INTER_LINEAR) - .5

    def _hof(self, lampen, d, t):
        """Lichthof und Strahlen einer Lampe im Nebel; Vordergrund verdeckt ihn"""
        w, h = self.w // 4, self.h // 4; o = np.zeros((h, w, 3), np.float32); D = cv2.resize(d, (w, h), interpolation=cv2.INTER_AREA); gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        for x, y, z, c, k in lampen:
            if z < .3 or not -.4 < x < 1.4 or not -.4 < y < 1.4:
                continue
            dx, dy = gx - x * w, gy - (1 - y) * h; r = np.hypot(dx, dy) * z / h; a = np.arctan2(dy, dx)
            st = 1 + .35 * np.sin(a * 6 + .7) * np.sin(a * 11 + t * .5) * np.clip(r * 4, 0, 1)
            v = (.055 * np.exp(-r * 7.5) + .020 * np.exp(-r * 2.2) + .0045 * np.exp(-r * .8)) * st * np.clip((D - z + 1.2) / 2.4, .12, 1)
            o += v[..., None] * np.asarray(c, np.float32) * k * min(1, 9 / z) * 1.6
        return cv2.resize(o, (self.w, self.h), interpolation=cv2.INTER_LINEAR)

    def frame(self, rgb, mist, t, lampen=None):
        """rgb linear (h, w, 3), mist 0..1 -> Bild 0..1 (sRGB-Werte), gleiche Größe"""
        L = self.L
        skym = np.clip((mist - .90) / .09, 0, 1)[..., None]
        d = mist * FAR
        # Leuchten zuerst (aus dem Rohbild), damit es auch im Nebel steht
        small = cv2.resize(rgb, (self.w // 4, self.h // 4), interpolation=cv2.INTER_AREA)
        lu = small.max(-1, keepdims=True)                                      # Leuchtfarbe: Bernstein, nicht Rot
        br = np.maximum(lu - .5, 0) * np.where(small[..., :1] > small[..., 2:] * 1.4, np.array((1, .56, .24), np.float32), np.array((.9, .92, 1), np.float32)) * (1 - cv2.resize(skym[..., 0], (self.w // 4, self.h // 4))[..., None])
        br = np.minimum(br, 3)
        g = cv2.GaussianBlur(br, (0, 0), 7) * .8 + cv2.GaussianBlur(br, (0, 0), 30) * 1.3
        g = cv2.resize(g, (self.w, self.h), interpolation=cv2.INTER_LINEAR)
        f = 1 - np.exp(-np.maximum(0, d - L["fog_start"]) * L["fog"])
        w = self._wisp(t, d)
        f = np.clip(f * (1 + L["wisp"] * w) + np.clip(d / 14, 0, 1) * L["wisp"] * .10 * np.maximum(w, 0), 0, L["fog_max"])[..., None]
        fogc = self.fogc * (1 + .22 * w[..., None]) + g * L["warm"] * 2.2
        body = rgb * (1 - f) + fogc * f
        sky = self.sky * (1 + .42 * w[..., None] + .10 * self.paper[..., None]) + np.maximum(0, rgb - SKY_BG) * np.array((.64, .60, .66), np.float32)
        out = body * (1 - skym) + sky * skym + g * L["glow"]
        if lampen:
            out = out + self._hof(lampen, d, t) * (1 + .7 * w[..., None])
        out *= L["expo"] * self.vig[..., None]
        out = tonemap(out + np.asarray(L["lift"], np.float32))
        out = out + .16 * out * (1 - out) * (2 * out - .55)                    # etwas Kontrast, Schatten bleiben offen
        lum = out @ np.array((.2126, .7152, .0722), np.float32)
        out = lum[..., None] + (out - lum[..., None]) * L["sat"]
        sh = np.clip(1 - lum * 2.4, 0, 1)[..., None]
        out = out + sh * np.array((.006, .003, .004), np.float32)          # Schatten leicht ins Pflaumige
        out = out ** (1 / 2.2) if False else np.where(out <= .0031308, out * 12.92, 1.055 * np.maximum(out, 1e-6) ** (1 / 2.4) - .055)
        out *= 1 + .035 * self.paper[..., None]
        return np.clip(out, 0, 1).astype(np.float32)

    def finish(self, img, t, crop=None, out=(1080, 1920)):
        """Kamerafahrt (crop = Mitte x, Mitte y, Breite in Pixeln der Vorlage), Schwebstaub, feines Korn"""
        W, H = out
        if crop:
            cx, cy, cw = crop
            s = W / cw
            M = np.float32([[s, 0, W / 2 - cx * s], [0, s, H / 2 - cy * s]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if s < .8 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        elif img.shape[1] != W:
            img = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
        lay = np.zeros((H // 2, W // 2), np.float32)
        for x, y, z, a, b in self.dust:                    # Flocken/Staub in drei Tiefen
            sp = .3 + z
            px = ((x + t * .012 * sp + .015 * np.sin(t * .9 + a * 6)) % 1.06 - .03) * W / 2
            py = ((y + t * .018 * sp * (1 if b > .4 else -.5)) % 1.06 - .03) * H / 2
            cv2.circle(lay, (int(px * 8), int(py * 8)), int((.7 + 2.0 * z ** 3) * 8), float((.10 + .22 * a) * (1 - .5 * z)), -1, cv2.LINE_AA, 3)
        lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), 1.1), (W, H))
        img = img + lay[..., None] * np.array((.85, .82, .76), np.float32) * .55
        g = self.rng.standard_normal((H // 2, W // 2)).astype(np.float32)
        img = img + cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * self.L["grain"]
        return (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
