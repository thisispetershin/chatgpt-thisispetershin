# 신용남 교수님 헌정영상: Higgsfield 장면별 프롬프트 v1

> **v1 초안:** `[대괄호]`는 답변 받으면 채울 부분입니다.
> 프롬프트는 영어가 결과가 더 좋아서 영어로, 설명은 한국어로 썼습니다.

---

## 0. 전체 구성: "마지막 강의 날 아침"에서 시작하는 회상 구조

몰입감을 위해 단순 연대기 대신 **액자식 구성**을 씁니다.

```
[프롤로그] 2026.12.14 아침, 마지막 강의 들어가기 직전, 빈 강의실
     ↓ 칠판 앞에서 눈을 감는 순간 → 1990년으로 플래시백
[1막] 1990 다섯 식구 → 이대역 (1990–2001) → 동대문의 밤
[2막] 동타닷컴 (2001–2004) → 가족을 떠나보냄 → 홀로 남은 시간 → 교수 (2004)
[3막] 딸의 결혼 → 아들의 결혼 → AI 패션 박사 (2023)
     ↓ 다시 2026.12.14로 돌아옴
[클라이맥스] 마지막 강의, 기립박수, 가족 등장
[에필로그] 캠퍼스를 걸어 나가며 '세 번째 문'으로
```

- 현재 **30컷 × 5–6초 ≈ 3분 + 엔딩**이며, 답변을 받으면 에피소드 컷을 더해 **4분 안팎**으로 맞춥니다
- 톤: **실사 시네마틱** (한국 영화/드라마 색감, 35mm 필름 질감)
- 연대별 색 보정
  - 1990년대: 따뜻한 필름 그레인
  - 2000년대: 약간 차가운 디지털
  - 2020년대: 깨끗하고 밝게

---

## 1. 캐릭터 바이블 (모든 컷에 동일하게 붙여넣기)

> Higgsfield **Soul ID**(캐릭터 학습)에 아버님 실제 사진을 학습시키면 얼굴 일관성이 확 올라갑니다.
> 그래서 사진이 가장 중요합니다 (질문 1번).

| 시기 | 붙여넣을 캐릭터 설명 |
|---|---|
| 1990년대 (30대) | `Shin, a Korean man in his early 30s, lean build, short thick black hair, tired but kind eyes, [glasses?], wearing a worn padded jacket` |
| 2000년대 (40대) | `Shin, a Korean man in his 40s, short black hair, determined face, white dress shirt with rolled sleeves` |
| 2010년대 (50대) | `Shin, a Korean man in his late 50s, black hair greying at the temples, [glasses], dignified, dark suit` |
| 2020년대 (60대) | `Shin, a Korean man in his mid 60s, neat silver-grey hair, [rimless glasses], warm gentle smile, charcoal suit` |

공통 스타일 (모든 이미지 프롬프트 끝에 붙임):
```
cinematic still, shot on 35mm film, Korean film cinematography, shallow depth of field, natural lighting, realistic, emotional, 16:9, no text, no logos
```

---

## 2. 장면별 샷 리스트

각 컷 구성:
- **IMG:** 첫 프레임 이미지 프롬프트 (Soul 이미지 생성)
- **VID:** 영상 모션 프롬프트 (Image-to-Video)
- **CAM:** 카메라 프리셋 (Higgsfield 메뉴명은 바뀔 수 있음)
- **SFX/자막**

### 프롤로그: 2026년 12월 14일, 아침 (0:00–0:30)

**#01 · 5s · 겨울 캠퍼스 새벽**
- IMG: `Early winter morning on a Korean university campus, light snow, empty pathway lined with bare trees, soft blue dawn light, a lone figure walking in the distance`
- VID: `slow push forward along the path, snowflakes drifting, breath vapor visible`
- CAM: Dolly In · SFX: 바람, 눈 밟는 소리
- 자막: **2026년 12월 14일**

