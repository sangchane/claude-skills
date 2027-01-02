# 모아 둔 도구 — 「이 일에는 이 도구」

하려는 일로 찾는다. 해당하는 묶음 하나만 읽는다.

- **지금 가진 도구로 되면 그것을 쓴다.** 모자랄 때만 표에서 하나를 골라 이유·필요한 것·주의를 한두 줄로 권한다.
- **묻지 않고 설치하지 않는다.** 여기 있는 것은 검토 후보이고 설치된 것이 아니다. 권하기 전에 저장소의 라이선스와 마지막 수정일을 다시 본다(아래는 2027-01-02 확인).
- 늘 켜 두는 플러그인으로 들일 때는 README 「외부 스킬 흡수 기준」을 통과해야 한다. last30days · humanizer · im-not-ai · agent-browser 는 이미 검토해 플러그인으로 넣지 않기로 했다 — 그 일 한 번에만 권한다. security-audit-skill 은 컨테이너 시험 전이다.
- 회사 자료·개인정보·남의 목소리와 얼굴은 밖으로 보내는 도구에 넣지 않는다. 「밖으로」라고 적힌 것이 그것이다.
- GPL·AGPL은 쓰는 것은 되지만 코드를 내 제품에 복사하지 않는다. 이름을 흉내 낸 가짜 사이트가 있으니 적힌 주소에서만 받는다.

## 1 화면 디자인

| 하려는 일 | 도구 · 주소 | 필요한 것 | 라이선스 · 주의 |
|---|---|---|---|
| 완성 디자인에서 시작해 소개 페이지 만들기 | MotionSites `Motionsites-AI/claude-skill` | 화면 확인은 Playwright | 지시문·코드 MIT. 예시 디자인·영상은 이 스킬로 만드는 사이트에만 쓰고 재배포 금지. 전체 모음은 유료 |
| 스크롤하면 장면이 바뀌는 사이트 | Scrolltide AI Studio `scrolltide/ai-studio-skill` | 영상은 ffmpeg와 원본 | 지시문 MIT. 예시 사이트는 내·고객 사이트에만, 템플릿 재배포 금지. 제목 한 단어 기울임은 `dev:ui`가 금지하니 뺀다 |
| 시안이 뻔할 때 다른 방향 찾기 | antialgorithm `mankidev/antialgorithm` | 없음(점검 스크립트만 Python) | MIT. 창작 부탁마다 저절로 켜져 `dev:ui`와 겹친다 — 부를 때만 켠다 |
| 픽셀 그림을 돌아가는 3D처럼 | ply2d `danielwh2/ply2d` | Node 20, 그림 자르기는 Python 3 | MIT. Godot·Phaser·Unity·React 연결 코드가 있다. 자유 시점은 안 된다 |
| 말로 시켜 픽셀 그림·게임 화면 | pixelcore `xikhar/pixelcore` | Node 22, Chrome, MP4는 ffmpeg | MIT. 초기판. 한 장면에 45~90분. 다른 엔진에는 그림만 옮긴다 |
| 애플 기준으로 앱 화면 점검 | apple-design `dickwu/apple-design-skill` | 없음 | MIT(옮겨 실은 애플 지침 원문은 제외). 애플 비공식. 아이폰·맥 앱일 때만 |
| 로고를 SVG로 만들기 | logo-design `kaankiziltug/logo-design-skill` | Python 3 | MIT. 참고용 실제 로고는 각 회사 상표라 베끼지 않는다. 상표 조사는 따로 |
| 리액트 새 앱의 화면 부품 묶음 | Astryx `meta/astryx` | React 19, Node 22.13 | MIT. 베타. `init`이 CLAUDE.md·AGENTS.md를 고친다. 이미 다른 부품을 쓰는 앱에는 넣지 않는다 |

## 2 개발

