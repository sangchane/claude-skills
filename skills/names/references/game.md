# 게임 — 카메라 · 타격감 · 그림체 · 이펙트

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

준비 동작 → 맞는 순간 멈춤 → 흔들림 순서로 만든다. 때리는 동작은 그대로 두고 아래만 더해도 달라진다. **1~4를 먼저 넣고** 모자라면 더한다.

| 이름 | 뜻 | 뺄 때·주의 |
|---|---|---|
| 1 hit stop | 맞는 순간 아주 잠깐 멈춘다 | 한 사례에서 0.14초. 정답이 아니라 시작 값이다. 연타 게임은 더 짧게. 여럿이 하는 게임은 서버 시간을 멈추지 말고 그림만 멈춘다 |
| 2 hit flash | 맞은 적이 하얗게 번쩍인다 | 화면 전체를 번쩍이지 않는다(빛에 민감한 사람) |
| 3 knockback | 맞은 방향으로 밀려난다 | 벽·낭떠러지에서 끼지 않는지 본다. 판정이 바뀌므로 서버가 정한다 |
| 4 layered impact sound | 낮은 소리와 높은 소리를 겹친다 | 여럿이 한꺼번에 맞을 때 소리 수를 제한한다 |
| 5 hit reaction | 휘청이거나 무릎을 꿇는다 | 약한 공격마다 넣으면 적이 아무것도 못 한다 |
| 6 impact particles | 부딪친 자리에서 불꽃이 튄다 | 캐릭터를 가리지 않게 |
| 7 screen shake | 화면이 흔들린다 | 센 공격에만. 끄는 설정을 둔다 |
| 8 squash and stretch | 찌그러졌다 늘어난다 | 만화풍에 맞다. 사실적인 그림에는 약하게 |
| 9 slow motion | 마지막 한 방을 느리게 | 보스·마지막 적에만 |

원작 이식이면 원작 값을 따른다. 엔진: Phaser `Camera.shake` · `flash`, Godot `Engine.time_scale`(게임 전체가 느려지므로 짧게 쓰고 꼭 되돌린다).

시키는 문장: 「때리는 동작은 그대로 두고, 맞는 순간 0.1초 멈추고(hit stop) 맞은 적이 하얗게 번쩍이고(hit flash) 맞은 방향으로 밀려나게(knockback) 해 줘. 하나씩 끄고 켤 수 있게.」

## 그림체 (3D)

「진짜처럼」「만화처럼」 대신 이름을 댄다. 줄마다 앞의 것부터 하나씩 넣고, 넣을 때마다 돌려 보고 초당 장면 수를 잰다. 폰에서는 반사·안개·흐림이 먼저 느려진다.

| 원하는 것 | 먼저 | 그다음 |
|---|---|---|
| 진짜처럼 | 밝기 맞추기 ACES tone mapping · 재질 PBR(거칠기 roughness, 요철 normal map) · 빛 방향 그림자 soft shadows · 구석 어둡게 ambient occlusion | 바닥 얼룩 procedural noise · 간판 번짐 emissive + bloom · 빛줄기 volumetric fog · 젖은 바닥 planar reflection · 잎에 비친 빛 subsurface scattering · 테두리 빛 fresnel rim · 물결 빛무늬 caustics |
| 만화처럼 | 두 단계 그림자 cel shading · 외곽선 outline · 색 줄이기 limited palette | 그늘을 보라색으로 colored shadows · 나뭇잎을 덩어리로 stylized foliage · 붓으로 그린 하늘 hand-painted sky · 그늘 점무늬 halftone · 뭉게뭉게 먼지 stylized VFX · 속도 줄 speed lines |
| 장난감처럼 | 앞뒤 흐리게 shallow depth of field · 땅에 붙은 카메라 low-angle tracking shot · 둘레를 더 크게 scale contrast | 태엽 wind-up key · 젖은 흙 wet surface · 나뭇잎 그림자 dappled light · 빛줄기 god rays · 물 튀기기 water splash |
| 밤거리 | 밤하늘 빛 night HDRI · 간판 emissive + bloom · 젖은 도로 planar reflection | 전조등 빛줄기 volumetric light · 비·연기 particle system · 달릴 때 배경만 motion blur |
| 물건이 많은 거리 | 같은 것을 한 번에 그리기 GPU instancing | |

