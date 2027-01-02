---
name: ui
description: |
  웹 UI를 설계·구현할 때 "AI 티 안 나는" 고급 프론트엔드 결과를 내기 위한 디자인 취향 하네스.
  React·Tailwind·Zustand 스택에 특화(다른 스택도 적용 가능). 대시보드·관제·SaaS 내부화면·랜딩 등
  화면을 만들거나 다시 디자인할 때, 색/그림자/타이포/레이아웃/모션을 정할 때, "디자인이 밋밋하다/
  AI스럽다·지저분하다"를 고칠 때(기존 화면은 찍고-재고-3개만 고치는 감사 절차), 차트를 고르고 구성할 때,
  완성한 화면을 자동 검사(ui-check: 폭별 스크린샷 + 겹침·잘림·어긋남·가로 스크롤·밀림을 이름으로 판정)할 때 사용. 프로젝트별로 밀도·모션 "dial"을 정하고, 디자인 기준을 DESIGN.md 한 장에 고정하며
  (제품에 맞춰 자유롭게 정함, 정해진 사이트를 본뜨지 않음), 하드룰과 anti-slop을 강제한다.
  Godot 모바일 게임 UI(Control·Theme·노치·터치, 폰 해상도 스크린샷 확인)도 다룬다.
  Windows·macOS 데스크톱 앱(WinForms·WPF·Win32) 화면 자동 검사(desk-check: agent-desktop 으로 창 사진 + 접근성 나무 →
  창 밖·겹침·이름 없음·바뀌는 자동화 ID·오류 창을 이름으로 판정, 흐름 JSON 으로 누르기·넣기·값 확인)도 맡는다.
  화면 글·숫자가 내용을 이해한 것처럼 읽히는지 보는 의미 패스, 구현 전 Chrome modern-web-guidance 검색도 맡는다.
  MengTo/Skills의 design-taste-frontend를 이식·일반화. dev:build의 BUILD·REVIEW가 참조.
metadata:
  version: "0.11.2"
  updated: "2027-01-02"
---

# Frontend Design Taste (프론트엔드 디자인 취향)

**목표: 어느 서비스든 "기본 템플릿 티" 안 나는, 의도된 고급 UI를 내는 것.**

한 벌의 dial + 프로파일 + 하드룰로, 대시보드부터 랜딩까지 일관된 취향을 강제한다.
구체 토큰(그림자·상태색·폰트·룩업맵)은 `references/tokens.md`에 있다.

## Use When (언제)

- 새 화면/컴포넌트를 만들거나 기존 UI를 다시 디자인할 때
- 색·그림자·타이포·간격·레이아웃·모션을 정해야 할 때
- "밋밋하다 / AI가 만든 것 같다 / 정보가 안 읽힌다 / 지저분하다"를 고칠 때 — 이미 있는 화면이면 아래 "기존 화면 개선"부터
- `dev:build`의 BUILD·REVIEW에서 프론트가 포함될 때 (자동 참조)

## 1. Dial 정하기 (프로젝트 시작 시 한 번)

세 축을 1~10으로 고정한다. **애매하면 사용자에게 한 번만 묻는다**(어떤 성격의 화면인가).

- **VISUAL_DENSITY** — 1 미술관(여백 최대) ↔ 10 조종석(데이터 최대 밀집)
- **MOTION_INTENSITY** — 1 정적 ↔ 10 시네마틱
- **DESIGN_VARIANCE** — 1 대칭·체계적 ↔ 10 파격·표현적

## 2. 프로파일 (프리셋 — 여기서 골라 시작)

| 프로파일 | DENSITY | MOTION | VARIANCE | 언제 |
|---|---|---|---|---|
| **관제/대시보드** (SCADA·텔레메트리·admin) | **8** | **2** | 3 | 실시간 데이터·모니터링·표·차트 위주 |
| **제품/앱 UI** (SaaS 내부 화면) | 5 | 4 | 4 | 폼·리스트·설정·업무 흐름 |
| **마케팅/랜딩** | 3 | 6 | 6 | 소개·전환 유도·스토리텔링 |

> NEUROS/SiWeb 같은 관제 화면 = **관제/대시보드 프로파일**이 기본. 아래 "Cockpit 모드" 규칙이 걸린다.

### 디자인 기준 — DESIGN.md (프로파일 다음, 코드 전에)

색·서체·반경·그림자·컴포넌트 모양을 화면마다 즉석에서 정하지 않고 문서 한 장에 고정한다. 즉석으로 정하면 화면마다 달라지고 기본값으로 흘러 AI 티가 난다.

1. 프로젝트 루트에 `DESIGN.md`가 있으면 그것을 따른다.
2. 없을 때:
   - 기존 화면을 고치는 작업이고 이미 테마 토큰(CSS 변수 등)이 있으면 그 토큰이 기준이다. DESIGN.md를 새로 들이지 않는다(화면 전체가 바뀐다).
   - 새 화면·새 프로젝트이거나 사용자가 "다시 디자인"을 원하면 이 제품에 맞는 모습을 **자유롭게 정한다**. 아래 「방향 다섯 줄」을 먼저 정하고, 거기서 나온 색·서체·반경·간격·컴포넌트 모양을 `DESIGN.md`로 직접 쓴다. 정해진 사이트 목록에서 고르지 않는다 — 같은 목록에서 출발하면 제품마다 비슷해진다(사용자 2026-12-24 「디자인 자유롭게 하고」).
     사용자가 사이트를 지정했거나 「○○처럼」이라고 했을 때만 `references/design-md.md`로 그 문서를 받아 고쳐 쓴다. 정한 방향은 한 줄로 알린다. 묻는 것은 정말 애매할 때만, dial 질문과 한 번에.