| 하려는 일 | 도구 · 주소 | 필요한 것 | 라이선스 · 주의 |
|---|---|---|---|
| 비어 보이는 웹페이지의 글 읽기 | Obscura `h4ckf0r0day/obscura` | 실행 파일 하나 | Apache-2.0. 쓰는 법은 README 1절. 화면 확인에는 쓰지 않는다 |
| CLAUDE.md·스킬의 낡은 지시 찾기 | `/doctor prompt-audit` | Claude Code 내장 | 한 달에 한 번(README). 사용자가 친다 |
| 내보내기 전 저장소 전체 보안 점검 | security-audit-skill `cloudflare/security-audit-skill` | Node 18, 일회용 컨테이너 | MIT. 중간 저장소 한 번에 1~2.5시간·17~51달러. 변경 하나는 `/security-review`로 충분 |
| Claude가 지금 뭘 하는지 지도로 보기 | lot-map `alexeyw/lot-map` | Claude Code 플러그인 | MIT. 도구에 넣은 내용 전체가 플러그인에 전달된다(밖으로 안 보낸다고 함) |
| 내 PC에서 돌릴 AI 고르기(쓰임새별 순위) | FreeLLMArena https://freellmarena.com/home | 브라우저 | 속도·메모리는 추정값 |
| 내 PC에서 돌아가는 AI 찾기(등급) | CanIRun https://canirun.ai | 브라우저 | 추정값. 코드 저장소에 라이선스가 없어 가져다 쓰지 않는다 |
| 큰 AI 모델을 집 PC에서 돌리기 | Strata `Niko1221/Strata` | 그래픽 메모리 12GB 이상 권장, 큰 모델은 램 48GB·받기 66~76GB | 도구 MIT, 모델은 각자 라이선스. 답은 Claude가 아니라 그 모델이 한다 |
| 무료 AI 여럿을 주소 하나로 | FreeLLMAPI `tashfeenahmed/freellmapi` | 회사마다 가입·키 | MIT. 질문·코드가 여러 회사로 **밖으로** 나간다. 개인 실험만. 회사마다 약관 확인 |

## 3 그림·설명

| 하려는 일 | 도구 · 주소 | 필요한 것 | 라이선스 · 주의 |
|---|---|---|---|
| 긴 설명을 그림 한 장으로 받기 | answer-me-with-html `QingYunA/answer-me-with-html` | Node 20 | MIT. 아티팩트와 겹친다. 한국어 글꼴은 없다 |
| 고칠 수 있는 도식 | drawio-design `MitchStares/drawio-design` | Python 3.10, 그림 뽑기는 draw.io | MIT. 초기판. 한글 모양 확인. 문서 속 간단한 도식은 mermaid로 충분 |
| 원리를 돌려 보는 3D 단면으로 | Visualize `Aaryan1524/Visualize` | Node 24, Chrome, 받기 약 230MB | MIT. 사용 기록을 보낸다(끌 수 있다). 내용은 따로 확인 |
| 물건 속을 분해 그림으로 | anatomy `wheresryan22/anatomy` | Node 20.10, Chrome | MIT. 큰 그림은 2~4시간. Visualize와 겹친다 |
| 말로 3D 부품(STEP) 만들기 | Sculta `wrong-nebula/sculta` | Node 18(`npx`) | MIT(0.5.1까지는 GPL). `--root`로 폴더를 제한한다 |
| 그림을 고칠 수 있는 벡터(SVG)로 | Unlimited SVG `baidu/Unlimited-SVG` | 리눅스 + 엔비디아 카드, 또는 허깅페이스 데모 | MIT. 데모에 올린 그림은 **밖으로** 나간다. 치수는 대조한다 |
| 흐린 사진 키우기·복원 | RePixel `juansebsol/re-pixel` | 애플 칩 맥 또는 그래픽카드, 좋은 모델은 8.1GB | MIT 또는 Apache-2.0, 모델은 각자. 얼굴 복원(GFPGAN)은 상업 작업에 쓰지 않는다. 없던 부분을 새로 그리므로 증거 사진에는 쓰지 않는다 |
| 참고 그림을 다시 그리는 문장으로 | image-prompt-reverse `LunarXuan/image-prompt-reverse` | 없음(그림은 따로 생성) | GPL-3.0. 결과 언어를 지정한다 |
| 동네 지도 포스터 | Terraink https://terraink.app/ | 브라우저 | AGPL-3.0. 찾는 지명은 지도 검색 서버로 **밖으로** 나간다. OpenStreetMap 출처 표기를 남긴다 |

