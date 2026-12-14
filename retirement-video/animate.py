#!/usr/bin/env python3
"""Animated webtoon tribute: 신용남 교수님.

Turns the illustrations in scenes/ into an animated film: camera moves, particle
effects (snow, petals, confetti, sparkles, stars), light glows, typewriter captions,
title/end cards and an original synthesized piano soundtrack.

Usage:
  python3 animate.py                 # final 1920x1080 @24fps -> tribute_animated.mp4
  python3 animate.py --preview       # quick 960x540 @12fps -> tribute_preview.mp4
  python3 animate.py --stills T1 T2  # save still frames at given seconds (for checking)
"""
import math, os, random, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from make_video import synth_music, font, ease, fade, draw_text, SERIF, SERIF_B, SANS, GOLD, CREAM

HERE = os.path.dirname(os.path.abspath(__file__))
SC = lambda n: os.path.join(HERE, "scenes", n + ".png")

NAME = "신용남 교수님"
YEARS = "1990 — 2026"
SIGNOFF = "사랑하는 아버지께 · 가족 일동"

# camera: (zoom_start, zoom_end, (cx0, cy0), (cx1, cy1)) — zoom 1.0 = full image, centers in 0..1
SCENES = [
    dict(img="s00_opening", dur=20, cam=(1.0, 1.25, (0.5, 0.5), (0.3, 0.72)), fx=["stars"], title=True),
    dict(img="s01_family", dur=17, cam=(1.0, 1.18, (0.5, 0.5), (0.55, 0.45)), fx=["glow:0.65,0.05", "dust"],
         tag="1990", cap="지켜야 할 다섯 식구가 있었습니다"),
    dict(img="s02_ewha", dur=17, cam=(1.15, 1.08, (0.38, 0.5), (0.6, 0.45)), fx=["snow"],
         tag="1990 — 2001 · 이대역", cap="이대역 앞, 작은 옷 가게에서 시작했습니다"),
    dict(img="s03_dongdaemun", dur=17, cam=(1.0, 1.2, (0.5, 0.5), (0.4, 0.45)), fx=["neon", "dust"],
         tag="동대문", cap="밤을 새워 동대문 시장의 길을 익혔습니다"),
    dict(img="s04_dongta", dur=17, cam=(1.0, 1.2, (0.5, 0.5), (0.68, 0.45)), fx=["confetti"],
         tag="2001 — 2004 · dongta.com", cap="동타닷컴, 땀으로 일군 의미 있는 결실"),
    dict(img="s05_airport", dur=20, cam=(1.3, 1.0, (0.72, 0.55), (0.5, 0.5)), fx=["flare", "dust"],
         cap="더 넓은 세상을 위해,\n눈물로 가족을 떠나보냈습니다"),
    dict(img="s06_alone", dur=17, cam=(1.0, 1.22, (0.5, 0.5), (0.55, 0.62)), fx=["glow:0.6,0.65", "dust"],
         cap="그리움을 견디며, 묵묵히 홀로 버틴 시간"),
    dict(img="s07_professor", dur=17, cam=(1.12, 1.05, (0.35, 0.5), (0.6, 0.45)), fx=["sparkle"],
         tag="2004 · 교수", cap="그리고, 강단에 서다"),
    dict(img="s08_wedding_daughter", dur=17, cam=(1.0, 1.25, (0.5, 0.5), (0.5, 0.35)), fx=["petals", "sparkle"],
         cap="사랑하는 딸을 축복 속에 보내고"),
    dict(img="s09_wedding_son", dur=17, cam=(1.05, 1.2, (0.5, 0.5), (0.35, 0.35)), fx=["petals"],
         cap="아들의 새 출발도 함께 축복했습니다"),
    dict(img="s10_phd", dur=17, cam=(1.0, 1.22, (0.5, 0.55), (0.5, 0.35)), fx=["holo", "sparkle_blue"],
         tag="2023 · 박사", cap="AI 패션 박사 학위를 받다"),
    dict(img="s11_last_lecture", dur=22, cam=(1.0, 1.2, (0.5, 0.5), (0.55, 0.38)), fx=["confetti", "petals"],
         tag="2026. 12. 14", cap="마지막 강의,\n학생들과 동료들, 그리고 가족의 박수 속에서"),
    dict(img="s12_door", dur=20, cam=(1.0, 1.35, (0.45, 0.5), (0.72, 0.55)), fx=["rays:0.72,0.6", "gold"],
         cap="이제, 세 번째 문을 엽니다"),
    dict(img=None, dur=17, endcard=True),
]
XF = 1.2  # crossfade seconds


