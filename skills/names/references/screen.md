# 화면 — 부품 · 앱 화면 목록 · 홈페이지 구성 · 스타일

규칙과 수치(크기·간격·상태)는 `dev:ui`의 `references/patterns/`를 따른다. 여기서는 무엇을 넣을지 이름만 고른다.

## 기본 부품

| 묶음 | 이름 |
|---|---|
| 고르기·누르기 | 켜고 끄기 toggle switch · 여러 개 checkbox · 하나만 radio button · 붙은 버튼 중 하나 segmented control · 별점 star rating · 숫자 더하고 빼기 stepper · 손잡이로 값 range slider · 목록 펼치기 dropdown |
| 기다림 | 회색 틀 먼저 skeleton loading · 막대 progress bar · 고리 progress ring · 버튼 안에서 돌기 loading button · 당겨서 새로고침 pull to refresh · 내리면 더 불러오기 infinite scroll |
| 입력 | 이름표가 위로 floating label · 펼쳐지는 검색창 expanding search · 비밀번호 보기 password toggle · 태그로 묶기 tag input · 인증번호 칸 OTP input |
| 알림·겹친 창 | 잠깐 떴다 사라짐 toast · 빨간 숫자 notification badge · 설명 말풍선 tooltip · 가운데 창 modal · 아래에서 올라오는 창 bottom sheet · 복사됨 표시 copy to clipboard · 상대가 쓰는 중 typing indicator |
| 보기 바꾸기 | 탭 tabs · 접고 펼치기 accordion · 옆으로 넘기기 carousel · 바둑판↔목록 grid / list view · 밀어서 삭제 swipe to delete · 끌어서 순서 drag to reorder |

## 화면별

| 화면 | 이름 | 주의 |
|---|---|---|
| 가입·입력 폼 | 비밀번호 강도 막대 password strength meter · 바로 검사 inline validation · 단계 나누기 multi-step form · 하이픈 자동 input mask · 이메일 자동완성 email autocomplete · 글자 수 character counter · 전체 동의 select all checkbox | 원 글의 버튼 잠금(disabled submit)은 뺐다. `dev:ui` `patterns/forms.md`가 막는다 — 누르게 두고 빠진 칸을 알려 준다 |
| 파일 올리기 | 끌어다 놓기 dropzone · 작은 그림 thumbnail preview · 진행 고리 progress ring · 종류 딱지 file type badge · 실패하면 다시 retry state | 실패 상태를 빠뜨리기 쉽다 |
| 요금제 | 월·연 전환 billing toggle · 추천 배지 most popular badge · 할인 취소선 strikethrough price · 쓰는 양 슬라이더 usage slider · 사람 수 계산 per-seat pricing · 기능 비교 표 feature comparison table · 질문 접기 FAQ accordion · 따라오는 결제 버튼 sticky CTA | 한 시험에서 usage slider와 sticky CTA는 이름을 대야만 나왔다. 취소선은 실제로 팔던 값에만 쓴다 |
| 할 일 | 칸 사이로 옮기기 kanban board · 급한 표시 priority flag · 마감 색 due date color · 작은 단계 subtasks · 완료 줄긋기 strikethrough · 반복 recurring tasks · 한 줄로 추가 quick add | 한 시험에서 kanban·subtasks·recurring·quick add는 이름을 대야만 나왔다 |
| 메모·편집기 | `/` 메뉴 slash command · 고르면 뜨는 막대 floating toolbar · 사람 부르기 @mention · 문단 손잡이 drag handle · 저장 표시 autosave indicator · 글자 수 character count · `##` 단축 markdown shortcuts · 나란히 보기 side-by-side preview | 전부 넣으면 코드가 약 3배로 는다(한 시험 508줄 → 1,579줄) |

## 앱 화면 목록 — 빠진 화면 찾기

| 때 | 화면 |
|---|---|
| 처음 켤 때 | splash · onboarding · permission request · login · sign-up |
| 둘러볼 때 | home feed · search · list view · detail page · notifications |
| 주문할 때 | cart · checkout · order confirmation · order history · my page |
| **빠뜨리기 쉬움** | settings · skeleton screen · empty state · error state · offline screen |

SPEC에 화면 목록을 쓸 때 마지막 줄을 꼭 대조한다. 한 시험에서 이름 없이 시킨 앱은 화면이 6개뿐이었고, 12개를 적으니 12개가 모두 나왔다. 권한 요청은 켜자마자가 아니라 필요한 순간에 한다(`dev:ui` `patterns/commerce-checkout.md`).

