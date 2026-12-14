#!/usr/bin/env python3
"""Pencil-sketch storyboard + character angle sheets (Cloudflare Workers AI, free tier).

Usage: python3 storyboard_sketch.py [gen|sheet|all] [ids...]
Outputs: board/frames/*.png, board/storyboard_p1.png, board/storyboard_p2.png, board/characters.png
"""
import os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
import gen_scenes as g

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "board", "frames")
SKETCH = ("Film storyboard panel, rough pencil sketch on white paper, black and grey graphite lines, "
          "loose hand-drawn cross-hatching, cinematic framing, no color, no text, no letters. ")

D90 = "a slim Korean man about 30 with thick slightly long black hair covering his ears, floral shirt, sneakers"
D00 = "a slim Korean man about 40 with thick slightly long black hair, patterned shirt, sneakers"
DNOW = "a slim Korean man about 60 who looks young, thick voluminous slightly long black hair with full bangs, dark wool coat, long scarf"

# id, seconds, Korean title, shot size, angle, camera move, action (KR), caption, sketch prompt
SHOTS = [
 ("V01", 8, "겨울 아침 캠퍼스", "익스트림 클로즈업 → 미디엄", "로우 앵글", "트래킹 → 틸트 업",
  "눈 밟는 빨간 신발을 따라가다 얼굴로", "2026년 12월 14일",
  f"extreme low angle close-up of sneakers stepping on fresh snow on a university campus path, bare trees, legs of {DNOW} walking, light snowfall"),
 ("V02", 6, "빈 강의실, 눈을 감다", "와이드 → 클로즈업", "아이 레벨", "슬로 푸시인 → 화이트아웃",
  "빈 강의실 둘러보고 칠판 앞에서 눈을 감음", "",
  f"wide shot of an empty lecture hall with rows of seats, {DNOW} standing alone at the podium in front of a chalkboard, sunbeams through windows"),
 ("V03", 8, "1990 · E-space 오픈", "미디엄 와이드", "아이 레벨", "슬로 달리 인",
  "셔터를 올리고 꽃무늬 셔츠를 행거에 검", "1990 · 이대 앞 E-space",
  f"narrow Seoul shopping alley with tangled power lines and small clothing shops, {D90} pulling up the metal shutter of a tiny boutique, clothes racks"),
 ("V04", 8, "새벽 2시 동대문", "미디엄 (팔로우)", "어깨 뒤 (OTS)", "핸드헬드 트래킹",
  "인파 속 원단 만지고 흥정, 수첩에 메모", "밤마다 동대문을 오가며",
  f"over-the-shoulder shot following {D90} through a crowded night wholesale clothing market, porters with huge bundles, hanging bare bulbs"),
 ("V05", 8, "다섯 식구의 저녁", "와이드 → 미디엄", "약간 하이 앵글", "고정 → 푸시인",
  "누나가 동생에게 밥 먹여주고 모두 웃음", "1992·1995 · 다섯 식구",
  f"slightly high angle wide shot of a small Korean apartment, family of five at a low table on the floor: {D90}, his wife, an elderly grandmother, a 4-year-old girl and a baby boy"),
 ("V06", 8, "1997 · 힙합 양복", "와이드", "로우 앵글", "핸드헬드",
  "가게 앞 10대들 줄, 오버사이즈 양복 들고 환호", "1997 · 힙합 양복 대박",
  f"low angle wide shot of a long line of excited teenagers in front of a small clothing shop in an alley, oversized baggy suits on racks, {D90} handing a suit over"),
 ("V07", 8, "2002 · Be the Reds", "와이드 → 미디엄", "아이 레벨", "패스트 푸시인",
  "빨간 티셔츠 산더미, 몰려든 손님들", "2002 · Be the Reds",
  f"crowded shop overflowing with stacks of T-shirts, a crowd of young people grabbing shirts, {D00} handing out shirts and taking cash, World Cup fever"),
 ("V08", 6, "동타닷컴", "미디엄 클로즈업", "측면", "슬로 푸시인",
  "브라운관 앞 타이핑, 화면 불빛에 미소", "dongta.com · 동대문의 모든 것",
  f"side view medium close-up of {D00} typing at a bulky CRT computer at night, notebook full of notes beside the keyboard, screen glow on his face"),
 ("V09", 8, "2003 · 공항 이별", "미디엄", "아이 레벨", "슬로 오빗",
  "아내와 두 아이를 꼭 안고 억지 미소", "2003",
  f"medium shot at an airport departure gate, {D00} hugging his wife, an 11-year-old girl and an 8-year-old boy, carry-on luggage, crying children"),
 ("V10", 8, "유리창 너머", "클로즈업 (반사)", "뒤쪽 어깨 너머", "고정 → 푸시인",
  "이륙하는 비행기, 유리에 손바닥, 눈물", "더 넓은 세상을 위해, 눈물로 가족을 보냈습니다",
  f"from behind, {D00} standing alone at a huge airport window with his palm on the glass, an airplane taking off, his reflection in the glass"),
 ("V11", 8, "기러기 아빠의 밤", "미디엄", "아이 레벨", "슬로 달리 아웃",
  "라면 먹으며 화상통화, 끝나고 정적", "",
  f"medium shot of {D00} alone at night eating instant noodles at a small table, laptop video call with wife and two kids on screen, dark empty apartment"),
 ("V12", 8, "2004 · 첫 강의", "와이드 → 미디엄", "하이 앵글 (크레인)", "크레인 다운",
  "긴장해 옷깃 고치고 열정적으로 강의 시작", "2004 · 신구대학교 패션디자인과",
  f"high angle crane shot of a fashion design classroom with mannequins, {D00} at the podium in front of a whiteboard, students at desks"),
 ("V13", 8, "2008 · 재회", "미디엄 와이드", "아이 레벨", "슬로모션 오빗",
  "아이들이 달려와 안기고 아내까지 합류", "2008 · 다시, 다섯 식구",
  f"airport arrivals hall, a 16-year-old girl and a 13-year-old boy with suitcases running into the arms of a slim Korean man in his 40s holding flowers, his wife behind them"),
 ("V14", 8, "2019 · 딸의 결혼", "미디엄 (정면)", "아이 레벨", "달리 백",
  "문이 열리고 빛, 딸 손을 토닥이며 입장", "2019 · 딸을 보내며",
  f"front view, {DNOW} in a tuxedo walking arm in arm with his daughter in a wedding dress and veil, wedding hall doors open, light flooding in"),
 ("V15", 6, "2021 · 아들의 결혼", "미디엄", "부모 시점 (리버스)", "슬로 푸시인",
  "아들 부부의 큰절, 아내의 눈물, 손 잡기", "2021 · 아들을 보내며",
  f"parents' point of view, a groom in a tuxedo and a bride bowing deeply on the floor, {DNOW} and his wife in hanbok seated clapping in the foreground"),
 ("V16", 8, "2023 · 박사", "와이드 → 미디엄", "로우 앵글", "푸시인",
  "학위를 받고 깊이 인사, 살짝 들어 보임", "2023 · 인천대학교 의류학과 박사",
  f"low angle shot of {DNOW} in a doctoral gown and cap on a graduation stage receiving a diploma, confetti in the air"),
 ("V17", 6, "연구소 · AI Literacy Lab", "미디엄", "어깨 너머 (OTS)", "패닝",
  "노트북으로 AI 패션 시연, 청년들 환호", "동대문패션클러스터연구소 · AI Literacy Lab 소장",
  f"over-the-shoulder shot of {DNOW} wearing reading glasses, showing a laptop screen with fashion images to a small group of young entrepreneurs, bookshelf behind"),
 ("V18", 6, "할아버지가 되다", "클로즈업", "아이 레벨", "고정 (살짝 핸드헬드)",
  "손녀가 손가락을 꼭 쥐고 미소", "2026 · 할아버지가 되다",
  f"close-up of {DNOW} gently holding a baby girl in a frilly white dress and bonnet, the baby gripping his finger, flowers on a table"),
 ("V19", 6, "눈을 뜨다 (현재로)", "클로즈업 → 와이드", "아이 레벨", "풀백 (리빌)",
  "눈을 뜨면 꽉 찬 강의실", "",
  f"close-up of {DNOW} in front of a chalkboard opening his eyes, then pulling back to reveal a packed lecture hall"),
 ("V20", 8, "\"응, 인정!\"", "미디엄", "학생 시점", "미디엄 → 패닝",
  "학생 농담에 손가락으로 가리키며 \"응, 인정!\", 웃음바다", "\"응, 인정!\"",
  f"medium shot from the students' point of view, {DNOW} at the front holding a presentation clicker, pointing at a student with a big grin, projector screen beside him, students laughing"),
 ("V21", 10, "기립박수", "와이드", "하이 앵글 (크레인 업)", "크레인 업 리빌",
  "칠판에 마지막 문장 → 기립박수, 깊이 인사", "2026. 12. 14 · 마지막 강의",
  f"high wide shot of a packed lecture hall, all students standing and applauding, {DNOW} at the front bowing deeply with hand on heart, flower bouquet, petals"),
 ("V22", 8, "세 번째 문", "익스트림 클로즈업", "로우 앵글", "로우 달리 인 → 화이트아웃",
  "빨간 신발이 빛나는 문턱을 넘음", "이제, 세 번째 문을 엽니다",
  "extreme low angle close-up of a pair of sneakers stepping over the threshold of a tall open door glowing with bright light, dreamlike"),
]