# ------------------------------------------------------------------ particles
class Particles:
    def __init__(self, kind, W, H, seed):
        self.kind, self.W, self.H = kind, W, H
        rng = np.random.default_rng(seed)
        n = {"snow": 140, "petals": 60, "confetti": 90, "dust": 50, "sparkle": 40, "sparkle_blue": 50,
             "stars": 120, "gold": 60}.get(kind, 0)
        self.n = n
        self.x0 = rng.random(n); self.y0 = rng.random(n)
        self.size = rng.random(n); self.phase = rng.random(n) * 6.28
        self.speed = 0.5 + rng.random(n)
        self.col = rng.integers(0, 6, n)

    def draw(self, layer, t, s):
        d = ImageDraw.Draw(layer)
        W, H, k = self.W, self.H, self.kind
        for i in range(self.n):
            sz, ph, sp = self.size[i], self.phase[i], self.speed[i]
            if k == "snow":
                r = (1.5 + 4.5 * sz ** 2) * s
                y = ((self.y0[i] + t * 0.05 * sp * (0.6 + sz)) % 1.1 - 0.05) * H
                x = (self.x0[i] * W + 25 * s * math.sin(t * 0.8 + ph)) % W
                d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(120 + 120 * sz)))
            elif k == "petals":
                r = (4 + 6 * sz) * s
                y = ((self.y0[i] + t * 0.035 * sp) % 1.1 - 0.05) * H
                x = (self.x0[i] * W + 60 * s * math.sin(t * 0.6 + ph)) % W
                rot = math.sin(t * 2 + ph)
                col = [(255, 190, 205), (255, 215, 225), (250, 170, 190)][self.col[i] % 3]
                d.ellipse([x - r, y - r * abs(rot) * 0.6 - 1, x + r, y + r * abs(rot) * 0.6 + 1], fill=col + (210,))
            elif k == "confetti":
                r = (4 + 5 * sz) * s
                y = ((self.y0[i] + t * 0.06 * sp) % 1.1 - 0.05) * H
                x = (self.x0[i] * W + 40 * s * math.sin(t * 1.3 + ph)) % W
                a = t * 4 * sp + ph
                col = [(255, 99, 132), (255, 205, 86), (75, 192, 192), (54, 162, 235), (153, 102, 255), (255, 159, 64)][self.col[i]]
                c, sn = math.cos(a) * r, math.sin(a) * r * 0.5
                d.polygon([(x - c, y - sn), (x + sn, y - c * 0.4), (x + c, y + sn), (x - sn, y + c * 0.4)], fill=col + (230,))
            elif k in ("dust", "sparkle", "sparkle_blue", "gold", "stars"):
                if k == "stars":
                    x, y = self.x0[i] * W, self.y0[i] * H * 0.5
                else:
                    x = (self.x0[i] * W + 30 * s * math.sin(t * 0.3 * sp + ph)) % W
                    y = ((self.y0[i] - t * 0.012 * sp) % 1.0) * H
                tw = 0.5 + 0.5 * math.sin(t * (1.5 + 2 * sp) + ph)
                col = {"dust": (255, 235, 200), "sparkle": (255, 250, 220), "sparkle_blue": (150, 220, 255),
                       "gold": (255, 215, 130), "stars": (255, 255, 240)}[k]
                r = (1 + 2.5 * sz) * s
                a = int((60 if k == "dust" else 200) * tw)
                d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
                if k != "dust" and sz > 0.6:
                    L = r * 4 * tw
                    d.line([(x - L, y), (x + L, y)], fill=col + (a,), width=max(1, int(s)))
                    d.line([(x, y - L), (x, y + L)], fill=col + (a,), width=max(1, int(s)))