## 4 문서·영상

| 하려는 일 | 도구 · 주소 | 필요한 것 | 라이선스 · 주의 |
|---|---|---|---|
| PDF·엑셀·워드를 AI용 글로 | markitdown `microsoft/markitdown` | Python 3.10 | MIT. 먼저 쓴다. 그림 설명·받아쓰기·Azure 변환은 **밖으로** 나간다 |
| 스캔·표가 많은 문서를 글로 | docling `docling-project/docling` | Python 3.10, PyTorch, 모델 내려받기 | MIT(모델은 각자). markitdown으로 모자랄 때만 |
| 한 줄 주제로 웹 발표 자료 | frontend-slides `zarazhangrui/frontend-slides` | 없음(PPT 변환은 Python) | MIT. 2026-06 뒤로 수정 없음. 결과는 HTML·PDF. 웹 주소로 올리면 **밖으로** 공개된다. `ecc:frontend-slides`와 이름이 겹친다 |
| 말로 설명해 움직이는 영상 | HyperFrames `heygen-com/hyperframes` | Node 22.19, ffmpeg | Apache-2.0. `dev:ui` `motion.md`에 먼저 적혀 있다. 사용 통계를 보낸다(끌 수 있다). 클라우드 렌더는 **밖으로** 나간다 |
| 스타일 이름으로 세로 설명 영상 | claude-animation-skills `artemnovitckii/claude-animation-skills` | 맥·리눅스, ffmpeg, Node 18, Python 3.9 | MIT. 윈도우는 일부만. 게임·채널 이름을 딴 스타일은 상표 주의 |
| 이야기로 세로 3D 만화 | Shorts Studio `fahniazz/shorts-studio-skills` | Node 20, Remotion, Python 3, ffmpeg | MIT. Remotion은 직원 4명 이상 영리 회사면 유료. ElevenLabs 목소리를 쓰면 대본이 **밖으로** 나간다 |
| 인스타 글감·릴스 대본 | `Jakeschincariol/instagram-agent-skill` | Python 3, 로그인한 브라우저 | MIT. 점수는 영어 기준. 대량 자동 수집은 인스타 약관 위반 |
| 내 목소리로 읽기·더빙 | Mimvox `tarpetos/mimvox` | 그래픽 메모리 8GB 권장, 디스크 10~70GB | 비상업만 무료(돈 받는 일은 유료 라이선스). 클라우드 작업은 녹음이 **밖으로** 나간다. **본인이나 허락받은 목소리만** |
| 촬영 전 카메라·조명 자리 | https://cameramarkvisualizer.com/ | 좋은 그래픽의 PC 브라우저 | 오픈소스 아님. 장면이 브라우저에만 남으니 따로 저장 |
| 웹페이지가 지어지는 장면 연출 | Swarm Rebuild(크롬 확장) `DhvanilPatel/swarm-cursors` | 데스크톱 Chrome | 라이선스 표시 없음. 같은 이름의 다른 확장이 있다. 실제 제작 과정이라고 말하지 않는다 |

## 5 글쓰기·조사

| 하려는 일 | 도구 · 주소 | 필요한 것 | 라이선스 · 주의 |
|---|---|---|---|
| 한국어 글에서 AI 티 빼기 | im-not-ai `epoko77-ai/im-not-ai` | Claude Code 등 | MIT. 사이트에 붙이면 글이 **밖으로** 나간다. 가벼운 손질은 `chart-doc.md` 「한국어 글 다듬기」로 된다 |
| 영어 글에서 AI 티 빼기 | humanizer `blader/humanizer` | 없음 | MIT. 원문에 없던 사실이 더해졌는지 본다 |
| 최근 한 달 사람들 반응 모으기 | last30days `mvanhorn/last30days-skill` | Python 3.12, 유튜브는 yt-dlp, X는 로그인이나 키, 인스타는 ScrapeCreators 키(없으면 yt-dlp로 일부만) | MIT. 주제가 설정된 AI로 **밖으로** 나갈 수 있다. 답 끝마다 도는 훅은 끌 수 있다 |

## 6 원격·자동화