**#02 · 5s · 강의실 문 앞**
- IMG: `{60s Shin}, standing in front of a lecture hall door, holding a worn leather bag, hand on the door handle, hesitating, warm hallway light`
- VID: `he takes a deep breath, slight smile, slowly pushes the door open`
- CAM: Over-the-shoulder, Slow Dolly

**#03 · 6s · 빈 강의실**
- IMG: `Empty university lecture hall in morning light, rows of empty seats, dust floating in sunbeams, a chalkboard at the front`
- VID: `{60s Shin} walks slowly to the podium, touches the desk, looks around the empty seats`
- CAM: Wide, Slow Pan

**#04 · 5s · 칠판 앞, 눈을 감는다 (전환)**
- IMG: `close-up of {60s Shin}'s face in front of a chalkboard, eyes closing, sunlight on his face`
- VID: `he closes his eyes, light flare grows and washes the frame to white`
- CAM: Slow Push-in to extreme close-up → 화이트 아웃 전환

### 1막-1: 1990년, 다섯 식구의 가장 (0:30–0:50)

**#05 · 6s · 단칸방의 저녁**
- IMG: `1990 tiny Korean single-room apartment at night, family dinner on a low folding table on the floor: {30s Shin}, his young wife, his elderly mother, a [N]-year-old daughter and a [N]-year-old son, warm yellow bulb, steam from rice and stew`
- VID: `the family eats and laughs, the little son spills rice, grandmother wipes his mouth, Shin watches them quietly`
- CAM: Static wide, slight handheld
- 자막: **1990**

**#06 · 5s · 잠든 가족, 깨어 있는 가장**
- IMG: `late night in the same small room, the family sleeping side by side on floor mattresses, {30s Shin} sitting awake by a small desk lamp, counting a few banknotes, worried face`
- VID: `he folds the money carefully, looks at his sleeping children, clenches his jaw with resolve`
- CAM: Slow Dolly In
- 자막: **"지켜야 할 다섯 식구가 있었습니다"**

### 1막-2: 1990–2001, 이대역 (0:50–1:25)

**#07 · 5s · 새벽, 노점을 펴다**
- IMG: `1990s Seoul street near a subway station exit before dawn, {30s Shin} unfolding a small clothing stall, hanging [women's clothes] on a rack, frost in the air, streetlights still on`
- VID: `he quickly sets up the rack, rubs his cold hands, blows warm breath into them`
- CAM: Medium, Handheld
- 자막: **이대역 · 1990**

**#08 · 6s · 대학생 손님들**
- IMG: `1990s, busy street near a women's university, young female students in 90s fashion browsing {30s Shin}'s clothing stall, bright afternoon`
- VID: `he holds up a sweater with a big friendly smile, a student laughs and pays, he bows`
- CAM: Medium, Slow Orbit

**#09 · 5s · 비 오는 날**
- IMG: `heavy rain on a 1990s Seoul street, {30s Shin} desperately covering his clothing stall with a blue tarp, soaked`
- VID: `wind blows the tarp, he grabs it, rain pours, he keeps going`
- CAM: Handheld, Shaky
- 시련 컷 (선택: IMF 1997 표현 가능, 질문 참고)

**#10 · 5s · 계절이 흐른다 (시간 경과)**
- IMG: `the same street corner, {30s Shin}'s stall`
- VID: `time-lapse: seasons change from cherry blossoms to summer to autumn leaves to snow, the stall grows into a small proper shop`
- CAM: Locked-off Time-lapse
- 자막: **1990 → 2001**

### 1막-3: 동대문의 밤 (1:25–1:45)

**#11 · 6s · 새벽 2시 도매시장**
- IMG: `2 a.m. Dongdaemun wholesale fashion market in the late 1990s, neon lights, crowded narrow aisles, piles of black plastic bags of clothes, porters carrying huge bundles, {30s Shin} weaving through with a notebook`
- VID: `he moves through the crowd, stops at a stall, feels the fabric, negotiates with the merchant`
- CAM: FPV / Tracking shot following him