def radial(W, H, cx, cy, radius, color):
    y, x = np.ogrid[0:H, 0:W]
    dist = np.sqrt((x - cx * W) ** 2 + (y - cy * H) ** 2) / (radius * W)
    a = np.clip(1 - dist, 0, 1) ** 2
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., :3] = color
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def rays(W, H, cx, cy, color):
    y, x = np.mgrid[0:H, 0:W]
    ang = np.arctan2(y - cy * H, x - cx * W)
    dist = np.sqrt((x - cx * W) ** 2 + (y - cy * H) ** 2) / W
    beams = (0.5 + 0.5 * np.cos(ang * 14)) ** 6
    a = np.clip(beams * np.clip(1 - dist * 1.4, 0, 1) * 0.6 + np.clip(1 - dist * 5, 0, 1) ** 2, 0, 1)
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., :3] = color
    arr[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


# ------------------------------------------------------------------ scene rendering
class SceneR:
    def __init__(self, spec, W, H, idx):
        self.spec, self.W, self.H, self.dur = spec, W, H, spec["dur"]
        self.s = W / 1920
        self.src = None
        if spec.get("img"):
            im = Image.open(SC(spec["img"])).convert("RGB")
            self.src = im.resize((int(W * 1.3), int(W * 1.3 * im.height / im.width)), Image.LANCZOS).convert("RGBA")
        self.parts, self.overlays = [], []
        for j, f in enumerate(spec.get("fx", [])):
            name, _, arg = f.partition(":")
            if name in ("glow", "rays"):
                cx, cy = map(float, arg.split(","))
                img = radial(W, H, cx, cy, 0.45, (255, 200, 120)) if name == "glow" else rays(W, H, cx, cy, (255, 225, 160))
                self.overlays.append((name, img))
            elif name == "neon":
                self.overlays.append(("neon", radial(W, H, 0.15, 0.2, 0.6, (255, 80, 140))))
            elif name == "holo":
                self.overlays.append(("holo", radial(W, H, 0.5, 0.45, 0.6, (90, 180, 255))))
            elif name == "flare":
                self.overlays.append(("flare", radial(W, H, 0.3, 0.25, 0.5, (255, 240, 220))))
            else:
                self.parts.append(Particles(name, W, H, seed=idx * 10 + j))
        self.bar = self._caption_bar()

    def _caption_bar(self):
        W, H = self.W, self.H
        h = int(H * 0.32)
        a = (np.linspace(0, 1, h) ** 1.5 * 190).astype(np.uint8)
        arr = np.zeros((h, W, 4), np.uint8)
        arr[..., 3] = a[:, None]
        return Image.fromarray(arr, "RGBA")

    def camera(self, t):
        z0, z1, (x0, y0), (x1, y1) = self.spec["cam"]
        p = ease(t / self.dur) * 0.85 + (t / self.dur) * 0.15
        z = z0 + (z1 - z0) * p
        cx, cy = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
        sw, sh = self.src.size
        vw = sw / z / 1.0
        vh = vw * self.H / self.W
        if vh > sh:
            vh = sh; vw = vh * self.W / self.H
        cxp = min(max(cx * sw, vw / 2), sw - vw / 2)
        cyp = min(max(cy * sh, vh / 2), sh - vh / 2)
        box = (cxp - vw / 2, cyp - vh / 2, cxp + vw / 2, cyp + vh / 2)
        return self.src.transform((self.W, self.H), Image.EXTENT, box, Image.BICUBIC)

    def render(self, t):
        W, H, s, sp = self.W, self.H, self.s, self.spec
        if sp.get("endcard"):
            return self.endcard(t)
        img = self.camera(t)
        for name, ov in self.overlays:
            if name == "glow":
                a = 0.35 + 0.1 * math.sin(t * 2.2) + 0.05 * math.sin(t * 7.1)
            elif name == "neon":
                a = 0.18 + 0.12 * (0.5 + 0.5 * math.sin(t * 3.0))
            elif name == "holo":
                a = 0.15 + 0.15 * (0.5 + 0.5 * math.sin(t * 1.7))
            elif name == "flare":
                a = 0.25 + 0.1 * math.sin(t * 0.8)
            else:  # rays
                a = min(1.0, 0.3 + t / self.dur) * (0.75 + 0.15 * math.sin(t * 1.3))
            o = ov.copy()
            o.putalpha(o.getchannel("A").point(lambda v, a=a: int(v * a)))
            img = Image.alpha_composite(img, o)
        if self.parts:
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            for p in self.parts:
                p.draw(layer, t, s)
            img.alpha_composite(layer)
        if sp.get("title"):
            self.title(img, t)
        if sp.get("cap"):
            self.caption(img, t)
        return img

    def caption(self, img, t):
        W, H, s, sp = self.W, self.H, self.s, self.spec
        a = fade(t - 1.0, self.dur - 1.0 - XF * 0.5, 1.0, 1.2)
        if a <= 0:
            return
        bar = self.bar.copy()
        bar.putalpha(bar.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(bar, (0, H - bar.height))
        if sp.get("tag"):
            ta = fade(t - 0.8, self.dur - 0.8 - XF * 0.5, 1.0, 1.2)
            d = ImageDraw.Draw(img)
            f = font(SANS, int(36 * s))
            x, y = int(70 * s), int(60 * s)
            d.line([(x, y + 48 * s), (x + 60 * s, y + 48 * s)], fill=GOLD + (int(255 * ta),), width=max(1, int(2 * s)))
            draw_text(img, sp["tag"], f, (x + d.textlength(sp["tag"], font=f) / 2, y + 18 * s), GOLD, ta, tracking=int(2 * s))
        # typewriter reveal
        full = sp["cap"]
        n = int(len(full) * min(1.0, max(0.0, (t - 1.4) / max(1.5, len(full) * 0.07))))
        shown = full[:n]
        lines_full = full.split("\n")
        if not shown:
            return
        # keep layout stable: render each full line position, reveal progressively
        f = font(SERIF_B, int(54 * s))
        lh = int(54 * s * 1.5)
        base_y = H * 0.84 - (len(lines_full) - 1) * lh / 2
        consumed = 0
        layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        for li, line in enumerate(lines_full):
            part = shown[consumed:consumed + len(line)]
            consumed += len(line) + 1
            if not part:
                break
            w = d.textlength(line, font=f)
            x = W / 2 - w / 2
            y = base_y + li * lh - 54 * s * 0.6
            d.text((x + 2 * s, y + 3 * s), part, font=f, fill=(0, 0, 0, int(170 * a)))
            d.text((x, y), part, font=f, fill=(255, 255, 255, int(255 * a)))
        img.alpha_composite(layer)

    def title(self, img, t):
        W, H, s = self.W, self.H, self.s
        draw_text(img, "한 남자의 이야기", font(SERIF, int(46 * s)), (W / 2, H * 0.36), CREAM, fade(t - 1.5, 7.5, 1.5, 1.2), tracking=int(6 * s))
        draw_text(img, NAME, font(SERIF_B, int(110 * s)), (W / 2, H * 0.42), (255, 255, 255), fade(t - 9.0, 10.5, 2.0, 1.5), tracking=int(10 * s))
        draw_text(img, YEARS, font(SERIF, int(40 * s)), (W / 2, H * 0.54), GOLD, fade(t - 10.5, 9.0, 1.5, 1.5), tracking=int(6 * s))

    def endcard(self, t):
        W, H, s = self.W, self.H, self.s
        if not hasattr(self, "_bg"):
            bg = Image.open(SC("s12_door")).convert("RGB").resize((W, H), Image.LANCZOS)
            bg = bg.filter(ImageFilter.GaussianBlur(18 * s))
            self._bg = Image.blend(bg, Image.new("RGB", (W, H), (20, 14, 10)), 0.55).convert("RGBA")
            self._gold = Particles("gold", W, H, 999)
        img = self._bg.copy()
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); self._gold.draw(layer, t, s); img.alpha_composite(layer)
        draw_text(img, NAME, font(SERIF_B, int(104 * s)), (W / 2, H * 0.36), (255, 255, 255), fade(t - 0.8, 16, 1.8, 2.5), tracking=int(10 * s))
        d = ImageDraw.Draw(img)
        lw = 200 * s * ease((t - 2) / 2)
        if lw > 1:
            d.line([(W / 2 - lw, H * 0.45), (W / 2 + lw, H * 0.45)], fill=GOLD + (int(255 * fade(t - 2, 14, 1, 2.5)),), width=max(1, int(2 * s)))
        draw_text(img, YEARS, font(SERIF, int(40 * s)), (W / 2, H * 0.5), GOLD, fade(t - 2.2, 14, 1.5, 2.5), tracking=int(6 * s))
        draw_text(img, "그동안 정말 수고 많으셨습니다", font(SERIF_B, int(56 * s)), (W / 2, H * 0.62), CREAM, fade(t - 4, 12.5, 1.8, 2.5))
        draw_text(img, "당신의 제3막을 진심으로 응원합니다", font(SERIF, int(44 * s)), (W / 2, H * 0.7), CREAM, fade(t - 6, 10.5, 1.8, 2.5))
        draw_text(img, SIGNOFF, font(SANS, int(32 * s)), (W / 2, H * 0.83), GOLD, fade(t - 8.5, 8, 1.8, 2.5), tracking=int(3 * s))
        return img


# ------------------------------------------------------------------ timeline / render
def timeline():
    starts, t = [], 0.0
    for sp in SCENES:
        starts.append(t)
        t += sp["dur"] - XF
    return starts, t + XF

_R = None
def _init(W, H):
    global _R
    _R = [SceneR(sp, W, H, i) for i, sp in enumerate(SCENES)]

def frame_at(tt, W, H, total, starts):
    frame = None
    for r, st in zip(_R, starts):
        lt = tt - st
        if 0 <= lt < r.dur:
            im = r.render(lt).convert("RGBA")
            if frame is None:
                frame = im
            else:
                frame = Image.blend(frame, im, min(1.0, lt / XF))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    if frame is None:
        return black
    g = min(1.0, tt / 2.0, (total - tt) / 3.0)
    if g < 1:
        frame = Image.blend(black, frame, max(0.0, g))
    return frame

def render_segment(args):
    seg, f0, f1, W, H, fps, total, starts, out = args
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        p.stdin.write(frame_at(fi / fps, W, H, total, starts).convert("RGB").tobytes())
        if (fi - f0) % (fps * 15) == 0:
            print(f"  seg{seg}: {fi / fps:6.1f}s", flush=True)
    p.stdin.close(); p.wait()
    return out

def main():
    args = sys.argv[1:]
    preview = "--preview" in args
    W, H, fps = (960, 540, 12) if preview else (1920, 1080, 24)
    starts, total = timeline()
    print(f"{len(SCENES)} scenes, {total:.1f}s ({int(total // 60)}:{int(total % 60):02d})")
    if "--stills" in args:
        _init(W, H)
        for ts in args[args.index("--stills") + 1:]:
            frame_at(float(ts), W, H, total, starts).convert("RGB").save(os.path.join(HERE, f"still_{ts}.jpg"), quality=88)
        return
    out = os.path.join(HERE, "tribute_preview.mp4" if preview else "tribute_animated.mp4")
    music = os.path.join(HERE, "music_tribute.wav")
    synth_music(total, path=music)
    nf = int(total * fps)
    workers = os.cpu_count() or 4
    tmp = tempfile.mkdtemp(dir=HERE, prefix="seg_")
    bounds = [nf * i // workers for i in range(workers + 1)]
    jobs = [(i, bounds[i], bounds[i + 1], W, H, fps, total, starts, os.path.join(tmp, f"seg{i}.mp4")) for i in range(workers)]
    with Pool(workers, initializer=_init, initargs=(W, H)) as pool:
        segs = pool.map(render_segment, jobs)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", music,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-af", f"afade=t=out:st={max(0, total - 6):.2f}:d=6", "-shortest", "-movflags", "+faststart", out], check=True)
    for s in segs: os.remove(s)
    os.remove(lst); os.rmdir(tmp)
    print("done:", out)

if __name__ == "__main__":
    main()