3. 우선순위: 기능 하드룰(레이아웃·숫자 정렬·빈/로딩/에러 상태·퍼지 안전·성능·폰 가로 스크롤) > DESIGN.md > `references/tokens.md`.
   색·서체 취향 하드룰(세리프·순수 검정·글로우)이 DESIGN.md와 부딪히면 DESIGN.md를 따른다. 단, 데이터 표·지표 숫자 영역은 산세리프와 `tabular-nums`를 지킨다(모노는 ID·코드·좌표에만).

### 화면 패턴과 레퍼런스 (DESIGN.md 다음, 화면마다)

DESIGN.md는 "어떻게 보이나"(색·서체)를 정하고, 이 단계는 "무엇을 어디에 얼마나 두고 무엇을 숨기나"(정보 구조)를 정한다. 토큰이 좋아도 정보 구조가 틀리면 "숫자만 늘어놓아 모르겠다"가 된다.

1. `references/patterns/README.md` 표에서 만들 화면에 맞는 패턴 파일 2~3개를 골라 읽고, 그 "규칙(측정 가능)"을 체크리스트로 쓴다.
2. 같은 일을 하는 실제 제품 화면 2~3개를 본다. 출처는 `references/patterns/sources.md`(무료·약관 확인). SaaSUI.design MCP가 연결돼 있으면 한 단어로 검색한다. 이미지는 저장하지 않고 링크·관찰만 남긴다.
3. 화면마다 **결정 근거** 몇 줄을 DESIGN.md(없으면 SPEC)에 남긴다: 빌린 패턴·레퍼런스 · 왜(위계·가독성·과업) · 버린 대안. 다음 수정이 근거 없이 흔들리지 않게 한다.
   새 화면·「다시 디자인」이면 같은 자리에 **방향 다섯 줄**도 둔다(unslop 「Direction」): 제품(누가 무엇을 판단하나) · 성격 낱말 셋(clean·modern·sleek·minimal·premium 금지) · 세계(이 분야 실물에서 빌린 재료) · 모먼트(풍부한 색을 쓸 한두 곳) · 시그니처(이 제품만의 작은 표시 하나, 한 곳에서만). 묻지 않고 정해 한 줄로 알린다.
4. "다시 디자인"·L 등급의 핵심 화면은 2안을 나란히(Artifact 또는 로컬 페이지) 보여 고르게 한다. 그 밖에는 하지 않는다.
5. 차트가 있으면 `references/patterns/charts.md`(종류·겹치기·빈 구간)를 읽는다. 이 환경에 `dataviz` 스킬이 있으면 색·마크 규격은 그 스킬을 먼저 읽는다.

### 기존 화면 개선 (사용자가 "엉망·지저분·AI 같다"고 한 이미 있는 화면)

새로 짜지 않고 `references/audit.md` 절차를 따른다: 1440·390 스크린샷 → 패스(1초·실눈·시작선·간격·글자·색·차트·충돌·반복·모션) → **상위 문제 3개**(원인이 같은 것은 하나로 셈) 기록·수정(위계 → 구성 → 글자 → 색 → 상태 → 모션 순) → 다시 찍기, **최대 3라운드**(사용자가 다 고치라고 했으면 남은 것이 없을 때까지).
스택·라우트·API 필드명·요소 id·테스트 셀렉터는 요청 없이 바꾸지 않는다. 한 번에 전부 뜯어고치면 기능이 깨지고 무엇이 나아졌는지 말할 수 없다.

## 3. 하드룰

각 줄은 이유가 있다. 이유가 사라지면 룰도 지운다.