**#12 · 5s · 시스템을 깨닫다**
- IMG: `close-up of a worn notebook filled with handwritten notes, diagrams of supply chains, prices and arrows, {30s Shin}'s hand writing under a dim market light`
- VID: `pen moves fast, he circles something, looks up with sudden realization`
- CAM: Macro → Rack focus to his face
- 자막: **"밤을 새워 동대문의 길을 익혔습니다"**

### 2막-1: 2001–2004, 동타닷컴 (1:45–2:05)

**#13 · 5s · 작은 사무실, 첫 주문**
- IMG: `2001 small cramped office, bulky CRT monitor, {40s Shin} and [2–3] young staff staring at the screen, cardboard boxes of clothes stacked behind`
- VID: `a new order notification pops on the screen, everyone jumps and cheers, Shin laughs and grips a staff member's shoulder`
- CAM: Medium, Quick Push-in
- 자막: **dongta.com · 2001**

**#14 · 5s · 쏟아지는 택배**
- IMG: `warehouse room full of parcels, {40s Shin} packing boxes late at night with staff, tape guns, shipping labels`
- VID: `fast-paced packing, boxes stacking up higher, montage energy`
- CAM: Speed ramp / Time-lapse

### 2막-2: 눈물의 이별 ([연도]) (2:05–2:35) ★ 감정 정점

**#15 · 6s · 공항 출국장**
- IMG: `[year] Incheon airport departure gate, {40s Shin} hugging his wife and two children [ages], the children crying, carry-on luggage`
- VID: `he hugs them tightly, kisses his daughter's forehead, ruffles his son's hair, forces a smile`
- CAM: Slow Orbit around the family

**#16 · 6s · 유리창 너머**
- IMG: `{40s Shin} standing alone behind a large airport window, an airplane taking off in the distance, his reflection in the glass`
- VID: `the plane rises, he presses his palm on the glass, a tear rolls down, he quickly wipes it`
- CAM: Static → Slow Push-in on his face

**#17 · 5s · 빈 집**
- IMG: `{40s Shin} entering a dark, quiet apartment, children's shoes still at the entrance, empty rooms`
- VID: `he turns on the light, stands still, looks at the small shoes, sits down slowly`
- CAM: Static wide, long take

**#18 · 6s · 기러기 아빠의 밤**
- IMG: `late night, {40s Shin} alone eating instant noodles at a small table, video call on a laptop with his wife and kids [abroad, daytime on their side]`
- VID: `kids wave and talk on screen, he laughs, then after the call ends the room goes silent, he looks at the dark screen`
- CAM: Slow Dolly Out
- 자막: **"더 넓은 세상을 위해, 눈물로 가족을 보냈습니다"**

### 2막-3: 2004, 교수가 되다 (2:35–2:50)

**#19 · 6s · 첫 강의**
- IMG: `2004 university lecture room, {40s Shin} in a new suit at the podium for the first time, students looking at him, fashion design sketches on the board`
- VID: `he nervously straightens his tie, then begins speaking passionately, students start taking notes`
- CAM: Crane Down to podium
- 자막: **2004 · 교수 신용남**

**#20 · 5s · 연구실의 밤 (시간 경과)**
- IMG: `professor's office at night, {40s→50s Shin} working at a desk piled with books and fabric samples`
- VID: `time-lapse of years passing: his hair slowly greys, books pile up, seasons change outside the window`
- CAM: Locked-off Time-lapse

### 3막: 결혼, 그리고 박사 (2:50–3:20)

**#21 · 6s · 딸의 결혼식 ([연도])**
- IMG: `elegant wedding hall, {50s Shin} in a tuxedo standing at the entrance with his daughter in a white wedding dress, arm in arm, doors about to open`
- VID: `doors open, light floods in, he pats her hand, they walk down the aisle, his eyes glisten`
- CAM: Dolly back in front of them
- 자막: **"딸을 축복 속에 보내고"**

**#22 · 5s · 아들의 결혼식 ([연도])**
- IMG: `Korean wedding hall, {50s Shin} and his wife in hanbok seated as parents, their son in a tuxedo and his bride bowing deeply to them`
- VID: `the couple bows, Shin nods and claps, his wife wipes tears, he holds her hand`
- CAM: Medium, Slow Push-in