| 하는 일 | Godot 4 | Three.js |
|---|---|---|
| 밝기 맞추기 | `Environment.tonemap_mode` | `ACESFilmicToneMapping` · `AgXToneMapping` |
| 구석 어둡게 | `Environment.ssao_enabled` | WebGPU용 `GTAONode` |
| 번짐 | `Environment.glow_enabled` | `UnrealBloomPass` |
| 안개·빛줄기 | `Environment.volumetric_fog_enabled` | WebGPU용 `GodraysNode` |
| 만화 그림자 | `BaseMaterial3D.diffuse_mode` = `DIFFUSE_TOON` | `MeshToonMaterial` |
| 외곽선 | 재질 `grow`로 키운 뒷면 | `OutlineEffect` |
| 테두리 빛 · 속 비침 | `rim_enabled` · `subsurf_scatter_enabled` | |
| 앞뒤 흐리게 | `CameraAttributesPractical`의 `dof_blur_*` | `BokehPass` |
| 바닥 반사 | `Environment.ssr_enabled` · `ReflectionProbe` | `Reflector` |
| 점무늬 | 셰이더 | `HalftonePass` |
| 한 번에 그리기 | `MultiMesh` | `InstancedMesh` |

2D 게임에서는 외곽선 · 색 줄이기 · 색 그림자 · 속도 줄만 옮겨 쓴다. 원작 이식이면 그림체를 바꾸지 않는다.

## 코드로 그리는 이펙트

그림 파일 없이 코드로 그릴 때는 한 번에 끝내지 않는다. 그린 뒤 프레임을 바둑판으로 한 장에 펼쳐 눈으로 보고 고친다. 사례에서는 4~6번 고쳤다. 자주 나온 고장:

| 보이는 것 | 고침 |
|---|---|
| 거품·연기가 공이나 팝콘처럼 보임 | 크게 겹치고 꼬리를 부드럽게 |
| 줄기가 빗살처럼 가지런함 | 수를 줄이고 길이를 다르게 |
| 번쩍임이 주인공을 덮음 | 밝기를 낮추고 나오는 곳만 번쩍이게 |
| 제일 볼만한 순간이 짧음 | 그 프레임을 더 오래 |

## 그림 몇 장으로 도는 물체

sprite stacking: 위에서 본 얇은 판을 아래부터 쌓고 모두 같은 각도로 돌린다. 모든 방향을 그리지 않아도 차·건물이 도는 것처럼 보인다.

- 시작 값: 판 간격 1픽셀, 세로 눌림 0.75, 판 수는 투박한 그림 15~20장·세밀한 그림 26~44장.
- 외곽선은 다 쌓은 뒤 한 번만 긋는다. 앞뒤 순서는 판마다가 아니라 물체가 땅에 닿는 점으로 정한다.
- 돌지 않는 것은 한 장으로 구워 둔다. 수백 개가 돌면 각도별로 미리 굽는다. 시점이 자유로운 게임에는 맞지 않는다.

## 출처

- 카메라 이름: Itay Keren, 「Scroll Back: The Theory and Practice of Cameras in Side-Scrollers」(GDC 2015) — 여섯 이름과 뜻을 2026-12-24 원문에서 확인. https://docs.google.com/document/d/1iNSQIyNpVGHeak6isbP6AHdHD50gs8MNXF1GCf08efg/pub · 알게 된 글: 인스타 ai.forge.kr `DhS4eKXz8CK`
- 엔진 설정 이름: godotengine/godot `Camera2D.xml`, phaserjs/phaser `Camera.js` 를 2026-12-24 확인. 「뺄 때·주의」의 일부와 비스듬히 보는 게임 추천은 이 스킬의 판단이다.
- 타격감 이름 9개·그림체: 인스타 bamdalbear `DheRbbmomxm` `DhYTV9Xo5b1` `DhasZB8ozoq` `DhhJtQQI5r2`, lazy_owen `DhfVw6jsxY4`(2026-12-25~29) — 올린 사람 말. 엔진 이름은 godotengine/godot 클래스 문서와 mrdoob/three.js 소스에서 2026-12-30 확인. 넣는 순서와 「뺄 때·주의」는 이 스킬의 판단이다.
- 0.14초·이펙트: 인스타 _choosit `DfLxPTZktTH` `DgPWnjuFUos`(patch-gg/pixelfx 를 써 본 글) — 올린 사람 말, 직접 재지 않음.
- sprite stacking: `danielwh2/ply2d`(MIT) 스킬 문서에서 2027-01-02 확인. 수치는 저장소가 적은 값이고 직접 재지 않았다.