| 하려는 일 | 도구 · 주소 | 필요한 것 | 라이선스 · 주의 |
|---|---|---|---|
| AI가 웹사이트를 조작 | agent-browser `vercel-labs/agent-browser` | npm, 전용 크롬 | Apache-2.0. 이미 있는 Playwright·크롬 도구로 안 될 때만. 클라우드 브라우저를 고르면 내용이 **밖으로** 나간다 |
| 마우스 하나로 여러 컴퓨터 | TwinDesk `InukaAsith/TwinDesk` | 윈도우·맥·리눅스 | GPL-3.0. 서명 경고가 뜰 수 있다 |
| 인터넷 없이 말로 PC 조작 | Opensky `saadkamal/opensky` | 받기 1.9GB(맥·윈도우) | MIT. 모델을 PC에 받아 쓸 때만 안에서 돈다. ChatGPT·API 키로 쓰면 글과 화면 사진이, 실시간 대화는 소리까지 **밖으로** 나간다. 지켜보며 쓴다 |
| 맥에서 말로 화면 조작 | Freefall `walidboulanouar/freefall` | 애플 칩 맥, AI 키 또는 로컬 모델 | MIT. 기본은 화면 전체가 **밖으로** 나간다 |
| 부르면 대답하는 윈도우 비서 | OpenUltron `codeWithNitish01/OpenUltron` | uv, Node 22.22, AI 키 또는 Ollama | Apache-2.0. 한국어 공식 지원 없음. 창 사진이 **밖으로** 나갈 수 있다 |
| 윈도우에서 가상 아이폰 | vphone-windows `atomsprout/vphone-windows` | 램 16GB, 빈 공간 약 75GB | MIT, 함께 쓰는 부품은 GPL. 초기판. 앱스토어 안 됨. 애플 약관은 확인 못 함 |
| 무선 기기 배터리를 작업 표시줄에 | BatteryHub `krisgfx9/Wireless-Device-Battery-Monitor` | 윈도우, 지원 기기 | GPL-3.0. 서명 경고가 뜬다. 값이 대략인 기기가 있다 |

## 7 생활·공부

| 하려는 일 | 도구 · 주소 | 라이선스 · 주의 |
|---|---|---|
| 답 대신 질문으로 배우기 | socratic-tutor `janestreet/agent_skills` | MIT. 틀만 쓰려면 `analysis.md` 「배우기」 |
| 날씨·항공권·맞춤법 등 한국 생활 정보 | k-skill `NomaDamas/k-skill`(Node 18) | MIT(프록시 부분은 AGPL). 물은 내용이 운영자 서버로 **밖으로** 나간다. 맞춤법은 비상업만 |
| 큰 서버 구조 배우기 | https://designed-to-scale.vercel.app/ | 강의 40개. 실제 설계는 `dev:design` |
| 전자 회로 기초 | https://electronics-101-six.vercel.app/ | 한국어 |
| 아두이노·ESP32 배선 연습 | https://robotics-lab-app.vercel.app/ | 영어. 실제 전원 전에 전압을 따로 확인 |
| 집 전기·차단기 원리 | https://how-its-wired.vercel.app/ko | 한국어. 실제 배선 작업 지침이 아니다 |
| 자동차 원리 | https://spark-to-wheels.vercel.app/ | 한국어 |
| 엔진·펌프 분해해 보기 | https://engx3d.com/ | 모델은 상업 이용 금지(CC BY-NC 4.0). 제품에 넣지 않는다 |
| 기계 속을 느리게 보기 | https://testit3d.com/ | 영어. 대표값이라 사양 확인용이 아니다 |

이 묶음의 사이트는 설치가 필요 없다. 라이선스 표시가 없는 곳이 많아 화면과 그림을 가져다 쓰지 않는다.

## 출처

사용자가 인스타·유튜브에서 모은 목록(WebDesktop 보관함)이다. 저장소는 README(일부는 앞부분만)와 LICENSE, 사이트는 읽히는 본문을 2027-01-02 에 봤다. CanIRun · Terraink · designed-to-scale 은 화면 본문을 읽지 못해 저장소나 페이지 코드로 확인했다. 직접 설치해 돌려 본 것은 없다(Obscura 제외 — README 1절). 시간·용량·금액은 만든 사람이 적은 값이다.
