# 게임 — 카메라 · 타격감 · 이펙트

## 카메라 (옆으로 달리고 점프하는 게임)

AI에게 맡기면 카메라를 캐릭터에 그대로 붙이기 쉽다(position-locking). 그러면 뛸 때마다 화면 전체가 흔들린다. 이름은 강연자가 직접 지은 말이라 엔진 문서에는 없다. **이름과 뜻을 같이 적는다.**

| 이름 | 뜻 | 켤 때 | 뺄 때·주의 |
|---|---|---|---|
| platform-snapping | 위아래는 발판에 착지했을 때만 따라간다 | 점프가 잦을 때 | 발판이 없으면 뺀다. 화면 밖으로 떨어질 때는 바로 따라가야 한다(camera-window와 함께) |
| camera-window | 가운데 칸 안에서는 멈춰 있고, 칸 끝에 닿으면 민다 | 작은 움직임이 많을 때 | 칸이 크면 가는 쪽이 좁게 보인다 |
| dual-forward-focus | 가는 쪽을 더 넓게 보여 준다. 방향을 바꾸면 반대쪽으로 옮긴다 | 빨리 달릴 때 | 방향을 자주 바꾸면 출렁인다. 일정 거리를 간 뒤에 옮긴다 |
| zoom-to-fit | 봐야 할 것이 다 들어오게 뒤로 빠진다 | 큰 적, 둘 이상이 싸울 때 | 보스가 없으면 뺀다 |
| cue-focus | 중요한 물건·적 쪽으로 살짝 끌린다 | 놓치면 안 되는 것이 있을 때 | 끌리는 세기를 약하게 시작한다 |
| cinematic-paths | 조작을 잠깐 멈추고 열린 문 등을 비춘 뒤 돌아온다 | 화면 밖에서 일이 벌어졌을 때 | 짧게, 처음 한 번만 |

함께 쓰는 것: lerp-smoothing(남은 거리를 조금씩 줄여 부드럽게), region-based-anchors(구역마다 기준점을 따로 둠), static-forward-focus(한 방향으로만 가는 게임에서 앞을 늘 넓게).

**위에서 내려다보거나 비스듬히 보는 게임**(RPG 등): platform-snapping은 맞지 않는다. camera-window · lerp-smoothing · cue-focus · cinematic-paths부터 고른다.

| 하는 일 | Godot 4 `Camera2D` | Phaser `Camera` |
|---|---|---|
| 가운데 칸 | `drag_horizontal_enabled` · `drag_vertical_enabled` + `drag_*_margin` | `setDeadzone(w, h)` |
| 부드럽게 | `position_smoothing_enabled` · `position_smoothing_speed` | `startFollow(대상, 반올림, lerpX, lerpY)` · `setLerp` |
| 가는 쪽 넓게 | `offset` 또는 `drag_horizontal_offset` | `setFollowOffset(x, y)` |
| 뒤로 빠지기 | `zoom` | `zoomTo(배율, ms)` |
| 비춰 주기 | 따라갈 대상을 바꾸거나 위치를 트윈 | `pan(x, y, ms)` |
| 맵 끝에서 멈추기 | `limit_*` | `setBounds` |

착지할 때만 따라가기는 두 엔진 모두 기본 기능이 없다. 땅에 닿은 순간의 높이를 기억해 그 높이를 따라가게 만든다.

시키는 문장: 「카메라를 이렇게 바꿔 줘. 위아래는 착지했을 때만 따라가고(platform-snapping), 가운데 칸 안에서는 움직이지 않고(camera-window), 가는 쪽을 더 넓게 보여 줘(dual-forward-focus). 하나씩 끄고 켤 수 있게.」

확인: 제자리에서 점프했을 때 카메라의 세로 위치가 그대로인지, 떨어질 때 캐릭터가 화면 밖으로 나가지 않는지 본다.

## 타격감

준비 동작 → 맞는 순간 멈춤(hit stop) → 흔들림(screen shake) 순서로 만든다. 멈춤은 한 사례에서 0.14초였다. 정답이 아니라 시작 값이다. 원작 이식이면 원작 값을 따른다.

## 코드로 그리는 이펙트

그림 파일 없이 코드로 그릴 때는 한 번에 끝내지 않는다. 그린 뒤 프레임을 바둑판으로 한 장에 펼쳐 눈으로 보고 고친다. 사례에서는 4~6번 고쳤다. 자주 나온 고장:

| 보이는 것 | 고침 |
|---|---|
| 거품·연기가 공이나 팝콘처럼 보임 | 크게 겹치고 꼬리를 부드럽게 |
| 줄기가 빗살처럼 가지런함 | 수를 줄이고 길이를 다르게 |
| 번쩍임이 주인공을 덮음 | 밝기를 낮추고 나오는 곳만 번쩍이게 |
| 제일 볼만한 순간이 짧음 | 그 프레임을 더 오래 |

## 출처

- 카메라 이름: Itay Keren, 「Scroll Back: The Theory and Practice of Cameras in Side-Scrollers」(GDC 2015) — 여섯 이름과 뜻을 2026-12-24 원문에서 확인. https://docs.google.com/document/d/1iNSQIyNpVGHeak6isbP6AHdHD50gs8MNXF1GCf08efg/pub · 알게 된 글: 인스타 ai.forge.kr `DhS4eKXz8CK`
- 엔진 설정 이름: godotengine/godot `Camera2D.xml`, phaserjs/phaser `Camera.js` 를 2026-12-24 확인. 「뺄 때·주의」의 일부와 비스듬히 보는 게임 추천은 이 스킬의 판단이다.
- 타격감·이펙트: 인스타 _choosit `DfLxPTZktTH` `DgPWnjuFUos`(patch-gg/pixelfx 를 써 본 글) — 올린 사람 말, 직접 재지 않음.
