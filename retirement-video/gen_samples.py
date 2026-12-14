import json, base64, sys, urllib.request, concurrent.futures as cf
scene = ("A young Korean man in his early 30s in the early 1990s, kind face, short black hair, simple jacket, "
 "running a small street clothing stall near a busy Seoul subway station exit at dusk. Racks of colorful clothes, "
 "hand-written price cards with no readable text, warm street lamps, passing students, light snow. He holds up a sweater "
 "to a customer with a hopeful smile; a worn money pouch on his waist. Cinematic wide shot, 16:9, no text, no logos.")
styles = {
 "A_webtoon": "Modern Korean webtoon illustration style: clean line art, flat cel shading, soft gradients, slightly stylized proportions, crisp and contemporary.",
 "B_watercolor": "Hand-painted 2D anime film style: lush watercolor backgrounds, soft natural light, gentle nostalgic warmth, detailed painted street scenery, simple expressive character design.",
 "C_3d": "High-quality 3D animated feature film style: rounded stylized characters, big expressive eyes, soft global illumination, warm cinematic color grading, charming and heartfelt.",
 "D_cinematic_light": "Hyper-detailed anime background art with dramatic cinematic lighting: glowing golden-hour sky, lens flares, light reflections on wet pavement, vivid saturated sunset colors, emotional atmosphere.",
}
def gen(item):
    name, style = item
    body = json.dumps({"model":"gpt-image-2","prompt":style+" "+scene,"size":"1536x1024","n":1}).encode()
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", body, {"Content-Type":"application/json","Authorization":"Bearer dummy"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
        open(f"samples/{name}.png","wb").write(base64.b64decode(d["data"][0]["b64_json"]))
        return name+" ok"
    except urllib.error.HTTPError as e:
        return name+" ERR "+e.read().decode()[:300]
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(gen, styles.items()): print(r)
