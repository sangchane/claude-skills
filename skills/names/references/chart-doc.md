# 차트 · 발표 자료 · 보고서

## 차트·대시보드 — 답하려는 질문으로 고른다

| 질문 | 이름 | 주의 |
|---|---|---|
| 지금 얼마인가 | KPI card | 비교 기준(지난달·목표)을 같이 |
| 오르나 내리나 | sparkline(작게) · line chart(크게) | |
| 무엇이 큰가 | bar chart | |
| 합계가 무엇으로 이뤄졌나 | stacked bar · donut chart | 도넛은 조각이 적을 때만 |
| 왜 늘고 줄었나 | waterfall | 시작값과 끝값이 맞는지 확인 |
| 목표까지 얼마나 | gauge · progress bar + 목표선 | |
| 언제·누가 몰리나 | heatmap | 빈칸과 0을 다르게 |
| 단계마다 얼마나 빠지나 | funnel | **단계 자료가 없으면 쓰지 않는다** |

이름을 많이 넣는 것보다 질문에 맞는 것이 먼저다. 종류·축·빈 구간 규칙은 `dev:ui`의 `patterns/charts.md`, `patterns/kpi-dashboard.md`를 따른다. 바꾼 뒤에는 축 숫자 잘림과 빈 공간을 본다. 이름을 여러 개 넣은 시험에서 실제로 나온 고장이다.

## 발표 자료 — 장마다 이름 하나

| 장의 일 | 이름 |
|---|---|
| 열고 나누기 | title slide · agenda · section divider · executive summary · quote · closing Q&A |
| 숫자 | 숫자 하나 크게 big number · bar chart · line chart · waterfall · donut · KPI cards |
| 비교·판단 | two-column comparison · before and after · 2x2 matrix · pros and cons · comparison table · 신호등 RAG status |
| 흐름·계획 | timeline · process flow · funnel · roadmap (gantt) · org chart · cycle diagram |

시키는 문장: 「분기 실적 3장. 1장은 매출 하나를 크게(big number), 2장은 늘고 준 이유(waterfall), 3장은 할 일을 긴급도·중요도로(2x2 matrix).」

## 보고서 — 위에서부터 순서대로 적는다

| 자리 | 이름 | 꼭 들어갈 것 |
|---|---|---|
| 맨 위 | 한 줄 요약 TL;DR box · 지표 KPI cards · 신호등 RAG status | 결론 한 문장, 전 기간 대비 |
| 숫자 | 전후 표 before/after table · 진행 막대 progress bar · 작은 추이 sparkline | 목표선 |
| 일정 | timeline · Gantt chart · 완료·진행·예정 done/doing/next | 오늘 위치 |
| 문제 | 리스크 표 risk register · 이슈 카드 issue card | 영향·가능성·대응 / 원인·해결·담당 |
| 결정 | 선택지 비교 options comparison · 결정 요청 decision request | 추천안, 언제까지 답할지 |
| 맨 끝 | 다음 할 일 action items · 역할 RACI matrix · 출처 footnotes | 담당·기한 |

주간 보고 기본 순서: 한 줄 요약, 지표, 전후 표, 타임라인, 리스크 표, 다음 할 일. 자료에 없는 칸은 AI가 채우지 않고 「미정」으로 둔다.

### 밀도부터 정한다

말하며 보여 줄 자료(speaker-led)는 한 장에 생각 하나와 글머리 1~3개. 혼자 읽을 자료(reading-first)는 글머리 4~8개나 카드 4~6개까지. 넘치면 글자를 줄이지 말고 장을 나눈다. 웹 발표 자료는 1920×1080 고정 무대째 늘이고 줄이며, 폰에서도 다시 배치하지 않는다.

## 도식 — 보여 줄 것으로 고른다

| 보여 줄 것 | 이름 |
|---|---|
| 부서 사이 넘김 | swimlane |
| 시간 순서로 오가는 메시지 | sequence |
| 상태와 바뀌는 조건 | state machine |
| 양이 갈라지고 합쳐짐 | Sankey |
| 한 결과의 원인들 | fishbone |
| 고객 눈에 보이는 일과 뒤의 일 | service blueprint |
| 작업 선후와 가장 긴 길 | schedule network |

- 세 칸 표로 같은 말이 되면 표를 쓴다. 상자가 9개를 넘으면 전체와 자세한 그림으로 나눈다. 강조색은 1~2개에만.
- 연결선은 직각으로 꺾고, 나란한 선은 12px 이상 띄우고, 선 위 글자는 14자 안으로 줄인다.
- 추상적인 개념은 움직임이 똑같은 실제 물건으로 그린다(바뀐 것이 없으면 건너뛰는 캐시 키 → 핀이 다 맞아야 도는 자물쇠). 무엇이 움직이고 그것이 무슨 뜻인지 한 문장으로 먼저 적는다.

## 한국어 글 다듬기

- AI 티가 나는 곳: 번역투(「~를 통해」 「~에 있어서」, 이중 피동) · 기계적인 첫째·둘째·셋째 · 문장 첫머리의 「또한·따라서」 연속 · 「시사하는 바가 크다」 같은 맺음말 · 같은 종결어미 반복 · 연결어미 뒤 쉼표. 하나만 보고 AI 글이라고 단정하지 않는다.
- 수치·고유명사·직접 인용은 고정하고 고친다. 긴 글에서 30% 넘게 바뀌면 뜻이 달라지지 않았는지 대조한다. 짧은 글에는 이 비율을 쓰지 않는다.

## 출처

인스타 _choosit `DhE9iqxpSbk`(차트) · `DhETpJ4klRm`(발표) · `DhNMyevFI6B`(보고서) — 올린 사람이 한 번씩 시킨 결과다. 질문별 묶음과 주의는 이 스킬의 판단이다.
2027-01-02 저장소에서 확인: 밀도 `zarazhangrui/frontend-slides` · 도식 `MitchStares/drawio-design` · 물건으로 그리기 `wheresryan22/anatomy` · 한국어 `epoko77-ai/im-not-ai`. 기준 수치는 만든 사람이 정한 값이다.
