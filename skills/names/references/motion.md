# 움직임 — 웹 효과 · 누름 반응 · 전환

시간·곡선·넣어도 되는 양은 `dev:ui`의 `references/motion.md`가 정한다. 관제·업무 화면에는 아래 「반응」만 쓴다. 「장식」은 소개 페이지에서 한두 개만 쓴다.

## 반응 — 사용자가 무언가 했을 때

| 이름 | 뜻 | 어디에 |
|---|---|---|
| button press | 누르면 0.94배쯤 줄었다 돌아온다 | 주요 버튼 |
| tab underline slide | 밑줄이 새 탭으로 미끄러진다 | 탭 |
| count up | 숫자가 새 값까지 올라간다 | 바뀐 값 하나. 자주 바뀌는 값에는 쓰지 않는다 |
| expand in place | 누른 그 자리에서 커진다 | 카드·목록 줄 |
| shared element transition | 누른 사진이 상세 화면으로 이어진다 | 목록 → 상세 |
| directional slide | 다음은 오른쪽에서, 이전은 왼쪽에서 들어온다 | 단계 화면 |
| reorder animation | 줄이 움직여 새 자리를 찾는다 | 정렬·끌어 옮기기 |
| interruptible animation | 열리는 중에 눌러도 바로 닫힌다 | 메뉴·서랍 |
| undo in place | 지운 것을 되돌리면 같은 자리로 온다 | 삭제 |
| optimistic UI | 서버 답 전에 먼저 바꾼다. **실패하면 되돌리고 알린다** | 찜·좋아요. 결제·예약에는 쓰지 않는다 |
| rubber band | 목록 끝에서 늘었다 돌아온다 | 폰 목록. iOS는 기본으로 있다 |
| icon morph | 세 줄 메뉴가 X로 바뀐다 | 메뉴 버튼 |
| confetti | 색종이가 터진다 | 끝난 순간 한 번만 |

## 장식 — 소개 페이지

| 묶음 | 이름 |
|---|---|
| 스크롤 | 배경이 천천히 parallax · 내리면 나타남 scroll reveal · 붙어 있는 메뉴 sticky header · 옆으로 horizontal scroll · 한 박자씩 stagger · 사진이 다가옴 Ken Burns |
| 글자 | 타자 typewriter · 섞였다 제자리 text scramble · 깨짐 glitch · 커튼처럼 mask reveal · 흐릿→또렷 blur in · 형광펜 highlighter |
| 마우스 | 끌려오는 버튼 magnetic button · 따라오는 점 cursor follower · 사진 위에서 「보기」로 context cursor · 기울기 3D tilt · 도는 테두리 glowing border · 스치는 빛 shimmer · 올린 자리만 밝게 spotlight hover |
| 모양 | 흐르는 띠 marquee · 도는 글자 circular text · 모양 바뀜 morphing · 출렁임 blob · 흐르는 색 gradient flow · 선 그리기 line drawing |
| 전환·기타 | 퍼지는 고리 pulse · 전광판 숫자 split-flap · 떠다니는 점 particles · 색 막 page wipe |

구역마다 scroll reveal을 넣거나 모든 카드에 hover를 넣으면 AI 티가 난다. 마우스 효과는 폰에서 보이지 않으니 정보를 거기에만 두지 않는다.

## 시키는 문장

「지금 화면은 그대로 두고 움직임만 더해 줘. 탭 밑줄이 새 탭으로 미끄러지게(tab underline slide). 동작 줄이기를 켠 사람에게는 끄고.」 한 번에 하나씩 넣고 눌러 본다.

## 스크롤로 넘기는 영상 (scroll film)

- `<video>`의 `currentTime`을 바꾸면 끊긴다. 낱장 그림으로 뽑아 canvas에 그린다. 시작 값은 12~20초를 초당 24장, 장당 15~40KB.
- 스크롤과 영상 시간을 똑같이 맞추지 않는다. 글을 읽는 구간은 멈추고(hold) 그 사이만 지나가게 한다.

## 설명 영상의 그림 방식 이름

종이 오려 붙이기 paper collage · 거친 옛 게임풍 low-poly · 블록 쌓기 voxel build · 분해해 이름 붙이기 breakdown · 선이 그려지는 지도 map route · 졸라맨 stick figure. 게임·회사·채널 이름 대신 이 말로 시킨다.

## 출처

인스타 _choosit `DgdhphZT3NP`(효과 30개) · leem0gi `DhNXu2oildv` `DhFM6YdtGfk`(인터랙션·움직임, 올린 사람 의견). 원 글에 영어 이름이 없던 것(button press · directional slide · reorder animation · interruptible animation · undo in place · spotlight hover 등)은 흔히 쓰는 말로 붙였다. 「어디에」와 주의는 `dev:ui`에 맞춘 이 스킬의 판단이다.
scroll film은 `scrolltide/ai-studio-skill`·`Motionsites-AI/claude-skill` 문서, 그림 방식은 `artemnovitckii/claude-animation-skills` README 에서 2027-01-02 확인. 수치는 저장소가 적은 값이다.
