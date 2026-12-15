# 신용남 교수님 헌정영상: Higgsfield 장면별 프롬프트 v4 (전 컷 영상)

> 프롬프트는 영어(결과가 더 좋음), 설명은 한국어입니다.
> ⚠️ **아버님은 지금도 흰머리와 주름이 거의 없습니다.** AI가 60대를 자동으로 늙게 그리는 경향이 있으니, 결과에 흰머리나 주름이 생기면 `no grey hair, no wrinkles, youthful`을 추가하고, Negative 프롬프트에는 `grey hair, white hair, wrinkles, old man`을 넣으세요.
> **스타터 플랜 기준:** 크레딧이 한정적이라 컷마다 우선순위를 붙였습니다.
> - **모든 컷을 영상으로** 만듭니다. 크레딧이 모자라면 컷 길이와 수로 조절합니다 (3장 참고).

---

## 0. 전체 구성

```
[프롤로그]  2026.12.14 아침, 빈 강의실에서 눈을 감는다 → 1990년으로
[1막]  1990 이대 앞 'E-space' 오픈 → 동대문 사입의 밤 → 1992·1995 다섯 식구
       → 1997 힙합 양복 대박 → 2002 붉은 악마 티셔츠 대박 + 동타닷컴
[2막]  2003 공항 이별 → 기러기 아빠 → 2004 교수 → 2006 안경 → 2008 재회
[3막]  2019 딸의 결혼 → 2021 아들의 결혼 → 2023 인천대 의류학 박사 → 저서·연구소(AI Literacy Lab) → 2026.09 할아버지가 되다
[클라이맥스]  2026.12.14 마지막 강의, "응, 인정!", 기립박수
[에필로그]  빨간 신발로 '세 번째 문'을 넘는다
```

- **영상 22컷**, 약 2분 46초에 엔딩 카드를 더하면 약 3분 1초
- 톤: 실사 시네마틱 (한국 영화 색감, 35mm 필름)
- 연대별 색감
  - 90년대: 따뜻한 필름 그레인
  - 2000년대: 약간 차가운 디지털
  - 2020년대: 깨끗하고 밝게
- **시그니처 소품: 빨간 신발.** 패셔너블한 아버님의 상징으로 매 시대에 등장하고, 마지막 컷에서 문을 넘는 발로 마무리합니다.

---

## 1. 캐릭터 바이블