**#23 · 5s · 다시 책상 앞에**
- IMG: `{60s Shin} at night studying AI and fashion on a laptop, code and garment designs on screen, reading glasses, stacks of papers`
- VID: `he types, rubs his eyes, smiles at the screen when a generated fashion design appears`
- CAM: Over-the-shoulder → face

**#24 · 6s · 박사 학위 (2023)**
- IMG: `2023 university graduation ceremony, {60s Shin} in a doctoral gown and hood receiving his diploma on stage, family applauding in the crowd`
- VID: `he receives the diploma, bows, looks to the crowd, his wife waves`
- CAM: Wide → Push-in
- 자막: **2023 · AI 패션 박사**

### 클라이맥스: 2026년 12월 14일, 마지막 강의 (3:20–3:50)

**#25 · 5s · 다시 현재로 (전환)**
- IMG: `close-up of {60s Shin} at the chalkboard, opening his eyes, same framing as #04`
- VID: `he opens his eyes, the sound of a full room fades in, he turns around`
- CAM: Pull back → reveal
- #04와 같은 구도로 회상에서 돌아옴

**#26 · 6s · 꽉 찬 강의실**
- IMG: `the same lecture hall now packed with students, {60s Shin} at the podium giving his final lecture, chalkboard behind with [마지막으로 쓴 문장]`
- VID: `he speaks warmly, students listening intently, some wiping tears`
- CAM: Slow Pan across faces

**#27 · 6s · 기립박수**
- IMG: `all students and colleagues standing and applauding, {60s Shin} at the front with his hand over his heart, bowing`
- VID: `wave of standing ovation spreads across the room, flower petals, he bows deeply`
- CAM: Crane Up / Wide reveal

**#28 · 6s · 가족 등장**
- IMG: `the door at the back opens, his wife, [his mother], grown daughter and son with their spouses [and grandchildren] walk in holding a large bouquet`
- VID: `he sees them, freezes, then his face breaks into tears and a smile, the daughter hands him the flowers, they hug`
- CAM: Handheld, Orbit around the hug
- 자막: **2026. 12. 14 · 마지막 강의**

### 에필로그: 세 번째 문 (3:50–4:10)

**#29 · 6s · 캠퍼스를 걸어 나가다**
- IMG: `{60s Shin} walking out of the campus gate in golden winter afternoon light, holding his worn leather bag and flowers, his wife beside him`
- VID: `they walk away slowly, he looks back at the building once, smiles, and walks on`
- CAM: Back tracking shot

**#30 · 6s · 세 번째 문**
- IMG: `{60s Shin} seen from behind, standing before a large open door glowing with warm light, sunrise, symbolic and dreamlike`
- VID: `he steps forward into the light, the frame fills with golden glow`
- CAM: Slow Dolly In → white
- 자막: **"이제, 세 번째 문을 엽니다"**

### 엔딩 카드 (4:10–4:25), Higgsfield 아님 (편집에서 넣음)
```
신용남 교수님
1990 — 2026
그동안 정말 수고 많으셨습니다
당신의 제3막을 진심으로 응원합니다
사랑하는 아버지께 · 가족 일동
```

---

## 3. 제작 팁 (Higgsfield)
1. **Soul ID 먼저:** 아버님 사진 15–20장으로 캐릭터를 학습시킵니다. 젊은 시절 사진이 따로 있으면 시기별로 2개를 만드는 게 가장 좋습니다.
2. **이미지 → 영상 순서:** 이미지로 첫 프레임을 확정한 뒤 영상화해야 실패 크레딧이 줄어듭니다.
3. 컷당 이미지 2–4장을 뽑아 고르고, 영상은 1–2회 생성합니다.
4. 전환 컷(#04 ↔ #25)은 **Start/End frame** 기능을 쓰면 자연스럽습니다.
5. 최종 편집(자막, 음악, 내레이션, 엔딩 카드)은 CapCut이나 제가 만든 스크립트로 합칩니다.
