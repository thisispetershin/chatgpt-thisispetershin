"""Give Higgsfield clips a hand-drawn anime cadence.

Each clip is resampled to 23.976 fps and then held "on twos": every drawing
is shown for two frames, so motion runs at ~12 unique drawings per second
while the file stays 23.976 fps. Output is 1920x1080 for the final edit.

usage: python3 anime_post.py in.mp4 out.mp4 [--ones]
"""
import subprocess
import sys


def anime_cadence(src, dst, on_twos=True):
    # fps=24000/1001 resamples to 23.976; fps=12000/1001 then picks every
    # other frame, and the final fps=24000/1001 duplicates each one (held
    # drawing). Upscale with lanczos so line art stays crisp.
    chain = "fps=24000/1001"
    if on_twos:
        chain += ",fps=12000/1001,fps=24000/1001"
    chain += (",scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
              "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-i", src, "-an",
        "-vf", chain, "-r", "24000/1001",
        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p",
        dst,
    ], check=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    anime_cadence(args[0], args[1], on_twos="--ones" not in sys.argv)