## 홈페이지 구성 — 위에서부터 순서대로 적는다

| 하는 일 | 구성 |
|---|---|
| 첫 화면 | 공지 띠 announcement bar · 상단 메뉴 sticky navbar · 첫 제목 hero section · 로고 띠 logo cloud · 숫자 띠 stats bar |
| 뭘 하는지 | 기능 격자 feature grid · 좌우 번갈아 zigzag layout · 크기 다른 상자 bento grid · 이용 단계 how it works · 실제 화면 product screenshot |
| 믿게 하기 | 후기 testimonials · 고객 사례 case study · 비교 표 comparison table · 연동 integrations · 팀 team section |
| 마무리 | 가격표 pricing table · 질문 FAQ accordion · 버튼 띠 CTA banner · 소식 받기 newsletter signup · 바닥글 footer |

후기·고객 로고·숫자는 실제 자료가 있을 때만 넣는다. AI가 지어낸 것을 내보내지 않는다.

## 스타일 이름

minimalism(색을 빼고 숫자와 선만) · glassmorphism(반투명 유리 카드) · editorial(신문·잡지 지면) · cyberpunk(검정 + 네온) · neo-brutalism(굵은 테두리 + 원색) · bento grid(크기 다른 상자) · Y2K(2000년대 창) · claymorphism(점토처럼 둥근 카드)

사용자가 분위기를 고르고 싶어 할 때 후보로 보인다. 이미 DESIGN.md가 있으면 쓰지 않는다. 이름 하나로 화면 전체가 바뀌어 `dev:ui`의 「AI 티」 목록과 부딪힐 수 있다.

## 로고 — 넘기기 전에 보는 것

16픽셀 크기 · 검정 한 색과 흰색 반전 · 흐리게 보기 squint test · 좌우 뒤집기와 90도·180도 돌리기(엉뚱한 글자로 읽히나) · 경쟁사 로고 옆에 세우기 shelf test. 16픽셀에서 뭉개지면 요소를 줄인 작은 판을 따로 만든다.

## 참고 그림을 그림 AI용 문장으로

- 닮음을 좌우하는 3~5가지를 맨 앞에 쓴다: 위치, 화면에서 차지하는 비율, 무엇이 무엇을 가리는지.
- 화풍만 빌릴 때는 「무엇을 그렸나」와 「어떻게 그렸나」(선·색·명암·질감)를 나눠 적고 원래 소재 이름은 뺀다.
- 어긋나면 새로 쓰지 말고 가장 큰 어긋남 한두 곳만 고친다. 잘림은 「가운데 크게」 대신 비율과 여백으로 적는다(예: 접시 너비는 화면의 3분의 2, 네 변이 모두 보임).

## 3D로 설명하는 화면

벌리기 explode · 잘라 보기 section cut · 속 비추기 X-ray · 한 단계씩 step · 느린 재생 slow motion · 그래프를 끌어 시점 옮기기 scrub. 필요한 것만 고른다. 무엇을 단순화했는지(크기·속도·반올림)를 같은 화면에 적는다.

## AI가 화면을 대신 조작하는 기능

모드를 나눈다: 계획만 보이기 dry-run · 가리키기만 guide · 내 포인터는 두고 뒤에서 background · 진짜 마우스 drive. 보내기·삭제·결제 전에는 묻고, 답이 없으면 취소하고, 멈추는 키를 늘 둔다.

## 출처

인스타 _choosit(2026-11-01~12-22): `DgLk6OMBZ_K` 부품 · `Dg3rwDIOhvT` 폼 · `DhIHgLhMxPj` 업로드 · `DhFtOSGhxX5` 요금제 · `DhJscLQhLBB` 할 일 · `DhP_NLqqfAn` 편집기 · `DhPKyznFANf` 앱 화면 · `DhG9_X_Geu6` 홈페이지 · `DfMuqqBkhB8` 스타일.
「한 시험」은 올린 사람이 각각 한 번 돌린 결과다. 직접 재지 않았다. 게시물에서 영어 이름을 읽지 못한 것(OTP input · modal · carousel)은 흔히 쓰는 이름으로 채웠다. 주의 칸은 이 스킬의 판단이다.
2027-01-02 저장소·사이트에서 확인: 로고 `kaankiziltug/logo-design-skill` · 그림 문장 `LunarXuan/image-prompt-reverse`(GPL — 방법만 내 말로 줄임) · 3D 설명 engx3d.com, testit3d.com · 조작 모드 `walidboulanouar/freefall`.