CHAR = [
 ("char_1990", "1990s · 27–36세", D90),
 ("char_2000", "2000s · 39–45세", D00),
 ("char_2010", "2010s · 46–55세", "a slim Korean man about 50 with thick slightly long black hair, smart jacket, sneakers"),
 ("char_2026", "2026 · 63세", DNOW + ", looks much younger than his age, no grey hair, no wrinkles"),
]

FONT = "/usr/share/fonts/truetype/nanum/NanumBarunGothic.ttf"
FONTB = "/usr/share/fonts/truetype/nanum/NanumBarunGothicBold.ttf"

def gen(ids):
    os.makedirs(OUT, exist_ok=True)
    acc = g.account_id()
    for sid, *_, prompt in SHOTS:
        if ids and sid not in ids: continue
        g.OUT = OUT
        print(sid, g.generate(acc, sid, SKETCH + prompt, 2026), flush=True)
    for cid, _, desc in CHAR:
        if ids and cid not in ids: continue
        p = ("Character design turnaround sheet, pencil sketch on white paper, the same man shown three times side by side: "
             f"front view, three-quarter view, side profile, full head and shoulders. {desc}. Black and grey graphite, clean lines, no text.")
        g.OUT = OUT
        print(cid, g.generate(acc, cid, p, 2026), flush=True)