### 얼굴 일관성 준비 (가장 중요)
- 참조 이미지 3장: `dad_face_ref.jpg`(가족사진 얼굴), `dad_face_ref2.jpg`(강의 사진 얼굴), `dad_lecture_ref.jpg`(강의하는 모습, #19·#26–#29의 자세와 의상 참조). Higgsfield 이미지 생성 시 Reference/Character로 업로드하세요.
- **Soul ID**(캐릭터 학습)는 사진이 여러 장 필요합니다. 휴대폰 앨범이나 옛날 앨범 사진을 휴대폰으로 찍은 것이라도 **10장 이상** 모으면 정확도가 크게 올라갑니다.
- 젊은 시절(1990년대) 사진이 한 장이라도 있으면 그 시절 컷에 따로 참조로 쓰세요.

### 아버님 (1963.05.31생): 시기별로 그대로 붙여넣기

| 코드 | 시기 (나이) | 프롬프트 |
|---|---|---|
| `{DAD-90s}` | 1990–1999 (27–36세) | `Shin, a slim Korean man in his late 20s to early 30s, thick black hair slightly long for a man, covering the ears, soft side-swept bangs, gentle eyes, no glasses, fashionable: plain white t-shirt under an oversized stonewashed denim jacket, slim trousers, red sneakers, no floral or patterned shirt` |
| `{DAD-00s}` | 2002–2005 (39–42세) | `Shin, a slim Korean man around 40, thick black hair slightly long for a man, no glasses, stylish: solid-color shirt or knit with a tailored jacket, red sneakers, no floral or patterned shirt` |
| `{DAD-40s50s}` | 2006–2018 (43–55세) | `Shin, a slim Korean man in his 40s–50s, thick slightly long black hair, no glasses, stylish patterned shirt or smart jacket, red sneakers` |
| `{DAD-now}` | 2019–2026 (56–63세) | `Shin, a Korean man in his early 60s who looks much younger than his age, slim with a slight belly, thick voluminous jet-black hair slightly long for a man, covering the ears with full bangs, no grey, smooth youthful skin with almost no wrinkles, no glasses, warm gentle smile, stylish: dark wool coat or jacket, red scarf, plain white shirt, red sneakers` |

> 👓 **안경 규칙:** 아버님은 **일할 때만** 안경을 쓰십니다 (2006년부터).
> 책상, 컴퓨터, 서류 작업 컷에만 `wearing thin-frame reading glasses while working`을 붙이고, 강의·가족·야외 컷은 안경 없이 갑니다.
> 해당 컷: #20(2006 안경을 쓰다), #24+(연구소에서 노트북 작업 중일 때)

### 가족

| 코드 | 프롬프트 |
|---|---|
| `{MOM}` 어머니 (아버님의 아내) | `his wife, a kind Korean woman, short bob hair, warm bright smile` (현재 사진 기준 `round glasses`, 젊은 시절은 안경 없이) |
| `{GRANDMA}` 할머니 | `his mother, a small elderly Korean woman, short permed hair, elegant` |
| `{DAUGHTER}` 누나 (1992생) | `daughter, long wavy black hair` (나이는 컷마다 표기) |
| `{SON}` 아들 (1995생) | `son` (나이는 컷마다 표기) |

### 공통 스타일 (모든 이미지 프롬프트 끝에)
```
cinematic still, shot on 35mm film, Korean film cinematography, shallow depth of field, realistic, emotional, 16:9, no logos
```

### 장소 레퍼런스
- 이대 앞 골목은 보내주신 **2번, 3번 사진을 참조 이미지로 업로드**하세요.
- 핵심 디테일: 좁은 골목, 엉킨 전깃줄, 작은 옷가게들, 행거, 신발 진열대, 차양

---

## 2. 샷 리스트: 전 컷 영상 (22컷)
> **모든 컷을 영상으로 만듭니다.** 사진에 효과만 넣어 넘기는 컷은 없습니다.
> 이미지 컷이던 장면은 빼거나 다른 영상 컷에 합쳤습니다.
> - 빈 강의실 → V02에 합침
> - 안경 → V17에서 보여줌
> - 칠판 마지막 문장 → V21에 합침

### 프롤로그 · 2026.12.14
**V01 · 8s · 겨울 아침 캠퍼스** (구 #01)
- IMG: `Early winter morning on a Korean university campus, light snow, {DAD-now} walking alone along a path lined with bare trees, red sneakers stepping on fresh snow`
- VID: `slow tracking shot following his red sneakers through the snow, then tilt up to his calm face`
- CAM: Low tracking → Tilt Up
- 자막: **2026년 12월 14일**
**V02 · 6s · 눈을 감는다 (회상 전환)** (구 #03)
- IMG: `Empty lecture hall in morning sunlight, {DAD-now} standing alone at the podium in front of a chalkboard, dust in sunbeams`
- VID: `he looks around the empty seats, touches the desk, then closes his eyes and smiles faintly as the sunlight flares and washes the frame to white`
- CAM: Slow Push-in to close-up → 화이트 아웃
### 1990 · 이대 앞 E-space
**V03 · 8s · 가게 문을 열다** (구 #04)
- IMG: `1990, a narrow shopping alley near Ewha Womans University in Seoul, tangled power lines, small clothing shops with awnings, {DAD-90s} pulling up the metal shutter of his small boutique with a sign reading "E-space", next to a bright green shop, morning light` (2·3번 사진 참조)
- VID: `he rolls up the shutter, hangs a denim jacket on the rack outside, steps back and looks at his shop proudly`
- CAM: Medium wide, Slow Dolly In
- 자막: **1990 · 이대 앞 E-space**
**V04 · 8s · 새벽 2시 동대문** (구 #06)
- IMG: `early 1990s, 2 a.m. Dongdaemun wholesale market, neon lights, crowded aisles, porters with huge black plastic bundles, {DAD-90s} carrying big bags of clothes, notebook in hand`
- VID: `he weaves through the crowd, feels a fabric, haggles with a merchant, and writes a note`
- CAM: Tracking shot following him (FPV 느낌)
### 1992·1995 · 다섯 식구
**V05 · 8s · 다섯 식구의 저녁** (구 #09)
- IMG: `1996, small Korean apartment, family dinner at a low table on the floor: {DAD-90s}, {MOM}, {GRANDMA} in her 60s, a 4-year-old girl and a 1-year-old boy, warm light, steam from stew`
- VID: `the girl feeds her baby brother a spoon of rice, everyone laughs, Shin watches his family with quiet resolve`
- CAM: Static wide → Slow Push-in on Shin
- 자막: **"지켜야 할 다섯 식구가 생겼습니다"**
### 1997 · 힙합 양복
**V06 · 8s · 줄 선 10대들** (구 #10)
- IMG: `1997 Ewha alley, a long line of excited teenagers in front of E-space, inside racks of oversized late-90s K-pop style hip-hop suits in bold colors, {DAD-90s} in a sharp solid-color shirt handing a suit to a customer`
- VID: `teenagers cheer and hold up the oversized suits, Shin laughs and quickly restocks the racks`
- CAM: Handheld, energetic
- 자막: **1997 · 힙합 양복 대박**
- ⚠️ 실제 아이돌 얼굴은 넣지 않습니다. "K-pop style"이라는 분위기로만 표현합니다.
### 2002 · Be the Reds
**V07 · 8s · 빨간 티셔츠 산더미** (구 #12)
- IMG: `June 2002, Ewha alley, E-space overflowing with stacks of red "Be the Reds" T-shirts, a crowd of young people in red buying shirts, World Cup fever, {DAD-00s} wearing a red T-shirt and red sneakers handing out shirts`
- VID: `customers grab shirts, Shin quickly hands them out and takes cash, the crowd chants and claps`
- CAM: Wide → Fast Push-in
- 자막: **2002 · Be the Reds**
**V08 · 6s · 동타닷컴** (구 #14)
- IMG: `2002, late night at home, {DAD-00s} typing on a bulky CRT computer, a simple early-2000s web page with a wiki-style list about Dongdaemun markets on screen, notebook full of market notes beside the keyboard`
- VID: `he types fast, the page refreshes with a new entry, he leans back and smiles at the screen, the CRT glow flickers on his face`
- 자막: **dongta.com · "동대문의 모든 것"**
### 2003 · 이별
**V09 · 8s · 인천공항 출국장** (구 #15)
- IMG: `2003, Incheon airport departure gate, {DAD-00s} hugging {MOM}, his 11-year-old daughter and 8-year-old son, children crying, carry-on luggage`
- VID: `he hugs them tightly, kisses his daughter's forehead, ruffles his son's hair, forces a smile as they walk through the gate`
- CAM: Slow Orbit
- 자막: **2003**
**V10 · 8s · 유리창 너머** (구 #16)
- IMG: `{DAD-00s} alone behind a large airport window, a plane taking off, his reflection in the glass`
- VID: `the plane rises, he presses his palm on the glass, a tear rolls down, he wipes it quickly`
- CAM: Static → Slow Push-in
- 자막: **"더 넓은 세상을 위해, 눈물로 가족을 보냈습니다"**
**V11 · 8s · 기러기 아빠의 밤** (구 #18)
- IMG: `late night, {DAD-00s} eating instant noodles alone, a mid-2000s laptop with a webcam video call showing his wife and two kids in daylight abroad`
- VID: `kids wave on screen, he laughs, the call ends, the room goes silent, he looks at the dark screen`
- CAM: Slow Dolly Out
### 2004 · 교수
**V12 · 8s · 첫 강의** (구 #19)
- IMG: `2004 fashion design department classroom with mannequins and fabric samples, {DAD-00s} in a stylish jacket and red sneakers at the podium for the first time, a whiteboard with a hand-drawn business plan for a small fashion startup, fashion students watching`
- VID: `he nervously adjusts his collar, then starts speaking with passion, students begin taking notes`
- CAM: Crane Down
- 자막: **2004 · 신구대학교 패션디자인과**
- 강의 과목: 패션소자본창업, 글로벌패션비즈니스
### 2008 · 재회
**V13 · 8s · 입국장 재회** (구 #21)
- IMG: `2008, Incheon airport arrivals hall, {DAD-40s50s} holding flowers, a 16-year-old daughter and a 13-year-old son running toward him with suitcases, {MOM} behind them`
- VID: `the kids run into his arms, he lifts his son, hugs his daughter, his wife joins, they all cry and laugh`
- CAM: Slow motion, Orbit
- 자막: **2008 · 다시, 다섯 식구**
### 2019 · 딸의 결혼
**V14 · 8s · 딸의 결혼 (2019)** (구 #22)
- IMG: `2019, elegant wedding hall, {DAD-now} in a tuxedo with his daughter in a white wedding dress, arm in arm at the closed doors`
- VID: `doors open, light floods in, he pats her hand, they walk down the aisle, his eyes glisten`
- CAM: Dolly back in front of them
- 자막: **2019 · 딸을 보내며**
### 2021 · 아들의 결혼
**V15 · 6s · 아들의 결혼 (2021)** (구 #23)
- IMG: `2021, Korean wedding hall, {DAD-now} and {MOM} in hanbok seated as parents, their son in a tuxedo and his bride bowing deeply to them, Shin smiling with tears`
- VID: `the couple bows deeply, Shin nods and claps, his wife wipes a tear, he gently holds her hand`
- 자막: **2021 · 아들을 보내며**
### 2023 · 박사
**V16 · 8s · 의류학 박사 (2023)** (구 #24)
- IMG: `2023, {DAD-now} in a doctoral gown on a university graduation stage, receiving his doctoral diploma in clothing and textiles, proud smile, warm stage light, confetti`
- VID: `he receives the diploma, bows deeply, raises it slightly toward the audience with a shy proud smile, confetti falls`
- CAM: Wide → Push-in
- 자막: **2023 · 인천대학교 의류학과 박사**
**V17 · 6s · 책과 연구소** (구 #24+)
- IMG: `{DAD-now} wearing thin-frame reading glasses while working, in a modern lab-like studio teaching a small group of young fashion entrepreneurs how to use generative AI, laptops showing AI-generated fashion images, a shelf behind him with his own published book, Dongdaemun skyline visible through the window`
- VID: `he points at a screen, an AI fashion image appears, the entrepreneurs react with excitement, he says "응, 인정!" with a grin`
- 자막: **동대문패션클러스터연구소 · AI Literacy Lab 소장**
- 보조 자막 (선택): 저서 『재래시장에서 패션 네트워크로』
### 2026.09 · 할아버지
**V18 · 6s · 할아버지가 되다 (2026년 9월)** (구 #25)
- IMG: `{DAD-now} gently holding his baby granddaughter in a white dress and bonnet at her 100-day celebration, elegant table with flowers and rice cakes, his family around him` (가족사진 참조)
- VID: `the baby grabs his finger, he laughs softly, his eyes crinkle with joy, gently rocks her`
- 자막: **2026 · 할아버지가 되다**
### 클라이맥스 · 2026.12.14 마지막 강의
**V19 · 6s · 눈을 뜬다 (현재로)** (구 #26)
- IMG: `close-up of {DAD-now} in front of a chalkboard, same framing as #03`
- VID: `he opens his eyes, sound of a full room fades in, he turns toward the audience`
- CAM: Pull back → reveal
**V20 · 8s · 꽉 찬 강의실, "응, 인정!"** (구 #27)
- IMG: `packed lecture hall, {DAD-now} in a dark wool coat and red scarf giving his final lecture with a presentation clicker in hand, one hand gesturing, a projector screen beside him, a student raising a hand, everyone smiling` (`dad_lecture_ref.jpg` 참조)
- VID: `a student says something funny, Shin points at him and says with a grin "응, 인정!", the whole class bursts into laughter`
- CAM: Medium → Slow Pan across laughing students
- 말풍선 자막: **"응, 인정!"**
- AI 영상은 한국어 입모양과 음성이 어색하므로, **소리 없이 웃는 모습만** 만들고 "응, 인정!"은 자막으로 넣습니다.
**V21 · 10s · 기립박수** (구 #29)
- IMG: `all students standing and applauding, {DAD-now} at the front with hand over his heart, bowing deeply, flower bouquet on the desk`
- (V21 시작에 칠판에 "응, 인정! 그리고 도전!"이라고 쓰는 손을 짧게 보여줌. 글씨는 편집에서 자막으로 얹음)
- VID: `a wave of standing ovation spreads across the room, petals fall, he bows deeply, then straightens with tears and a smile`
- CAM: Crane Up / Wide reveal
- 자막: **2026. 12. 14 · 신구대학교 패션디자인과, 마지막 강의**
### 에필로그 · 세 번째 문
**V22 · 8s · 빨간 신발, 세 번째 문** (구 #31)
- IMG: `low-angle close-up of red sneakers standing before a tall open door glowing with warm golden light, dreamlike`
- VID: `the red sneakers step forward over the threshold into the light, the frame fills with golden glow`
- CAM: Low Dolly In → 화이트 아웃
- 자막: **"이제, 세 번째 문을 엽니다"**

**영상 합계: 166초 (2분 46초)**, 엔딩 카드 15초를 더하면 약 3분 1초

### 엔딩 카드 (4:05–4:20), Higgsfield 아님 (편집)
```
신용남 교수님
1990 — 2026
그동안 정말 수고 많으셨습니다
당신의 제3막을 진심으로 응원합니다
                    "응, 인정!"
사랑하는 아버지께 · 가족 일동
```

---

## 3. 크레딧 계획 (스타터, 한 번에 끝내기)
- **영상 22컷은 전부 생성합니다.** 크레딧이 모자라면 컷을 이미지로 바꾸지 않고, 아래처럼 **길이나 컷 수를 줄입니다.**
  1. 8–10초 컷을 **5초**로 줄이기 (총 약 2분 10초)
  2. 그래도 부족하면 V08(동타닷컴) → V17(연구소) → V15(아들 결혼) → V11(기러기 아빠) 순으로 컷을 빼기 (영상 18컷)
  3. 크레딧 충전(Top-up)이 가능하면 그게 가장 확실합니다.
- 진행 순서: 컷마다 **첫 프레임 이미지 1장** 생성 → 제가 확인 → 영상 1회 생성 (얼굴이 깨진 경우만 1회 재생성)
- 재생성용으로 크레딧 15%는 남겨둡니다.
- 자막, 음악, 엔딩 카드, 합치기는 Higgsfield 크레딧 없이 제가 처리합니다.

### 실제 견적 (2026-12-14, 잔액 280크레딧)
| 항목 | 모델 | 단가 |
|---|---|---|
| 첫 프레임 이미지 | gpt_image_2_6 (16:9) | 1크레딧 |
| 영상 (메인) | cinematic_studio_video_v2, std, 8초, 소리 없음 | 8크레딧 |
| 영상 (감정 컷 대안) | minimax_hailuo 2.3, 6초, 768p | 6크레딧 |
| (참고) Cinema Studio v2 pro, 8초 | | 12크레딧 |
| (참고) Seedance 2.5, 720p, 8초 | | 56크레딧 |

예상 사용량: 이미지 약 32 + 영상 약 176 = **약 208**, 예비 약 72
