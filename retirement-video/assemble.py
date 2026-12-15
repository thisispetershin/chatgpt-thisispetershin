"""Assemble the Higgsfield clips into the final tribute film.

1. Each hf/clips/Vxx.mp4 -> 1080p, 23.976 fps, motion on twos (anime_post).
2. Caption PNG per shot, overlaid with fade in/out.
3. Fade from black at the start; white flash out of V02 (into the flashback)
   and into the ending card after V22.
4. Ending card, generated piano score, final mux.

usage: python3 assemble.py  ->  tribute_anime_final.mp4
"""
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

from anime_post import anime_cadence
from make_video import synth_music

HERE = os.path.dirname(os.path.abspath(__file__))
HF = os.path.join(HERE, "hf")
CLIPS = os.path.join(HF, "clips")
WORK = os.path.join(HF, "work")
FONT_DIR = "/usr/share/fonts/truetype/nanum"
SERIF_B = os.path.join(FONT_DIR, "NanumMyeongjoBold.ttf")
SERIF = os.path.join(FONT_DIR, "NanumMyeongjo.ttf")
W, H = 1920, 1080
FPS = "24000/1001"

# shot, caption (None = no caption)
SHOTS = [
    ("V01", "2026년 12월 14일"),
    ("V02", None),
    ("V03", "1990 · 이대 앞 E-space"),
    ("V04", "밤마다 동대문을 오가며"),
    ("V05", "다섯 식구의 가장"),
    ("V06", "1997 · 힙합 양복 대박"),
    ("V07", "2002 · Be the Reds"),
    ("V08", "dongta.com"),
    ("V09", "2003"),
    ("V10", "더 넓은 세상을 위해…"),
    ("V11", None),
    ("V12", "2004 · 신구대학교 패션디자인과"),
    ("V13", "2008 · 다시, 다섯 식구"),
    ("V14", "2019 · 딸을 보내며"),
    ("V15", "2021 · 아들을 보내며"),
    ("V16", "2023 · 인천대학교 의류학과 박사"),
    ("V17", "동대문패션클러스터연구소 · AI Literacy Lab"),
    ("V18", "2026 · 할아버지가 되다"),
    ("V19", None),
    ("V20", "“응, 인정!”"),
    ("V21", "2026. 12. 14 · 마지막 강의"),
    ("V22", "이제, 세 번째 문을 엽니다"),
]

# seconds to keep (start, end) where a clip goes wrong near the end
TRIM = {"V04": (0, 4.4), "V07": (0, 4.8), "V13": (0, 3.6)}

END_LINES = [
    ("신용남 교수님", SERIF_B, 92, (246, 238, 222)),
    ("1990 — 2026", SERIF, 40, (222, 190, 130)),
    ("", SERIF, 30, (0, 0, 0)),
    ("그동안 정말 수고 많으셨습니다", SERIF_B, 54, (246, 238, 222)),
    ("당신의 제3막을 진심으로 응원합니다", SERIF, 44, (246, 238, 222)),
    ("“응, 인정!”", SERIF_B, 48, (222, 190, 130)),
    ("", SERIF, 30, (0, 0, 0)),
    ("사랑하는 아버지께 · 가족 일동", SERIF, 36, (222, 190, 130)),
]
END_SEC = 12


def run(cmd):
    subprocess.run(cmd, check=True)


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def caption_png(text, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(SERIF_B, 50)
    tw = d.textlength(text, font=f)
    x, y = 110, H - 170
    # soft band behind text for legibility
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rectangle([0, y - 40, x + tw + 140, y + 90], fill=(0, 0, 0, 90))
    img = Image.alpha_composite(img, band)
    d = ImageDraw.Draw(img)
    d.line([x, y - 14, x + 60, y - 14], fill=(222, 190, 130, 255), width=3)
    d.text((x, y), text, font=f, fill=(246, 238, 222, 255),
           stroke_width=2, stroke_fill=(0, 0, 0, 160))
    img.save(path)


def end_card(path):
    img = Image.new("RGB", (W, H), (12, 10, 9))
    d = ImageDraw.Draw(img)
    fonts = [(t, ImageFont.truetype(p, s), c) for t, p, s, c in END_LINES]
    heights = [int(f.size * 1.55) for _, f, _ in fonts]
    y = (H - sum(heights)) // 2
    for (t, f, c), h in zip(fonts, heights):
        if t:
            d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c)
        y += h
    img.save(path)


def shot(name, caption, idx, last):
    raw = os.path.join(CLIPS, f"{name}.mp4")
    base = os.path.join(WORK, f"{name}_twos.mp4")
    out = os.path.join(WORK, f"{idx:02d}_{name}.mp4")
    if name in TRIM:
        a, b = TRIM[name]
        cut = os.path.join(WORK, f"{name}_cut.mp4")
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a), "-i", raw, "-t", str(b - a),
             "-an", "-c:v", "libx264", "-crf", "12", cut])
        raw = cut
    anime_cadence(raw, base)
    d = dur(base)
    vf = []
    inputs = ["-i", base]
    if caption:
        cap = os.path.join(WORK, f"{name}_cap.png")
        caption_png(caption, cap)
        inputs += ["-loop", "1", "-t", f"{d}", "-i", cap]
        a, b = 0.6, max(1.2, d - 0.8)
        fc = (f"[1:v]format=rgba,fade=in:st={a}:d=0.6:alpha=1,"
              f"fade=out:st={b}:d=0.6:alpha=1[c];[0:v][c]overlay=0:0")
    else:
        fc = "[0:v]null"
    if idx == 0:
        fc += ",fade=in:st=0:d=1.2"
    if name in ("V02", "V22"):  # flash to white out of these shots
        fc += f",fade=out:st={d - 0.8}:d=0.8:color=white"
    if name in ("V03", "V19"):  # arrive from white
        fc += ",fade=in:st=0:d=0.6:color=white"
    fc += "[v]"
    run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc,
         "-map", "[v]", "-r", FPS, "-c:v", "libx264", "-preset", "medium", "-crf", "17",
         "-pix_fmt", "yuv420p", out])
    return out


def main():
    os.makedirs(WORK, exist_ok=True)
    parts = [shot(n, c, i, i == len(SHOTS) - 1) for i, (n, c) in enumerate(SHOTS)]

    card = os.path.join(WORK, "end.png")
    end_card(card)
    end_mp4 = os.path.join(WORK, "99_end.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(END_SEC), "-i", card,
         "-vf", f"fade=in:st=0:d=1.5:color=white,fade=out:st={END_SEC - 2}:d=2",
         "-r", FPS, "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", end_mp4])
    parts.append(end_mp4)

    lst = os.path.join(WORK, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    silent = os.path.join(WORK, "silent.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
         "-c", "copy", silent])

    total = dur(silent)
    music = os.path.join(WORK, "music.wav")
    synth_music(total + 1, path=music)
    final = os.path.join(HERE, "tribute_anime_final.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", music,
         "-af", f"afade=in:st=0:d=2,afade=out:st={total - 4}:d=4",
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", final])
    print(final, round(total, 1), "s")


if __name__ == "__main__":
    main()
