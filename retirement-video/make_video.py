#!/usr/bin/env python3
"""Generate a retirement tribute video (은퇴 헌정영상) from config.json.

Usage: python3 make_video.py [config.json] [output.mp4]
Missing photos are replaced by soft placeholder images.
If config "music" is empty, an original piano track is synthesized.
"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/nanum"
SERIF = os.path.join(FONT_DIR, "NanumMyeongjo.ttf")
SERIF_B = os.path.join(FONT_DIR, "NanumMyeongjoBold.ttf")
SANS = os.path.join(FONT_DIR, "NanumBarunGothic.ttf")

GOLD = (222, 190, 130)
CREAM = (246, 238, 222)
BG = (18, 16, 20)

_font_cache = {}
def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]

def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def fade(t, dur, fin=0.8, fout=0.8):
    """Opacity for an element visible for `dur` seconds, at local time t."""
    if t < 0 or t > dur:
        return 0.0
    a = 1.0
    if fin > 0:
        a = min(a, ease(t / fin))
    if fout > 0:
        a = min(a, ease((dur - t) / fout))
    return a

# ---------------------------------------------------------------- drawing
def draw_text(img, text, fnt, center, color, alpha, spacing=1.35, shadow=True, tracking=0):
    if alpha <= 0.01:
        return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    lines = text.split("\n")
    asc, desc = fnt.getmetrics()
    lh = int((asc + desc) * spacing)
    total = lh * len(lines)
    cx, cy = center
    y = cy - total / 2
    for line in lines:
        w = d.textlength(line, font=fnt) + tracking * max(0, len(line) - 1)
        x = cx - w / 2
        if tracking:
            for ch in line:
                if shadow:
                    d.text((x + 2, y + 3), ch, font=fnt, fill=(0, 0, 0, int(160 * alpha)))
                d.text((x, y), ch, font=fnt, fill=color + (int(255 * alpha),))
                x += d.textlength(ch, font=fnt) + tracking
        else:
            if shadow:
                d.text((x + 2, y + 3), line, font=fnt, fill=(0, 0, 0, int(160 * alpha)))
            d.text((x, y), line, font=fnt, fill=color + (int(255 * alpha),))
        y += lh
    if shadow:
        sh = layer.filter(ImageFilter.GaussianBlur(3))
        img.alpha_composite(sh)
    img.alpha_composite(layer)

def draw_line(img, cx, cy, half_w, color, alpha):
    if alpha <= 0.01 or half_w < 1:
        return
    d = ImageDraw.Draw(img)
    d.line([(cx - half_w, cy), (cx + half_w, cy)], fill=color + (int(255 * alpha),), width=2)

def vignette(w, h):
    y, x = np.ogrid[0:h, 0:w]
    nx = (x - w / 2) / (w / 2)
    ny = (y - h / 2) / (h / 2)
    r = np.sqrt(nx ** 2 * 0.8 + ny ** 2)
    v = np.clip((r - 0.55) / 0.75, 0, 1) ** 1.6
    a = (v * 200).astype(np.uint8)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.putalpha(Image.fromarray(a))
    return im

def make_background(w, h, seed=0):
    """Warm dark backdrop with soft bokeh."""
    rng = random.Random(seed)
    y = np.linspace(0, 1, h)[:, None]
    x = np.linspace(0, 1, w)[None, :]
    base = np.zeros((h, w, 3))
    c1 = np.array([28, 22, 30]); c2 = np.array([48, 34, 30])
    t = np.clip(0.6 * y + 0.4 * x, 0, 1)[..., None]
    base = c1 * (1 - t) + c2 * t
    img = Image.fromarray(base.astype(np.uint8)).convert("RGBA")
    bok = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(bok)
    for _ in range(40):
        r = rng.randint(20, 120)
        cx, cy = rng.randint(0, w), rng.randint(0, h)
        col = rng.choice([GOLD, (240, 200, 160), (200, 160, 120), (255, 225, 180)])
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col + (rng.randint(12, 40),))
    bok = bok.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(bok)
    return img

def placeholder_photo(idx, w=1600, h=1067):
    """A soft, warm abstract image standing in for a missing photo."""
    rng = random.Random(1000 + idx)
    palettes = [
        [(214, 170, 120), (120, 80, 70)], [(170, 190, 200), (70, 80, 100)],
        [(220, 190, 150), (140, 110, 90)], [(190, 160, 180), (90, 70, 90)],
        [(200, 200, 170), (100, 110, 80)],
    ]
    a, b = palettes[idx % len(palettes)]
    y = np.linspace(0, 1, h)[:, None, None]
    x = np.linspace(0, 1, w)[None, :, None]
    ang = rng.random()
    t = np.clip(ang * x + (1 - ang) * y, 0, 1)
    arr = np.array(a) * (1 - t) + np.array(b) * t
    img = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    bok = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(bok)
    for _ in range(26):
        r = rng.randint(30, 160)
        cx, cy = rng.randint(0, w), rng.randint(0, h)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 240, 215, rng.randint(25, 80)))
    bok = bok.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(bok)
    d = ImageDraw.Draw(img)
    f = font(SANS, 40)
    label = f"사진 {idx + 1:02d}"
    tw = d.textlength(label, font=f)
    d.text(((w - tw) / 2, h / 2 - 20), label, font=f, fill=(255, 255, 255, 110))
    return img.convert("RGB")

def load_photo(path, idx):
    full = os.path.join(HERE, path) if path and not os.path.isabs(path) else path
    if full and os.path.exists(full):
        im = Image.open(full)
        im = ImageOps.exif_transpose(im).convert("RGB")
        return im
    return placeholder_photo(idx)

class PhotoShot:
    """Pre-renders a photo card (blurred fill + framed photo) for Ken Burns motion."""
    def __init__(self, im, W, H, seed):
        self.W, self.H = W, H
        scale = 1.18
        cw, ch = int(W * scale), int(H * scale)
        # blurred background fill
        bg = ImageOps.fit(im, (cw // 4, ch // 4)).filter(ImageFilter.GaussianBlur(10))
        bg = bg.resize((cw, ch), Image.BILINEAR)
        bg = Image.blend(bg, Image.new("RGB", bg.size, (15, 12, 14)), 0.55)
        canvas = bg.convert("RGBA")
        # framed photo, fitted inside 80% height
        maxw, maxh = int(cw * 0.76), int(ch * 0.68)
        p = im.copy(); p.thumbnail((maxw, maxh), Image.LANCZOS)
        if p.width < maxw * 0.6 and p.height < maxh * 0.6:
            f = min(maxw / p.width, maxh / p.height) * 0.85
            p = p.resize((int(p.width * f), int(p.height * f)), Image.LANCZOS)
        border = 14
        framed = Image.new("RGBA", (p.width + 2 * border, p.height + 2 * border), (250, 246, 238, 255))
        framed.paste(p, (border, border))
        shadow = Image.new("RGBA", (framed.width + 80, framed.height + 80), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rectangle([40, 50, framed.width + 40, framed.height + 50], fill=(0, 0, 0, 170))
        shadow = shadow.filter(ImageFilter.GaussianBlur(22))
        px = (cw - framed.width) // 2
        py = (ch - framed.height) // 2 - int(ch * 0.03)
        canvas.alpha_composite(shadow, (px - 40, py - 40))
        canvas.alpha_composite(framed, (px, py))
        self.canvas = canvas
        rng = random.Random(seed)
        self.zoom_in = rng.random() < 0.5
        self.dx = rng.uniform(-0.04, 0.04)
        self.dy = rng.uniform(-0.03, 0.03)

    def frame(self, p):
        cw, ch = self.canvas.size
        z0, z1 = (1.0, 1.12) if self.zoom_in else (1.12, 1.0)
        z = z0 + (z1 - z0) * p
        vw, vh = cw / (1.18 * z / 1.0) , ch / (1.18 * z / 1.0)
        vw, vh = self.W * 1.18 / z, self.H * 1.18 / z
        cx = cw / 2 + self.dx * cw * (p - 0.5)
        cy = ch / 2 + self.dy * ch * (p - 0.5)
        box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
        return self.canvas.transform((self.W, self.H), Image.EXTENT, box, Image.BILINEAR)

# ---------------------------------------------------------------- scenes
class Scene:
    def __init__(self, dur):
        self.dur = dur
    def render(self, t):
        raise NotImplementedError

class IntroScene(Scene):
    def __init__(self, cfg, bg, W, H):
        super().__init__(14.0)
        self.cfg, self.bg, self.W, self.H = cfg, bg, W, H
    def render(self, t):
        img = self.bg.copy()
        W, H = self.W, self.H
        c = self.cfg
        years = f"{c['start_year']}  —  {c['end_year']}"
        draw_text(img, years, font(SERIF, 46), (W / 2, H * 0.34), GOLD, fade(t - 0.8, 12.4, 1.5, 1.2), tracking=6)
        draw_line(img, W / 2, H * 0.41, 260 * ease((t - 1.8) / 2.0), GOLD, fade(t - 1.8, 11.4, 1.0, 1.2))
        draw_text(img, f"{c['name']} {c['title']}", font(SERIF_B, 108), (W / 2, H * 0.52), CREAM, fade(t - 2.8, 10.4, 1.8, 1.2), tracking=8)
        draw_text(img, c["tagline"], font(SERIF, 44), (W / 2, H * 0.66), CREAM, fade(t - 5.0, 8.2, 1.8, 1.2))
        return img

class ChapterScene(Scene):
    def __init__(self, num, ch, bg, W, H):
        super().__init__(5.5)
        self.num, self.ch, self.bg, self.W, self.H = num, ch, bg, W, H
    def render(self, t):
        img = self.bg.copy()
        W, H = self.W, self.H
        a = fade(t, self.dur, 1.0, 1.0)
        draw_text(img, f"CHAPTER {self.num}", font(SANS, 30), (W / 2, H * 0.38), GOLD, a, tracking=10)
        draw_text(img, self.ch["title"], font(SERIF_B, 96), (W / 2, H * 0.5), CREAM, fade(t - 0.4, self.dur - 0.4, 1.2, 1.0), tracking=6)
        draw_line(img, W / 2, H * 0.585, 120 * ease((t - 0.8) / 1.5), GOLD, a)
        draw_text(img, self.ch.get("subtitle", ""), font(SERIF, 40), (W / 2, H * 0.65), CREAM, fade(t - 1.0, self.dur - 1.0, 1.2, 1.0))
        return img

class PhotoScene(Scene):
    def __init__(self, shot, caption, W, H):
        super().__init__(6.5)
        self.shot, self.caption, self.W, self.H = shot, caption, W, H
    def render(self, t):
        img = self.shot.frame(t / self.dur)
        if self.caption:
            a = fade(t - 1.0, self.dur - 1.6, 1.0, 0.8)
            draw_text(img, self.caption, font(SERIF, 44), (self.W / 2, self.H * 0.915), CREAM, a)
        return img

class MessagesTitle(Scene):
    def __init__(self, bg, W, H):
        super().__init__(5.5)
        self.bg, self.W, self.H = bg, W, H
    def render(self, t):
        img = self.bg.copy()
        W, H = self.W, self.H
        draw_text(img, "MESSAGES", font(SANS, 30), (W / 2, H * 0.4), GOLD, fade(t, self.dur, 1.0, 1.0), tracking=10)
        draw_text(img, "마음을 담아 전합니다", font(SERIF_B, 84), (W / 2, H * 0.52), CREAM, fade(t - 0.4, self.dur - 0.4, 1.2, 1.0), tracking=4)
        return img

class MessageScene(Scene):
    def __init__(self, msg, bg, W, H):
        super().__init__(8.0)
        self.msg, self.bg, self.W, self.H = msg, bg, W, H
    def render(self, t):
        img = self.bg.copy()
        W, H = self.W, self.H
        a = fade(t, self.dur, 1.0, 1.0)
        draw_text(img, "“", font(SERIF_B, 160), (W / 2, H * 0.27), GOLD, a * 0.8, shadow=False)
        draw_text(img, self.msg["text"], font(SERIF, 56), (W / 2, H * 0.5), CREAM, fade(t - 0.3, self.dur - 0.3, 1.2, 1.0), spacing=1.6)
        draw_line(img, W / 2, H * 0.68, 40, GOLD, fade(t - 1.2, self.dur - 1.2, 1.0, 1.0))
        draw_text(img, self.msg["from"], font(SANS, 36), (W / 2, H * 0.74), GOLD, fade(t - 1.2, self.dur - 1.2, 1.0, 1.0), tracking=3)
        return img

class StatsScene(Scene):
    def __init__(self, stats, bg, W, H):
        super().__init__(10.0)
        self.stats, self.bg, self.W, self.H = stats, bg, W, H
    def render(self, t):
        img = self.bg.copy()
        W, H = self.W, self.H
        n = len(self.stats)
        for i, s in enumerate(self.stats):
            cx = W * (i + 1) / (n + 1)
            st = t - 0.8 - i * 1.2
            a = fade(st, self.dur - 0.8 - i * 1.2, 1.2, 1.0)
            draw_text(img, s["value"], font(SERIF_B, 130), (cx, H * 0.46), CREAM, a)
            draw_text(img, s["label"], font(SANS, 40), (cx, H * 0.61), GOLD, a, tracking=6)
        return img

class ClosingScene(Scene):
    def __init__(self, cfg, bg, W, H):
        super().__init__(20.0)
        self.cfg, self.bg, self.W, self.H = cfg, bg, W, H
    def render(self, t):
        img = self.bg.copy()
        W, H = self.W, self.H
        c = self.cfg
        lines = c["closing"]
        # phase 1: closing lines; phase 2: name + sign-off
        for i, line in enumerate(lines):
            y = H * (0.44 + 0.1 * i)
            draw_text(img, line, font(SERIF_B if i == 0 else SERIF, 64 if i == 0 else 48), (W / 2, y), CREAM,
                      fade(t - 0.5 - i * 1.8, 8.5 - i * 1.8, 1.6, 1.4))
        t2 = t - 10.0
        draw_text(img, f"{c['name']} {c['title']}", font(SERIF_B, 92), (W / 2, H * 0.44), CREAM, fade(t2, 9.5, 1.8, 2.5), tracking=8)
        draw_line(img, W / 2, H * 0.53, 180 * ease((t2 - 0.8) / 2), GOLD, fade(t2 - 0.8, 8.7, 1.0, 2.5))
        draw_text(img, f"{c['start_year']} — {c['end_year']}", font(SERIF, 40), (W / 2, H * 0.59), GOLD, fade(t2 - 1.0, 8.5, 1.6, 2.5), tracking=4)
        draw_text(img, f"— {c['signoff']} —", font(SANS, 34), (W / 2, H * 0.7), CREAM, fade(t2 - 2.5, 7.0, 1.6, 2.5), tracking=3)
        return img

# ---------------------------------------------------------------- music
def synth_music(duration, sr=44100, path="music.wav"):
    """Original gentle piano + pad piece (royalty-free since it is generated here)."""
    rng = np.random.default_rng(7)
    bpm = 66
    beat = 60 / bpm
    n = int((duration + 4) * sr)
    out = np.zeros(n)

    def note_freq(m):
        return 440.0 * 2 ** ((m - 69) / 12)

    def piano(m, dur, vel):
        L = int(dur * sr)
        t = np.arange(L) / sr
        f = note_freq(m)
        sig = np.zeros(L)
        for k, amp in enumerate([1.0, 0.45, 0.22, 0.12, 0.06], start=1):
            sig += amp * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k)) * np.exp(-t * (1.6 + 0.9 * k))
        attack = np.clip(t / 0.006, 0, 1)
        return sig * attack * vel

    def pad(ms, dur, vel):
        L = int(dur * sr)
        t = np.arange(L) / sr
        sig = np.zeros(L)
        for m in ms:
            f = note_freq(m)
            for det in (-0.12, 0.12):
                sig += np.sin(2 * np.pi * f * (1 + det / 100) * t)
        env = np.minimum(np.clip(t / 1.5, 0, 1), np.clip((dur - t) / 1.5, 0, 1))
        return sig * env * vel / (len(ms) * 2)

    def add(sig, start):
        i = int(start * sr)
        j = min(n, i + len(sig))
        if i < n:
            out[i:j] += sig[: j - i]

    # I–V–vi–IV–ii–V–I…  (key of C), MIDI root notes
    prog = [
        (48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69]),
        (50, [62, 65, 69]), (43, [59, 62, 67]), (48, [60, 64, 67]), (41, [60, 65, 69]),
        (45, [60, 64, 69]), (40, [59, 64, 67]), (41, [60, 65, 69]), (43, [59, 62, 67]),
    ]
    melody_pool = {  # scale tones above each chord
        0: [72, 76, 79], 1: [71, 74, 79], 2: [72, 76, 81], 3: [72, 77, 81],
    }
    bar = beat * 4
    bars = int(duration / bar) + 2
    for b in range(bars):
        start = b * bar
        root, chord = prog[b % len(prog)]
        section = (b // 8)
        add(pad([root + 12] + chord, bar + 1.5, 0.05), start)
        add(piano(root, bar * 1.2, 0.30), start)
        # arpeggio in eighths
        arp = chord + [chord[1] + 12, chord[2], chord[1]] + [chord[0] + 12, chord[2]]
        for i, m in enumerate(arp[:8]):
            add(piano(m, 2.5, 0.11 + 0.02 * (i == 0)), start + i * beat / 2)
        # simple melody after the intro
        if b >= 4 and (b < bars - 3):
            pool = [p for p in sorted(set(chord + [c + 12 for c in chord])) if 64 <= p <= 84]
            rhythm = [0, 1.5, 2, 3] if section % 2 else [0, 2, 3]
            for r in rhythm:
                m = rng.choice(pool)
                add(piano(int(m), 3.0, 0.16), start + r * beat + rng.uniform(-0.01, 0.01))

    # simple stereo reverb via feedback delays
    def reverb(x, delays, decay):
        y = x.copy()
        for d in delays:
            ds = int(d * sr)
            buf = np.zeros_like(x)
            buf[ds:] = x[:-ds] * decay
            for _ in range(3):
                buf[ds:] += buf[:-ds] * decay * 0.6
            y += buf * 0.35
        return y
    left = reverb(out, [0.031, 0.067, 0.113], 0.45)
    right = reverb(out, [0.037, 0.073, 0.127], 0.45)
    st = np.stack([left, right], axis=1)[: int(duration * sr)]
    # fades
    L = len(st)
    fin, fout = int(2.5 * sr), int(6 * sr)
    st[:fin] *= np.linspace(0, 1, fin)[:, None]
    st[-fout:] *= np.linspace(1, 0, fout)[:, None] ** 1.5
    st /= np.max(np.abs(st)) + 1e-9
    st *= 0.8
    data = (st * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(data.tobytes())
    return path

# ---------------------------------------------------------------- main
def build_scenes(cfg, W, H):
    bg = make_background(W, H, seed=1)
    vig = vignette(W, H)
    bg.alpha_composite(vig)
    scenes = [IntroScene(cfg, bg, W, H)]
    idx = 0
    for ci, ch in enumerate(cfg["chapters"], start=1):
        scenes.append(ChapterScene(ci, ch, bg, W, H))
        for ph in ch["photos"]:
            shot = PhotoShot(load_photo(ph.get("file"), idx), W, H, seed=idx)
            scenes.append(PhotoScene(shot, ph.get("caption", ""), W, H))
            idx += 1
    if cfg.get("messages"):
        scenes.append(MessagesTitle(bg, W, H))
        for m in cfg["messages"]:
            scenes.append(MessageScene(m, bg, W, H))
    if cfg.get("stats"):
        scenes.append(StatsScene(cfg["stats"], bg, W, H))
    scenes.append(ClosingScene(cfg, bg, W, H))
    return scenes, vig

def main():
    cfg_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "config.json")
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "retirement_tribute.mp4")
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    W, H, fps = cfg.get("width", 1920), cfg.get("height", 1080), cfg.get("fps", 24)
    scenes, vig = build_scenes(cfg, W, H)
    XF = 1.0  # crossfade seconds between scenes
    starts, t = [], 0.0
    for s in scenes:
        starts.append(t)
        t += s.dur - XF
    total = t + XF
    print(f"{len(scenes)} scenes, {total:.1f}s ({int(total // 60)}:{int(total % 60):02d})")

    music = cfg.get("music") or ""
    if music and not os.path.isabs(music):
        music = os.path.join(HERE, music)
    if not (music and os.path.exists(music)):
        music = synth_music(total, path=os.path.join(HERE, "music.wav"))

    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
           "-i", music,
           "-map", "0:v", "-map", "1:a",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k",
           "-af", f"afade=t=out:st={max(0, total - 5):.2f}:d=5",
           "-shortest", "-movflags", "+faststart", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    nframes = int(total * fps)
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for fi in range(nframes):
        tt = fi / fps
        frame = None
        for s, st in zip(scenes, starts):
            lt = tt - st
            if 0 <= lt < s.dur:
                im = s.render(lt).convert("RGBA")
                a = min(1.0, lt / XF) if st > 0 else 1.0
                if frame is None:
                    frame = im
                else:
                    frame = Image.blend(frame, im, a)
        if frame is None:
            frame = black
        # global fade from/to black
        g = min(1.0, tt / 1.5, (total - tt) / 2.5)
        if g < 1:
            frame = Image.blend(black, frame, max(0.0, g))
        proc.stdin.write(frame.convert("RGB").tobytes())
        if fi % (fps * 10) == 0:
            print(f"  {tt:6.1f}s / {total:.1f}s", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done:", out_path)

if __name__ == "__main__":
    main()
