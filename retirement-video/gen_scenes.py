#!/usr/bin/env python3
"""Generate webtoon-style scene illustrations with Cloudflare Workers AI (free tier).

Usage: python3 gen_scenes.py [scene_id ...]   (no args = all scenes)
Writes scenes/<id>.png. Needs Cloudflare credentials (injected by the session proxy).
"""
import json, base64, os, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "scenes")
MODEL = "@cf/leonardo/phoenix-1.0"
API = "https://api.cloudflare.com/client/v4"

STYLE = ("Korean webtoon illustration, manhwa style, clean crisp line art, flat cel shading, "
         "soft pastel gradients, warm cinematic lighting, high quality digital illustration, "
         "16:9 wide composition, no text, no letters, no signs with writing.")

# Same man in every era; brown leather bag is his signature item.
def dad(age, extra=""):
    hair = {
        "30s": "short thick black hair",
        "40s": "short black hair",
        "50s": "short black hair with grey at the temples",
        "60s": "short neatly combed silver-grey hair, rimless glasses",
    }[age]
    return (f"a kind Korean man in his {age}, gentle eyes, warm smile, {hair}, "
            f"carrying a worn brown leather shoulder bag{', ' + extra if extra else ''}")

SCENES = {
    "s00_opening": "Night view over Seoul city lights from above, a single university lecture hall window glowing warmly, starry sky, calm and emotional.",
    "s01_family": f"1990s small Korean apartment at night, a family of five eating dinner at a low wooden table on the floor: {dad('30s')}, his gentle wife with shoulder-length hair, an elderly grandmother in a cardigan, a little girl about 7 and a little boy about 4. Warm lamp light, steam rising from rice bowls, the father looking at his family with quiet determination.",
    "s02_ewha": f"1990s Seoul, a small street clothing stall near a busy subway station exit at dusk, light snow falling, warm street lamps, racks of colorful sweaters. {dad('30s', 'beige jacket')}, holding up a sweater to a customer with a hopeful smile. Passing university students.",
    "s03_dongdaemun": f"2 a.m. at a huge Seoul wholesale fashion market at night, glowing neon lights, stacks of fabric bundles, delivery motorbikes. {dad('30s')}, studying a notebook full of hand-drawn diagrams and notes under a street light, focused and determined.",
    "s04_dongta": f"Early 2000s small startup office, bulky CRT computer monitors showing an online clothing shop, cardboard boxes of clothes, a small team cheering with raised hands. {dad('40s', 'white shirt with rolled sleeves')}, smiling proudly at the screen.",
    "s05_airport": f"Mid-2000s international airport departure gate, large glass window with an airplane outside. On the far side of the glass his wife, a teenage daughter and a young son wave goodbye with tears. {dad('40s')} stands alone on this side, hand on the glass, holding back tears. Emotional, soft blue light.",
    "s06_alone": f"Small quiet apartment late at night, {dad('40s')} sitting alone eating a bowl of instant noodles, a laptop showing a video call with his wife and children, children's crayon drawings on the wall, snow outside the window. Lonely but warm.",
    "s07_professor": f"University lecture hall, {dad('40s', 'navy suit')} giving his first lecture in front of a blackboard covered with fashion design sketches, attentive students in rows, chalk dust sparkling in sunbeams.",
    "s08_wedding_daughter": f"Bright elegant wedding hall, {dad('50s', 'black tuxedo')} walking his daughter in a white wedding dress down the aisle, flower petals in the air, guests smiling, his eyes moist with happy tears.",
    "s09_wedding_son": f"Wedding hall celebration, {dad('50s', 'black suit')} and his wife in a hanbok clapping and smiling proudly as their son in a tuxedo and his bride bow to them. Flowers, soft golden light.",
    "s10_phd": f"University graduation ceremony, {dad('60s')} wearing a doctoral gown and cap, holding a diploma, surrounded by glowing blue holographic AI fashion wireframes of dresses and garments floating around him. Proud and futuristic.",
    "s11_last_lecture": f"Packed university lecture hall, {dad('60s', 'grey suit')} standing at the front holding a big bouquet of flowers, all students standing and applauding, his wife, elderly mother and grown son and daughter applauding in the back row, bright stage light, flower petals and confetti. Glorious, emotional.",
    "s12_door": f"Sunrise on a grassy hill, {dad('60s')} seen from behind, walking toward a tall glowing open door standing alone on the hill, golden light pouring out of the door, birds flying in the sky. Hopeful new beginning.",
}

def account_id():
    req = urllib.request.Request(f"{API}/accounts", headers={"Authorization": "Bearer dummy"})
    return json.load(urllib.request.urlopen(req))["result"][0]["id"]

def generate(acc, sid, prompt, seed):
    payload = {"prompt": STYLE + " " + prompt, "width": 1536, "height": 864, "seed": seed}
    req = urllib.request.Request(f"{API}/accounts/{acc}/ai/run/{MODEL}", json.dumps(payload).encode(),
                                 {"Content-Type": "application/json", "Authorization": "Bearer dummy"})
    for attempt in range(3):
        try:
            r = urllib.request.urlopen(req, timeout=300)
            data = r.read()
            if "json" in (r.headers.get("content-type") or ""):
                data = base64.b64decode(json.loads(data)["result"]["image"])
            path = os.path.join(OUT, f"{sid}.png")
            open(path, "wb").write(data)
            return path
        except urllib.error.HTTPError as e:
            print(sid, "error", e.code, e.read()[:200])
            time.sleep(3 * (attempt + 1))
    return None

def main():
    os.makedirs(OUT, exist_ok=True)
    ids = sys.argv[1:] or list(SCENES)
    seeds = json.load(open(os.path.join(HERE, "seeds.json"))) if os.path.exists(os.path.join(HERE, "seeds.json")) else {}
    acc = account_id()
    for sid in ids:
        seed = seeds.get(sid, 1234)
        print(sid, "->", generate(acc, sid, SCENES[sid], seed), flush=True)

if __name__ == "__main__":
    main()