### 레이아웃
- 전체 높이는 `min-h-[100dvh]` — `h-screen`은 모바일 주소창 높이를 빼지 못해 잘린다.
- 다열 레이아웃은 CSS Grid (`grid grid-cols-1 md:grid-cols-3 gap-6`) — flex 퍼센트 계산은 gap과 합쳐지면 줄바꿈이 깨진다.
- 읽는 화면(문서·폼·설정)은 컨테이너로 폭을 잡는다 (`max-w-7xl mx-auto`). 목록+지도+상세 같은 앱 셸은 전폭 패널로 나눈다 — 가운데 1200px에 가두면 지도·표가 좁아진다(taste-skill `layout.md`).
- 간격은 4px 격자 위에만(`mt-[13px]` 같은 한 번 쓰는 값 금지). 같은 것은 같은 크기 — 목록 행 높이·간격 하나, 형제 카드 패딩 하나(unslop §1).
- 간격: 관련 요소는 가깝게, 패널·섹션 사이 간격은 그 안의 어떤 간격보다 크게, 제목 위 간격은 아래의 2배 이상. 패널마다 텍스트 시작선(왼쪽 x)은 3개 이하, 나란한 카드의 같은 역할 요소(제목·가격·배지)는 같은 높이에 — "지저분하다"의 가장 흔한 원인이 간격·정렬 불균형이다.
- flex·grid 자식 텍스트·차트 컨테이너는 `min-width: 0`, 긴 이름은 `overflow-wrap: anywhere`(`break-all` 금지) — 긴 한글 이름·SVG가 폰 가로 스크롤을 만든다(ui-ux-pro-max ux #111).
- 늦게 오는 데이터(차트·점수·배지) 자리는 높이를 미리 잡는다 — 그려지며 아래를 밀면 화면이 흔들린다(ux #19).

### 타이포그래피
- 대시보드·소프트웨어 UI는 산세리프 페어링 (`Geist`+`Geist Mono`, `Satoshi`+`JetBrains Mono` 등 — `references/tokens.md`). 세리프는 데이터 화면에서 판독성이 떨어진다.
- 표·지표·차트 숫자는 `font-variant-numeric: tabular-nums`(Tailwind `tabular-nums`) — 자릿수가 정렬돼야 읽힌다. 모노 서체는 ID·코드·좌표에만 — 한글 본문 옆 모노 숫자는 폭·굵기가 어긋난다(2026-10-14 개정, 이전엔 숫자 전부 모노).
- 한 화면 글자 크기는 5개 이하 — 그보다 많으면 전부 중간 크기라 위계가 사라진다(taste-skill `critique.md` 패스 6).
- 굵기는 400·500, 드물게 600까지. 위계는 크기와 색으로 만든다. 작은 글자에 음수 자간, 강조에 기울임을 쓰지 않는다(unslop §5).
- 숫자 형식(자릿수 구분·소수 자리·단위 축약 「만」「억」「㎡」)은 화면 전체에서 하나로 맞춘다 — 같은 값이 카드마다 다른 꼴이면 사용자가 다른 값으로 읽는다.
- H1은 화면 역할에 맞는 크기로, 폰트 하나에 기대지 않는다 (기본값 `Inter` 하나로 전체를 덮으면 템플릿 티가 난다).

### 정보 구조 (근거: `references/patterns/` — 2026-10 실제 사용자 지적에서)
- **배치보다 의미가 먼저.** 판단에 쓰는 값(지표·점수·비율·판정)마다 의미 표(이 값으로 무엇을 판단하나 → 무엇과 비교하나 → 좋다/나쁘다 기준 → 출처)가 있어야 한다. 비교 기준이 없는 지표는 기준을 찾거나 「기준 없음」으로 두고, 무엇을 뜻하는지 이름을 붙인다. **전화번호·이름·주소·날짜·메모·번호처럼 보고 바로 쓰는 값은 의미 표 없이 그대로 보인다.** 사용자가 넣은 값이나 이미 화면에 있던 값은 묻지 않고 빼지 않는다(사용자 2026-12-24 「전화번호 같은 값은 남겨서」). 내가 새로 지어낸 뜻 없는 점수만 뺀다. 의미 표 없이 레이아웃·색·컴포넌트를 다듬으면 "데이터를 나열한 수준"이 된다(2026-10-14 실사례: 블록 23줄 나열, 뜻 없는 점수).
- 지표·판정 묶음은 맨 위에 **결론 1줄**(충족/미달 + 이유) — 결론 없이 숫자만 나열하면 사용자가 판단을 대신해야 한다.
- 값은 **기준 대비**로 보인다: 값 · 기준선 · 여유/부족 차이를 한 줄(불릿 차트 등). 색만으로 상태를 말하지 않는다(WCAG 1.4.1).
- 설명·근거·계산식·정의는 **기본 접힘**(공개 단계 최대 2). 기본으로 보이는 것은 결론·값·상태.
- 핵심 화면(지도·차트)은 위 띠·배너에 밀리지 않는다: 배너는 페이지당 1개·2줄, 항목 상태는 배지, 지도·차트 위 라벨·범례는 구석 작은 카드.
- **내용을 이해한 화면**(2026-11-17 실사례 — 부동산 블록 카드를 사용자가 「AI가 내용을 이해 못 하고 만든 느낌」이라 함, Codex 의미 점검 `references/audit.md` 의미 패스). 두 외부 자료(unslop·modern-web-guidance)는 이 문제를 다루지 않는다:
  - **한 낱말은 한 질문만 맡는다.** 의미 표에 「답하는 질문」 칸을 둔다. 한 라벨(「사업성」)이 둘 이상의 질문(법정 요건 충족 / 진행된 곳과 닮음 / 수익 여지)을 덮으면 이름과 묶음을 나눈다.
  - **의미 표에 「기준 종류」 칸을 둔다: 규정 문턱 / 비교 집단 분포 / 가정 추정.** 합격 기호(○△✕)와 초록은 규정 문턱에만 쓴다. 비교값은 「진행 구역 가운데 57%」처럼 위치로 쓴다. 추정값은 「가정」을 밝히고 합격색을 쓰지 않는다.
  - **비율에는 분모와 분류 기준을 붙인다.** 분류 기준이 다른 비율(「반대 쪽 땅 3%」 대 「상가 땅 56%」)을 한 줄·한 원그래프·나란한 칸에 두지 않는다. 내보내기 전에 「모순처럼 보이는 쌍」 목록을 만들고, 쌍마다 값 바로 옆 한 줄 해명을 붙이거나 둘을 떨어뜨린다.
  - **모델 추정·집단 통계를 사실이나 개별 예측의 이름으로 부르지 않는다.** 분양 자격 추정을 「찬성/반대」로, 비교 집단 비율을 「이 블록의 확률」로 쓰지 않는다.
  - **결론과 반대 신호가 한 화면에 같이 보이면 결론 실패다**(「낮음」 옆 초록 ○, 「위험 낮음」 옆 「점수 낮음」). 결론은 사용자가 할 행동(「보류하세요」)으로 쓰고, 다음 줄에 가장 큰 이유 하나를 값·비교와 함께 쓴다.

### Cockpit 모드 (VISUAL_DENSITY ≥ 8)
- 작은 패딩, 1px 선(`border-t`/`divide-y`)과 여백으로 논리 그룹화. 카드 박스는 z-index로 띄울 실제 이유가 있을 때만 — 박스가 겹치면 밀도가 죽는다.
- 지표는 박스에 가두지 않고 촘촘히 배치한다.
- 쉬는 상태 요소에는 그림자를 쓰지 않는다. 표면은 배경 색조 단계로 구분하고, 그림자는 떠 있는 메뉴·모달·지도 위 카드에만.

### 색 & 테마
- 무채색은 Zinc-950 계열 — 순수 `#000000`은 대비가 과해 눈이 피로하다.
- 글로우·그라디언트는 강조 한 곳에만.
- 풍부한 색은 내용의 한두 곳(데이터 앱은 지도·메인 차트)에만 둔다. 배경·보조 버튼·테두리·라벨은 무채색으로 조용히(unslop 「moment」).
- 강조색은 한 화면에 1개, 주요 행동 1곳 + 디테일 1곳. 상태색(통과·주의·위험)·증감색은 강조색과 별개 쌍. 본문 글자·숫자는 진한 잉크, 회색은 보조 라벨에만, 회색 계열은 1종 — 점수 막대·배지·차트 선이 저마다 색을 쓰면 어디를 볼지 사라진다.
- 프로젝트에 CSS 변수 테마가 있으면 하드코드 색 대신 그 토큰을 쓴다 (예: NEUROS는 `var(--color-*)` + `data-theme` 다크/라이트).
- 상태색(정상/경고/위험/정보)은 `references/tokens.md`의 의미쌍.

### 상태 관리 (Zustand/React)
- 격리된 UI 상태는 로컬 `useState`/`useReducer`. 전역 상태는 깊은 prop-drilling을 피할 때만 — 그 외의 전역은 렌더 범위를 넓혀 성능과 추적성을 해친다.

### 의존성 & Tailwind 버전
- 라이브러리(`framer-motion`·`lucide-react`·`zustand` 등)는 import 전에 `package.json`에 있는지 확인한다 — 없는 패키지를 가정한 import는 빌드가 깨진다.
- Tailwind 버전은 `package.json`에서 먼저 확인한다. v3 프로젝트에 v4 문법은 동작하지 않고, v4는 `postcss.config.js`에 `@tailwindcss/postcss`(또는 Vite 플러그인)를 쓴다.

### 모션 & 성능
- 수치·쓰는 곳은 `references/motion.md`(MOTION dial별 duration·easing, Carbon·M3 근거). 제품·관제 화면은 사용자 동작에 대한 응답 모션만, 랜딩만 페이지 로드 오케스트레이션 1회.
- `prefers-reduced-motion`이면 이동·패럴랙스·자동재생을 끄고 opacity·색만 남긴다(WCAG 2.3.3). 5초 넘는 자동 움직임·자동 갱신에는 일시정지(WCAG 2.2.2).
- 움직임은 `transform`/`opacity`로 한다. 색 전환과 짧은 접기(`grid-template-rows`)는 된다 — `top/left/width/height`는 매 프레임 리플로우를 일으킨다.
- grain/noise는 `fixed … pointer-events-none` 레이어에만.
- z-index는 소수의 단계로 관리한다 (`z-50` 남발은 겹침 버그의 원인). 스크롤 감지는 `IntersectionObserver`. `useEffect`는 cleanup을 반환한다.

## 4. AI 티가 나는 것과 대신 쓸 것

| AI 티 | 대신 |
|---|---|
| "John Doe" / "Acme" / `99.99%` 같은 가짜 데이터 | 도메인에 맞는 유기적 값 (`47.2%`, `18 of 43`) |
| "Elevate/Seamless/Unleash", "직관적인", "간편한" 같은 필러 카피 | 구체적 동사와 대상 |
| `"text-" + color` 동적 클래스명 (Tailwind 퍼지 시 사라진다) | 룩업맵 (`references/tokens.md`) |
| 정상 상태만 있는 화면 | 빈 / 로딩 / 에러 / (실시간이면) stale 상태까지 구현 — 관제 데이터는 끊긴다 |
| 크림 배경 + 세리프 + 테라코타, 장식 그라디언트 배경 (Anthropic 공식 스킬이 꼽은 AI 티) | DESIGN.md 팔레트. 배경 한 레이어는 랜딩(VARIANCE ≥ 6) 히어로에만 |
| ALL-CAPS 아이브로, `A · B · C` 나열, 버튼 끝 `→`, 순서도 아닌데 01/02/03 번호 | 평범한 문장형 라벨, 번호는 실제 순서에만 |
| 모든 카드 같은 반경·같은 회색 그림자, 모든 섹션 fade+slide-up·모든 카드 hover | 위계에 따라 다르게, 모션은 동작 응답만(`references/motion.md`) |
| "제출/확인" 버튼, 사과형 오류("죄송합니다") | 일어나는 일 그대로("변경 저장"), 오류는 원인+해결 |
| 숫자·문장 나열로 끝나는 판정·지표 화면 | 결론 1줄 + 기준 대비 막대 + 근거 접기(`references/patterns/verdict-score-report.md`) |
| 제목에서 한 단어만 색·기울임, 검정 바탕 + 형광 초록·주홍 강조 하나 (공식 스킬 2026-12-23판) | 제목은 한 색으로 크기·굵기만. 강조색은 제품·DESIGN.md에서 |
| 출처 없는 「10,000+ 팀이 사용」, 「✨ 새 기능」 배지 | 확인한 숫자와 출처, 없으면 뺀다 |
| 이모지를 아이콘·라벨 장식으로 | 선 아이콘 한 벌을 한 크기·한 굵기로, 색은 그 글자 역할 색. 범주 색은 작은 점(unslop §3) |
| 모든 요소가 알약 모양, 안팎 반경이 같음 | 안쪽 반경 = 바깥 반경 − 사이 패딩(최소 4)(`references/tokens.md`) |
| 같은 크기 차트 두 개, 지표 카드마다 채우기용 스파크라인 | 메인 차트 하나만 크게, 나머지는 작고 다른 꼴(가는 막대 순위 목록·짧은 표). 지표 카드는 라벨·숫자·비교 붙은 변화만 |
| 모달·팝오버·툴팁·고정 머리를 JS 라이브러리로 손수 | 플랫폼 기능(`<dialog>`·popover·anchor positioning·`details`) — 구현 전 modern-web-guidance 검색(6절) |

> 정성 표현("토스처럼", "고급스럽게")이 요구사항에 있으면 **측정 가능 기준으로 변환**한 뒤 진행.

## 5. Pre-Flight Check (완료 선언 전)

### 자동 검사 먼저 — `scripts/ui-check.mjs`

화면이 괜찮은지를 내 눈으로만 판정하지 않는다. 스크립트가 1440·390 폭으로 찍고, 화면을 재서 결함을 이름으로 내고, 종료 코드로 판정한다(stageshow `film.mjs --gate` 방식).

```bash
node "${CLAUDE_PLUGIN_ROOT}/skills/ui/scripts/ui-check.mjs" http://localhost:5173/<화면> --out shots
# 끝 줄 「ui-check passed」(종료 0) 또는 「ui-check failed」(종료 1). 2 = Playwright·브라우저·페이지 문제.
# Playwright 가 없다고 하면: npx -y -p playwright node "<같은 경로>/ui-check.mjs" <URL>
```
- **실패**: `h-scroll`(폰 가로 스크롤) · `overlap`(글자 겹침) · `clipped`(말줄임 없이 잘린 글자) · `near-aligned`(시작선 1~4px 어긋남) · `unit-wrapped`(숫자와 단위가 두 줄) · `layout-shift`(그려진 뒤 밀림, CLS > 0.1) · `font-sizes` 8종 이상.
  **경고**: `font-sizes` 6~7종 · `start-lines`(패널당 시작선 4개 이상) · `uneven-inset`(버튼 좌우 여백 다름) · `mixed-icons`(속 찬 아이콘·선 아이콘 섞임).
- 스크롤로 장면이 바뀌는 페이지는 전체 한 장 사진으로 고장이 안 보인다. 1440·390 폭에서 스크롤 0·25·50·75·100% 지점을 각각 찍는다. 고정된 구간 안에서 이웃한 두 장이 같으면 장면이 멈춘 것인지 본다.
- 일부러 그런 줄이라고 생각되면 그림을 다시 본다. 그래도 맞으면 그 요소에 `data-ui-check-ignore`를 달고, 끝 보고에 그 줄과 이유를 적는다. 요소를 숨기거나 지워 줄을 없애지 않는다.
- 통과는 필요조건일 뿐이다. 스크린샷(`shots/*-1440.png`, `*-390.png`)은 여전히 Read로 열어 아래 항목을 본다.
- 랜딩의 일부러 잘라 보인 제품 그림은 `--ignore '<그 그림 선택자>'`로 뺀다(공개 사이트 측정에서 실패는 이것뿐이었다 — 2026-11-04, 업무 화면 6개는 실패 0).
- 기능마다 그 화면의 명령을 프로젝트 확인 묶음(`qa`)에 한 줄씩 더한다(dev:build VERIFY).

### 데스크톱 앱 — `scripts/desk-check.py` (agent-desktop)

웹이 아닌 데스크톱 앱(WinForms·WPF·Win32·macOS 앱)은 같은 일을 이 스크립트가 한다. [agent-desktop](https://github.com/vercel-labs/agent-desktop)(Vercel Labs, Apache-2.0)으로 창마다 접근성 나무와 사진을 받아 재고, 종료 코드로 판정한다. 진짜 마우스·키보드를 쓰지 않아 사용자 화면을 빼앗지 않는다.

```bash
npm install -g agent-desktop                      # 한 번(개발 PC)
python "${CLAUDE_PLUGIN_ROOT}/skills/ui/scripts/desk-check.py" --app MyApp.exe --out shots          # 떠 있는 앱
python "<같은 경로>" --launch C:\app\MyApp.exe --cwd C:\app --flow qa/login.json --out shots     # 띄우고 흐름 돌리고 닫기
# 끝 줄 「desk-check passed」(종료 0) / 「desk-check failed」(1). 2 = agent-desktop·앱 문제.
```
- **실패**: `error-dialog`(창 제목에 오류·예외, 「처리되지 않은 예외」 문구) · `outside-window`(누르는 요소가 창 밖) · `overlap`(같은 칸의 누르는 요소끼리 30% 넘게 겹침) · `flow`(흐름 단계가 요소를 못 찾거나 값이 다름).
  **경고**: `clipped-by-parent`(담는 칸 밖으로 나감) · `no-name`(이름 없는 단추·칸 — 화면 읽기·자동 시험이 못 고른다) · `unstable-id`(자동화 ID 가 창 번호라 실행마다 바뀜 — WinForms 면 컨트롤 `Name` 을 준다) · `tiny-target`(12px 미만).
- 흐름 파일은 JSON 목록이다: `{"click":"button:로그인"}` `{"set":"textfield:아이디","value":"x"}` `{"wait":"statictext:접속됨","timeout":15}` `{"gone":"window:불러오는 중"}` `{"expect":"textfield:상태","value":"정상"}` `{"shot":"로그인 뒤"}` `{"sleep":500}`. 고르개는 「역할:이름 일부」. 단계마다 오류 창을 본다. 돈·보내기·지우기처럼 되돌리기 어려운 단추는 흐름에 넣지 않는다(문자 보내기 단추 등).
- **기능마다 그 화면의 흐름 파일을 프로젝트 `qa/` 에 하나씩 더해** 다음 바퀴의 회귀 검사로 남긴다(웹 `qa` 묶음과 같다). 흐름이 고르는 이름이 바뀌면 그 화면을 바꾼 것이다.
- **앱을 따로 만든 데스크톱(시험용 숨은 데스크톱)에서 띄웠으면** desk-check 도 그 데스크톱에서 띄운다 — 기본 화면에선 다른 데스크톱 창이 안 보인다. 자식 프로세스는 부모의 데스크톱을 물려받으므로 그 데스크톱에서 `python desk-check.py …` 를 한 번 띄우면 된다(예: DeviceAgent `tools/testenv/adesk.py exec`).
- 앱이 화면을 그리느라 바쁘면 `APP_UNRESPONSIVE` 가 난다 → 스크립트가 6번 다시 시도한다. 누르기는 한 번에 수 초 걸릴 수 있다(DevExpress 리본 7초). 시간 측정은 이 도구로 하지 않는다 — 앱 안 탐침·로그가 맡는다.
- **거짓 경보**: DevExpress 리본은 실행 모드에서 숨긴 단추도 보이는 단추와 같은 자리로 알려 `overlap` 이 난다(숨김 표시도, `is visible` 도 참). 사진으로 안 보이는 단추임을 확인한 뒤 `--ignore "^(새파일|저장)$"` 처럼 이름으로 빼고, 끝 보고에 그 이름과 이유를 적는다. 같은 종류가 통째로 감싸는 겉·속 칸(DevExpress 입력 칸)은 스크립트가 알아서 겹침에서 뺀다.
- DevExpress 같은 그린 컨트롤은 화면 자동화 「누르기」를 거절할 수 있다. 그때는 그 프로젝트의 기존 조작 스크립트(창 메시지 직접 보내기 등)를 쓰고, desk-check 는 찍기·판정만 한다. Electron 앱은 화면 안이 웹이라 `ui-check.mjs` 가 더 잘 잰다(`agent-desktop launch <앱> --cdp` 로 연 주소에 붙인다).
- 통과는 필요조건일 뿐이다. `shots/*.png` 를 Read 로 열어 본다.

### 되풀이 결함 — 넘기기 전에 이것부터

| 결함 | 실제 사례 | 막는 곳 |
|---|---|---|
| 세로축 값·단위 없는 차트 | 2026-10-14 시세 차트(리뷰 통과) | 아래 차트 항목, `patterns/charts.md` |
| 값을 뜻 없이 나열(블록 23줄) | 2026-10-14 | 3절 정보 구조 「의미 표」 |
| 뜻 없는 점수(「참고 점수」) | 2026-10-14 | 3절 「결론 1줄」·「기준 대비」 |
| 폰 가로 스크롤 · 늦게 온 데이터가 아래를 밂 · 잘린 글자 | 흔한 고장(ux-guidelines #111·#19) | `ui-check` 실패 줄 |

### 넘길 때 적는 세 줄 (끝 보고나 SPEC에)

```
따른 기준: <DESIGN.md·패턴 파일·레퍼런스 화면·modern-web-guidance 안내서 id> (지킨 것 / 바꾼 것)
ui-check: <폭별 결과, 넘긴 경고와 이유>
확인하지 않은 것: <찍지 않은 상태·폭·흐름 — 없으면 「없음」>
```
「확인하지 않은 것」을 비우지 않는다. 안 본 것을 말해야 다음 사람이 거기부터 본다(stageshow `REHEARSAL.md` 「Not checked」).

### 체크리스트

- [ ] `ui-check`가 「passed」인가? 넘긴 경고마다 이유를 적었나?
- [ ] 빈/로딩/에러(+실시간이면 stale) 상태가 모두 있나?
- [ ] 데이터가 채우는 화면이면 나쁜 데이터(긴 이름·빈 값·0건·1건·큰 수)로도 `ui-check`를 돌렸나(`references/worst-data.md`)?
- [ ] 모바일에서 접히나(반응형 보장)? `ui-check`가 찍은 390 스크린샷을 Read로 봤나?
- [ ] DESIGN.md가 있으면 그 색·서체·반경·컴포넌트 토큰을 썼나? 문서의 Don't를 어기지 않았나? 브랜드 로고·이름·전용 서체가 남지 않았나?
- [ ] 숫자는 `tabular-nums`인가(모노는 ID·코드만)? 데이터 표·지표에 세리프를 안 썼나? 글자 크기 5개 이하인가?
- [ ] 강조색이 주요 행동 1곳 + 디테일 1곳뿐인가? 상태색과 섞이지 않았나?
- [ ] 차트가 있으면 `patterns/charts.md` 체크(점 4개 미만은 숫자로·겹친 보조 계열은 아래·옅게·빈 구간 끊기·표 보기)를 돌았나? **세로축에 값 눈금과 단위(예: 만원/㎡)가 보이나** — 축 없는 선은 차트가 아니다. 스크린샷을 Read로 열어 눈으로 확인했나?
- [ ] 지표·점수·비율·판정이 의미 표에 있나(3절 정보 구조)? 전화번호·주소처럼 바로 쓰는 값이나 원래 있던 값이 빠지지 않았나? 눈가린 점검(dev:build 공통 4)에서 "이 화면으로 판단할 수 있다"가 나왔나?
- [ ] 의미 패스를 돌았나(`references/audit.md`)? 라벨 하나가 질문 하나만 맡나? ○△✕·초록이 규정 문턱에만 쓰였나? 「모순처럼 보이는 쌍」마다 값 옆 해명이 있나?
- [ ] 템플릿 검사: 도메인 낱말(구역·노후도·분담금)을 다른 제품 이름으로 바꿔도 화면이 성립하면 아직 템플릿이다(unslop Checklist).
- [ ] 표 행의 머리·쓰는 중인 값·선택·키보드 포커스가 서로 구별되나?
- [ ] 늦게 오는 데이터 자리의 높이를 잡아 화면이 밀리지 않나? flex·grid 자식에 `min-width: 0`이 있나?
- [ ] 기존 화면 개선이었다면 전후 스크린샷이 있고, 라운드마다 상위 3개(같은 원인은 하나로)를 고쳤나(`references/audit.md`)?
- [ ] 색이 테마 토큰(하드코드 아님)인가? 순수 #000·네온을 안 썼나(DESIGN.md가 정한 색은 예외)?
- [ ] 동적 클래스명 대신 룩업맵인가(퍼지 안전)?
- [ ] `min-h-[100dvh]`·Grid를 썼나? `h-screen`·flex 퍼센트를 안 썼나?
- [ ] import한 라이브러리가 `package.json`에 실제 있나? Tailwind 버전이 맞나?
- [ ] 움직임이 transform/opacity인가(색 전환·짧은 접기는 됨)? `useEffect` 정리를 했나?
- [ ] 전역 상태가 prop-drilling 회피 목적인가(남용 아님)?
- [ ] 가짜 데이터·필러 카피가 없나?
- [ ] 지표·판정 묶음 맨 위에 결론 1줄이 있고, 값이 기준 대비(기준선·여유/부족)로 보이나? 설명 문장은 기본 접힘인가?
- [ ] 고른 패턴 파일(`references/patterns/`)의 체크 항목을 돌았고, 결정 근거를 남겼나?
- [ ] 키보드 포커스가 `:focus-visible` 링으로 보이나? `prefers-reduced-motion`에서 이동·자동재생이 꺼지나?

## 6. dev:build와 통합

- **BUILD(5)**: 프론트 구현 시 이 스킬의 dial·프로파일·하드룰을 적용해 코드를 쓴다.
  새 화면·「다시 디자인」이면 규칙만 지킨 단순한 첫 안에서 멈추지 않고 위계·간격·메인 차트·모먼트·상태 화면을 다듬는다(Opus 5.6은 따로 요청하지 않으면 화면을 단순하게 끝낸다 — `references/official-guides.md` S13). 장식·카드·모션을 늘리라는 뜻이 아니다.
  표·접기·툴팁·드롭다운·모달·고정 머리·폼처럼 플랫폼 기능이 있는 부품은 코드를 쓰기 직전에 Chrome **modern-web-guidance**(Apache-2.0, GoogleChrome/modern-web-guidance — 학습 데이터의 낡은 패턴 대신 최신 HTML·CSS·Baseline 호환)로 찾는다:
  `npx -y modern-web-guidance@latest search "<2~5단어 영어, 부품 이름>"` → `retrieve "<id>"`(윈도우는 `npx.cmd`). 프레임워크·도메인 낱말은 검색어에 넣지 않는다.
  데이터 화면에서 자주 쓰는 id: `responsive-table` · `sortable-table` · `single-line-overflow` · `search-hidden-content`(접은 근거도 페이지 찾기) · `accordion` · `interest-triggered-tooltips`·`position-aware-tooltips`(용어 한 줄 정의) · `hovercard`(핀·행 미리보기) · `viewport-aware-dropdowns`(필터) · `state-aware-sticky-headers` · `size-aware-styling`(같은 카드를 패널·상세에 다르게) · `scrollability-affordance-hints` · `defer-rendering-heavy-content`(긴 목록·INP).
  설계 단계에는 쓰지 않는다 — 이 자료는 「어떻게 만드나」만 다루고 「무엇을 왜 보이나」는 3절 의미 표가 맡는다.
- **REVIEW(7)**: 이 스킬의 Pre-Flight + `dev:build`의 `anti-patterns.md` C절을 리뷰 루브릭으로 함께 적용. 바뀐 프론트 폴더에 `npx -y modern-web-guidance@latest legacy-scan <폴더> --json`을 돌려 경고로만 적는다(안내서의 약 20%만 검사, 고칠 땐 `keepWhen`/`dropWhen`으로 거짓 경보부터 뺀다).
- 두 스킬은 겹치는 anti-slop을 공유하되, 이 스킬은 **적극적 "이렇게 만들라"**(dial·토큰), 저쪽은 **소극적 "하지 말라"** 담당.

## 7. Godot 모바일 게임

프로젝트에 `project.godot`이 있으면 3절(웹 하드룰)과 5절(웹 Pre-Flight) 대신 `references/godot-mobile.md`를 읽고 따른다. dial과 4절의 취지는 그대로 쓴다.
화면을 만들거나 고칠 때마다 폰 해상도 스크린샷을 찍어 Read로 보고 고친다.

```bash
godot --path <프로젝트> --script "${CLAUDE_PLUGIN_ROOT}/skills/ui/scripts/godot_shots.gd" -- scene=res://ui/main.tscn
# 결과: <프로젝트>/shots/main_1080x2400.png, main_720x1600.png, main_1536x2048.png (빨간 띠 = 노치·홈 바)
```
- `${CLAUDE_PLUGIN_ROOT}`가 풀리지 않는 도구(Codex 등)에서는 이 스킬 폴더의 `scripts/godot_shots.gd` 절대경로를 쓴다.
- Godot 실행 파일 경로를 모르면 사용자에게 한 번 묻고 프로젝트 AGENTS.md에 적어 둔다. `shots/`는 `.gitignore`에 넣는다.

## 참조
- `references/design-md.md` — DESIGN.md 받는 법·프로젝트에 맞게 고치기·프로파일별 추천·전체 slug. DESIGN.md가 없는 새 화면에서 읽는다.
- `references/tokens.md` — 그림자 3종·의미 상태색쌍·룩업맵 패턴·폰트 페어링 (복붙). DESIGN.md도 기존 테마도 없을 때의 기본값. 프론트 구현/리뷰 시 읽는다.
- `references/audit.md` — 기존 화면 개선 감사 절차(스크린샷 → 패스 10개 → 상위 3개 → 고치는 순서 → 보존 규칙 → 3라운드). 이미 있는 화면을 고칠 때 읽는다.
- `references/patterns/charts.md` — 차트 종류 고르기·두 계열 겹치기(가격 선 + 거래량 막대)·드문/빈 구간·높이 예약·표 대체. 차트를 만들거나 고칠 때 읽는다.
- `references/worst-data.md` — 나쁜 데이터로 화면 깨 보기(넣어 볼 값·고장 표·자르기 기준). 데이터가 채우는 화면을 넘기기 전에 읽는다.
- `references/patterns/README.md` — 화면 패턴 카탈로그 13군(판정·점수 리포트, KPI, 표, 목록+지도, 점진적 공개, 상태, 필터, 폼, 범례·주석, 알림·배지, 모바일, 쇼핑·결제·권한 요청) — 측정 가능한 규칙·실제 예시·출처. 화면을 만들기 전에 해당 파일을 읽는다.
- `references/patterns/sources.md` — 무료 UI 레퍼런스 출처(실제 화면 갤러리·디자인 시스템·MCP)와 약관·라이선스. 레퍼런스를 찾을 때 읽는다.
- `references/official-guides.md` — Anthropic 공식 프론트엔드·디자인 권장과 dev:ui 대조·충돌 판정. 규칙을 바꿀 때 읽는다.
- `references/motion.md` — MOTION dial별 모션 수치·reduced-motion·모션 그래픽(코드로 프레임 렌더) 범위. 애니메이션을 넣을 때 읽는다.
- `dev:names` — 부품·화면 목록·효과·차트의 이름 사전과 모아 둔 도구 표(`references/tools.md`). 「이런 거 뭐라고 해」거나 무엇을 넣을지 고를 때 읽는다. 규칙·수치는 이 스킬이 이긴다.
- `references/godot-mobile.md` — Godot 모바일 게임 UI 규칙·SafeArea·확인 절차. Godot 프로젝트에서만 읽는다.
- `scripts/godot_shots.gd` — Godot 씬을 폰·태블릿 해상도로 찍는 스크립트.
- `scripts/desk-check.py` — 데스크톱 앱 화면 자동 검사(5절). 고쳤으면 `python -I scripts/desk-check.py --selftest` 가 통과해야 한다. 검사를 더하면 selftest 의 나쁜 견본에 그 결함을 하나 넣는다.
- `scripts/ui-check.mjs` — 웹 화면 자동 검사(5절). 고쳤으면 `node scripts/test-ui-check.mjs`(나쁜·좋은 견본 `scripts/ui-check-fixtures/`)가 모두 통과해야 한다. 검사를 더하면 나쁜 견본에 그 결함을 하나 넣는다.

출처: MengTo/Skills `design-taste-frontend`·`tailwindcss`·`beautiful-shadows`·`minimalist-ui` 이식·일반화. DESIGN.md 레퍼런스: VoltAgent/awesome-design-md(MIT).
2026-10-14 보강(전부 MIT, 데이터 화면에 맞는 것만 증류 — 랜딩·이미지 생성 지침은 가져오지 않음): Leonxlnx/taste-skill(감사 패스·고치는 순서·간격·색 비율·숫자), nextlevelbuilder/ui-ux-pro-max-skill(charts.csv·ux-guidelines.csv), kylezantos/design-motion-principles(모션 AI 티 임계값), bergside/design-md-chrome(사이트 → DESIGN.md 추출).
2026-11-04 보강: benjitaylor/skills `stageshow`(MIT, Copyright (c) 2026 Benji Taylor) — 화면을 재서 결함을 이름으로 내는 검사(`scripts/film-checks.mjs`의 생각과 일부 기준값, 코드는 새로 씀)·되풀이 결함 표·「Not checked」 인계. 가짜 제품 화면 규칙·부품 묶음·로고 그림은 업무 화면에 맞지 않아 가져오지 않았다(홍보용 그림이 필요하면 stageshow 를 그대로 설치해 쓴다).
2026-11-17 보강: heydamir/unslop(CC BY 4.0, Damir Sokolovsky — 고칠 양 정하기·방향 다섯 줄·모먼트 색·글 먼저·4px 격자·굵기·이모지 아이콘·안쪽 반경·차트 위계·템플릿 검사를 증류·변경, 겉모양만 다루고 내용은 안 바꾸는 범위라 「내용을 이해한 화면」 규칙은 실사례에서 새로 씀) · GoogleChrome/modern-web-guidance(Apache-2.0 — 본문은 옮기지 않고 CLI 검색만 부름, 6절).
2026-12-23 보강: emilkowalski/skills `break-ui`(MIT, Emil Kowalski — 나쁜 데이터 절차·고장 표를 줄여 옮김) · Baymard·web.dev·Android 문서(쇼핑·결제·권한 패턴, 요약만).
버전은 프론트매터 `metadata`.