def sheet():
    f_t = ImageFont.truetype(FONTB, 30); f_s = ImageFont.truetype(FONT, 22); f_h = ImageFont.truetype(FONTB, 44)
    PW, PH = 620, 349          # panel image
    CW, CH = PW + 40, PH + 210  # cell
    cols = 3
    pages = [SHOTS[:12], SHOTS[12:]]
    for pi, shots in enumerate(pages, 1):
        rows = (len(shots) + cols - 1) // cols
        W, H = cols * CW + 40, rows * CH + 130
        img = Image.new("RGB", (W, H), (250, 248, 243)); d = ImageDraw.Draw(img)
        d.text((40, 35), f"신용남 교수님 헌정영상: 스토리보드 ({pi}/2)", font=f_h, fill=(30, 30, 30))
        for i, (sid, sec, title, size, angle, move, action, cap, _) in enumerate(shots):
            x = 40 + (i % cols) * CW; y = 120 + (i // cols) * CH
            fr = Image.open(os.path.join(OUT, f"{sid}.png")).convert("RGB").resize((PW, PH))
            img.paste(fr, (x, y)); d.rectangle([x, y, x + PW, y + PH], outline=(40, 40, 40), width=3)
            d.text((x, y + PH + 10), f"{sid}  ·  {sec}초  ·  {title}", font=f_t, fill=(200, 30, 40))
            lines = [f"샷: {size}  |  앵글: {angle}", f"카메라: {move}", f"액션: {action}", f"자막: {cap or '—'}"]
            yy = y + PH + 52
            for ln in lines:
                for w in textwrap.wrap(ln, 30):
                    d.text((x, yy), w, font=f_s, fill=(50, 50, 50)); yy += 28
        img.save(os.path.join(HERE, "board", f"storyboard_p{pi}.png"))
    # characters
    W = 1600; ch = 900 * 4 // 1.78
    imgs = [Image.open(os.path.join(OUT, f"{c}.png")).convert("RGB").resize((760, 428)) for c, _, _ in CHAR]
    img = Image.new("RGB", (40 + 2 * 800, 130 + 2 * 490), (250, 248, 243)); d = ImageDraw.Draw(img)
    d.text((40, 35), "캐릭터 앵글 시트: 신용남 (정면 · 3/4 · 측면)", font=f_h, fill=(30, 30, 30))
    for i, (cid, label, _) in enumerate(CHAR):
        x = 40 + (i % 2) * 800; y = 120 + (i // 2) * 490
        img.paste(imgs[i], (x, y)); d.rectangle([x, y, x + 760, y + 428], outline=(40, 40, 40), width=3)
        d.text((x, y + 436), label, font=f_t, fill=(200, 30, 40))
    img.save(os.path.join(HERE, "board", "characters.png"))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    ids = sys.argv[2:]
    if mode in ("gen", "all"): gen(ids)
    if mode in ("sheet", "all"): sheet()
