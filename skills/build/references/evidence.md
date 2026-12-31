# 근거 매핑 (Evidence Map)

이 워크플로우의 모든 규칙·단계는 아래 1차 출처에서 왔다. "인기 있어서"가 아니라
**여러 권위 출처가 수렴**할 때만 규칙으로 승격했다(solution-planner ETHOS와 동일 기준).

## 출처와 권위

| 출처 | 유형 | 권위 신호 | 제공한 것 |
|---|---|---|---|
| **gstack** (garrytan/gstack) | 오픈소스 하네스 | Garry Tan(YC CEO), ~120k★, MIT | 스프린트 모델, 페르소나 phased skill, hard gate, forcing question, completion enum, 핸드오프 아티팩트, 라우터, 품질 게이트, ETHOS 프리앰블, User Sovereignty |
| **Anthropic — Prompt engineering** | 1차 벤더 문서 | 대상 모델 제작사 | 명시성, 이유 제공, 예시(few-shot), XML 구조화, 역할, CoT, "하지마 대신 해라" |
| **Anthropic — Claude Code best practices** | 1차 도구 문서 | 대상 도구 제작사 | Explore→Plan→Code→Commit, 루프 닫기(증거), TDD Writer/Reviewer, CLAUDE.md, 인터뷰→SPEC.md, 컨텍스트 위생, 적대적 리뷰 |
| **Anthropic — Building effective agents / Context engineering** | 1차 엔지니어링 | 널리 인용 | 단순함 우선, 워크플로우 5패턴(chaining/routing/parallel/orchestrator/evaluator-optimizer), just-in-time 컨텍스트, 서브에이전트 |
| **OpenAI — Prompt engineering guide** | 1차 벤더 문서 | 업계 표준 레퍼런스 | 6전략(명확한 지시·참조 텍스트·작업 분할·생각할 시간·외부도구·체계적 테스트) |
| **GitHub spec-kit** | 오픈소스 | GitHub 공식, ~118k★ | Spec-Driven Development: constitution→specify→clarify→plan→tasks→analyze→implement, "명세가 진실원", test-first Article III, 작은 증분 |
| **Harper Reed — LLM codegen workflow** | 실무자 워크플로우 | Simon Willison 등 인용, 사실상 커뮤니티 표준 | idea honing(한 번에 한 질문)→prompt_plan.md+todo.md→실행 |
| **promptingguide.ai** (dair-ai) | 기법 색인 | ~76k★ | 기법 카탈로그(zero/few-shot, CoT, self-consistency, ReAct, RAG, reflexion) |
| **MengTo/Skills** | 스킬 라이브러리 | Design+Code 창립자, ~1.1k★ | SKILL.md 포맷(Use When/Workflow/Guardrails/Avoid), "prompts are assets", 프론트 slop 체크리스트, design dial |
| **f/awesome-chatgpt-prompts** | 프롬프트 모음 | ~165k★ | 역할/페르소나 프롬프트 대중화 |
| **DietrichGebert/ponytail** | 오픈소스 스킬·플러그인 | 121.6k★ (2026-09-03), MIT, v4.9.0, 자체 에이전틱 벤치마크(LOC −54%·비용 −20%·시간 −27%·안전 100%) | BUILD `<ladder>` 결정 사다리 7단, REVIEW의 과잉설계 전용 패스(`ponytail-review` 형식), "검증 하나는 남긴다" |
| **obra/superpowers** | 오픈소스 스킬 플러그인 | 280.8k★ (2026-09-03), MIT, v6.3.0 설치 2026-09-07 | PLAN 이후 실행 엔진: writing-plans(2~5분 작업·자리표시자 금지), executing-plans / subagent-driven-development, test-driven-development, systematic-debugging, verification-before-completion, requesting/receiving-code-review, finishing-a-development-branch. 이 스킬의 4)~8) 템플릿은 미설치 시 대체용으로 강등 |
| **affaan-m/everything-claude-code** (ecc) | 스킬 마켓플레이스 | 246.4k★ (2026-09-03), 설치 v1.10.0 | `skill-routing.md`의 단계별 1순위 스킬(product-lens·blueprint·tdd-workflow·verification-loop·git-workflow 등) |
| **Anthropic — Skill authoring best practices / agentskills.io** | 1차 벤더 문서·오픈 스펙 | 대상 도구 제작사 | `metadata`·`argument-hint` 프론트매터, 시간 민감 수치는 근거 파일로, `evals/evals.json` 형식 |
| **AGENTS.md 표준** | 오픈 규약 | Linux Foundation, >20k repos | 저장소 지침 파일 규약(CLAUDE.md 동종) |
| **Anthropic `claude-api` 번들 스킬** (Claude Code 2.1.259, 모델표 캐시 2026-06-24) + Agent 도구 `model` 파라미터 | 1차 벤더 문서 · 도구 스키마 | `references/model-routing.md`: 작업 클래스→등급 표, "캐스케이드 전에 최상위 모델+낮은 effort", "완료된 작업당 비용", 캐시는 모델 단위 |

## 13개 공통분모 원칙 → ETHOS 매핑

수렴 출처가 3개 이상인 것만 규칙으로 승격했다. 0.4.1(2026-09-08)부터 SKILL.md에는 8·4·6만 ETHOS 1·2·3으로 남는다.
나머지는 Fable 5.1에서 학습된 기본값이거나(1·2·3·5·9) superpowers·ponytail이 실행 시점에 주입한다(7·10).
Anthropic 번들 `claude-api` 스킬의 prompt-audit 기준("모델이 이미 아는 것은 지시가 아니라 비용")에 따라 뺐다. 아래 번호는 원래 번호다.

1. 명시·구체 — Anthropic, OpenAI, Claude Code, Brex
2. 이유(why) — Anthropic, OpenAI, Claude Code
3. 탐색/계획과 구현 분리 — Claude Code, spec-kit, Harper Reed, OpenAI
4. 명세·계획 파일화 — spec-kit, gstack, Harper Reed, Claude Code
5. 작게 쪼개 개별 검증 — OpenAI, spec-kit, prompt chaining, Harper Reed
6. 루프 닫기(증거) — Claude Code, OpenAI, evaluator-optimizer, spec-kit
7. 테스트 우선 — Claude Code, spec-kit Article III
8. 사용자 주권(한 번에 하나) — gstack, Claude Code
9. 컨텍스트 위생 — Claude Code, Context engineering
10. 단순함 우선 — Building effective agents, spec-kit

+ 구조화(XML/구분자), 역할/페르소나, 예시(few-shot), 사고 유도(CoT), 근거+독립 리뷰는
프롬프트 작성 기법으로 각 단계 템플릿에 반영.

## Anthropic Fable 5.1 공식 지침 반영 (2026-09-09)

출처: Claude Code 번들 `claude-api` 스킬 `shared/model-migration.md` "Migrating to Claude Fable 5.1" 두 절.
- 반영: BUILD 템플릿에 scope/test-coverage 지침(요청 밖 수정·테스트 증식 억제). catch-up WORKLOG에 압축 요약 보존 항목.
- 반영 안 함(하네스가 이미 적용): 진행 상황 알림, 독립 도구 호출 묶음, 승인 작업 끝까지(autonomy), 대화 기록 추가 전용 — Claude Code 시스템 프롬프트가 같은 문장을 넣는다. 스킬에 다시 쓰면 중복.
- 보류(autopilot 실행 중이라 나중에): 긴 산출물은 effort high(`effort:` 프론트매터), 검토관·서브에이전트 effort 표, 진척 주장은 도구 결과로 대조.

## Anthropic Opus 5.5 공식 지침 반영 (2026-09-29)

출처: platform.claude.com "Prompting Claude Opus 5.5", "Prompting Claude Opus 5", "Migrating to Claude Opus 5.5", "Effort",
Claude Code prompt-caching·sub-agents 문서 (모두 2026-09-29 확인).
- 반영: 위임 기본값을 메인으로, 위임 조건·상한(동시 3, 요청당 5) 명시, VERIFY·소규모 기계적 작업 위임 제거,
  BUILD 1순위를 `executing-plans`로, EXPLORE 1순위를 직접 Read/Grep으로. 근거 문장: "delegates to subagents more readily …
  it multiplies cost and time when applied to small tasks … give explicit guidance on which scenarios warrant delegation,
  or set deterministic caps" (Prompting Claude Opus 5).
- 반영: 서브에이전트 effort는 정의 파일 `effort:`로 준다(이전 문장 "effort를 따로 못 준다"는 틀림 — sub-agents 문서에 `effort` 필드가 있다).
- 사실 갱신: Opus 5.5 기본 effort medium(Opus 5는 high), medium ≥ Opus 5 high, xhigh·max는 측정된 이득이 있을 때만,
  effort 변경은 Opus 5.5·Fable 5.1에서 캐시 유지.
- 회귀 미실행: 이 변경은 `eval/` 대리 A/B를 돌리지 않았다. 다음 구현 작업에서 서브에이전트 수·토큰을 이전 기록과 비교한다.

## 규모 등급 S·M·L (2026-09-29)

출처(2026-09-29 확인): Claude Code "Best practices"("If you could describe the diff in one sentence, skip the plan", 큰 기능은 인터뷰 → SPEC.md → 새 세션,
"Chasing every finding leads to over-engineering"), Google "Design Docs at Google"(구현 방법만 적는 문서면 코드를 먼저, 작은 개선은 1~3쪽),
Google eng-practices "Small CLs"(약 100줄), Amazon Type 1/Type 2 결정, Basecamp Shape Up(appetite·circuit breaker), Kiro Quick Spec,
게임 프로토타입 → 버티컬 슬라이스(Rami Ismail "Levelling The Playing Field").
- 반영: 등급별 경로 표(S 문서·리뷰 없음, M 1쪽 SPEC + 리뷰 1회, L 전체), 게임·도구 프로토타입은 버리는 프로토타입 먼저, NEXT.md 갱신, "다음 진행해" 라우팅.
- 미실행: `eval/` 대리 A/B. 다음 M 작업에서 단계 수·토큰을 이전 기록과 비교한다.

## 얇은 층으로 축소 (0.7.0, 2026-09-29)

- 근거: superpowers(obra/superpowers)가 계획·TDD·디버깅·검증·리뷰·브랜치 마무리를 이미 제공한다. 이 스킬의 고유 가치는 등급별 단계 선택,
  autopilot 핸드오프, ponytail·프론트 배선뿐이라 나머지를 지웠다. 단계별 복붙 템플릿(221줄)은 superpowers 없는 PC용 대체였는데 모든 PC에 설치하므로 삭제.
- ETHOS 1~3 삭제: 1(사용자 주권)·3(증거로 완료)은 전역 CLAUDE.md 작업 원칙과 superpowers verification이, 2(파일이 진실원)는 "상태 기록" 절이 대신한다.
- SPEC 자기채점 루프(7/10 미만이면 최대 3회 재작성) 삭제: "Prompting Claude Opus 5" — 이 세대는 스스로 검증하며 명시적 재확인 지시는 비용만 늘린다.
- evals.json 1·2번 단언을 새 경로에 맞게 수정. 회귀 미실행.

## ecc 구현 라우팅 제거 (2026-09-29)

- 실측(사용자 PC `skill_catalog.py --unassigned`): 항상 로드 설명문 약 74,490자(추정 1만 9천 토큰), ecc가 스킬 181·명령 76·에이전트 47.
- 구현 라우팅의 ecc 49개는 대부분 언어별 패턴·리뷰어·테스트 변형으로 superpowers·번들 명령과 겹치고, 효과를 잰 기록이 없다. 설계 쪽(autopilot)은
  9월 3일 스모크에서 ecc 조합이 값을 했으므로 유지하되, 플러그인은 그 프로젝트에서만 켠다(Claude Code `enabledPlugins` 범위: user < project < local).
- santa-method(ecc) 대신 `/security-review` + 다른 등급 fresh-reviewer 1명.

## 주의(변동 사항)

- Anthropic의 고전 "프리필(assistant 턴 미리 채우기)" 기법은 **Claude 4.6+에서 미지원**.
  대체: 시스템 프롬프트 직접 지시 / 구조화 출력 / 도구 호출. 템플릿은 프리필을 쓰지 않는다.
- 스타 수·버전은 조사 시점(2026-07, ponytail·ecc·Anthropic 행은 2026-09-03) 값이며 규칙의 근거는 "수렴"이지 "인기"가 아니다.

## 2026-10-14 덧대기·검증 공백 (1.6.0)

사건(search-real-estate, 2026-10-07 design 뒤 1주): 사용자 말마다 M SPEC을 새로 열어 기능 SPEC 폴더 20개·"검토 대기" 15개, NEXT.md 24KB(덮어쓰기 규칙 위반).
테스트(Node 11 suite·pytest)와 리뷰는 매번 통과했지만 전부 내가 쓴 SPEC 대비였고, PRD 성공 기준(SC-001~005)은 한 번도 측정하지 않았다.
세로축 값이 없는 시세 차트, 블록 23줄 나열, 뜻 없는 "참고 점수"가 리뷰를 통과했다. 이미 정한 결정(배포는 마지막에 한 번)을 다시 앞에 내놓아 사용자가 같은 말을 반복했다.
사용자 원문: 「내가 하는 멘트마다 거기에 덧대듯이 일을 하는거라면 기획스킬이든 뭔가 잘못 된거 아니야」 · 「리뷰한다고 한거도 다 너 보고싶은곳만 리뷰한거고 테스트 과정이나 검증이 전혀 없는거야」 · 「세상에 없는 서비스를 만들어 내는건데 내가 디테일을 잡아서 시키는일만 하는게 말이 되나?」

원인(규칙 원문): rules.md 첫 원칙이 "요청한 범위대로"뿐이고 목표 대조 단계가 없었다. design은 한 번 돌고 끝(목표 갱신 경로 없음). REVIEW 입력이 diff+SPEC뿐이라 생성자의 맹점을 공유. 동시 작업 수 제한 없음.

반영:
- rules.md: 목표 대조(goals.md)·기존 결정 재검토 금지·검증을 사용자에게 넘기지 않기·일상어·동시 작업 1+2·NEXT 덮어쓰기 강조, 모델별 지침 절.
- rules-models/<계열>-<버전>.md + 훅이 세션 모델로 골라 붙임. 문구는 Claude Code 번들 claude-api 2.1.296(모델 표 2026-10-06) shared/model-migration.md에서:
  Fable 5.1 = "Migrating to Claude Fable 5.1 › Behavioral shifts"(act/re-litigate, ground progress claims, give the reason, readability) + "… from Fable 5 › Behavioral shifts"(Delivering work 범위, scope and test coverage, surgical edits).
  Opus 5.5 = "Migrating to Claude Opus 5.5 › Behavioral shifts"(Opus 5 지침을 출발점으로 재확인, 프론트는 피할 패턴을 이름으로) + "Migrating to Claude Opus 5 › Behavioral shifts"(task scope expansion, self-check trap, communicating, deliverable length).
- build: 목표와 검증 공통 4가지(목표 대조·전제 도전·정답지 채점·눈가린 점검), 재정비 원인 2개(목표 표류·검증 공백), VERIFY·REVIEW·SHIP 줄. spec-template: 목표 연결·정답지 기준. design 규칙 11(goals.md·정답지 출처·목표 갱신 lite). ui: 의미 표 먼저, 차트 세로축 눈금·단위 확인.
- 외부 근거(별 수 2026-10-14 GitHub API): garrytan/gstack ★136k — `/office-hours`(전제에 반박, 좁은 첫 버전 제안)·`/plan-ceo-review`("Rethink the problem. Find the 10-star product hiding inside the request")·`/qa`·`/qa-only`(실제 브라우저, 재현→실패 테스트→수정). bmad-code-org/BMAD-METHOD ★54k + TEA 모듈(trace: 요구↔테스트 추적표, 게이트 PASS/CONCERNS/FAIL/WAIVED). github/spec-kit ★141k — checklist = "UNIT TESTS FOR REQUIREMENTS WRITING"(요구 문장 품질 점검). 통째 설치는 안 함: gstack 도구 30여 개가 build의 REVIEW·SHIP·ui와 겹쳐 규칙 충돌.
- 상충 처리: Opus 5 가이드는 "verify를 시키거나 서브에이전트로 재확인시키면 과잉 검증"이라 하고, Fable 5.1 가이드는 "fresh-context verifier sub-agents tend to outperform self-critique"라 한다. 눈가린 점검은 같은 코드를 다시 확인하는 일이 아니라 생성자가 모르는 관점(목표+앱만)의 인수 점검이라 기능당 1회로 두고, "한 번 더 확인" 류 지시는 넣지 않는다.
- 미실행: eval/ 회귀.

## 2026-10-16 받아쓰기 목표 (1.6.1)

사건: 1.6.0 규칙대로 기존 게임 프로젝트에 goals.md가 없어 "사용자 말을 날짜·원문으로 모아" 만들었다 — 조사 없이 NEXT.md·WORKLOG의 원문을 옮겨 적은 목표 5개.
사용자 원문: 「목표 문서 내가 요구한 내용을 토대로 딥 리서치를 해서 현재 모델에 맞는 프롬프트나 스킬을 적용해서 기획 설계를 해야지 곧이곧대로 하고 그렇게 말해서 말한대로 해준거다 같은 되지도 않는 방식으로 할거 같은 의도면 스킬 수정해라」

원인(규칙 원문): rules.md "goals.md — 사용자가 말한 목표를 날짜·원문으로 모은 것", build 목표 대조 "사용자 말을 날짜·원문으로 모아 먼저 만든다", design 규칙 11 "사용자가 한 말을 날짜·원문으로". 1.6.0이 막으려던 "시키는 일만 한다"를 목표 문서에서 그대로 되풀이했다.

반영: goals.md 정의를 "원문을 입력으로 깊이 조사해 세운 목표·완료 기준·정답지"로(rules.md·build·design 11). 기존 제품도 dev:design 목표 수립(lite)로 — 목표마다 A1 깊은 조사(deep-research 스킬 우선), 조사 프롬프트는 rules-models 「지금 모델」 지침대로. 안티패턴 A "받아쓰기 기획".

## 2026-10-17 역공학 도구 보강 (1.6.2)

사건: 게임 원작 클라이언트(32비트 윈도우 exe)를 rea + Ghidra 12.1.4 로 풀었더니 vtable 로만 불리는 창별 패킷 처리 함수를 함수로 못 잡았고, `procedure_callers` 가 "complete" 표시와 함께 생성자 1개를 빠뜨렸으며, rea objdump 출력은 16MiB 에서 잘렸다. 로컬 `objdump -d` + 스크립트로 메웠다.
사용자 원문: 「Rea 말이야 ghidra, ida, hooper 를 모두 사용해서 분석을 했는지 알려줄래」 → 「지금 추천 내용과 우리스킬에 aside cli 설치도해서 웹페이지 rea 할때같은 브라우저 직접조작이 필요할때 할 수 있게 sangchane 스킬 업데이트 해줄래」

출처(2026-10-17 확인): rea `docs/ida-provider.md`(IDA Pro attached·headless = mrexodia/ida-pro-mcp, IDA Free = 0xshlomil/ida-free-mcp native bridge, `REA_IDA_MCP_CONFIG`·`REA_ANALYSIS_PROVIDER=ida`) · `rea doctor` 의 provider 목록(ghidra·ida·hopper) · Aside 개발자 문서 docs.aside.com/help/developers(설치 스크립트, exec·repl·mcp) · `aside guide`·`aside guide repl`(CLI 1.26.1015.732) · gstack 이슈 #2902(`~/.local/bin` PATH, 앱이 켜져 있어야 함).
반영: reverse-engineering.md 3-1(분석기 둘 이상 · 기계어가 정답 · 근거 칸) · 3-2(Aside — 헤드리스로 안 될 때만, 관문 그대로, 설치·로그인은 사용자) · build EXPLORE 표 · design A1.
미실행: IDA Free 설치·rea 연결(사용자 계정 필요) · Aside 앱 로그인 뒤 `aside repl` 실제 조작.

## 2026-10-17 보이는 브라우저 기본 (1.6.3)

사용자 원문: 「보이는 브라우저 금지는 왜 그런 규칙 생긴지 모르겠거든 사이트가 허락 안할때만 헤드리스로 전환하는 방식으로 규칙 수정이 필요한 부분일거같다」. 옛 금지는 한 프로젝트 메모리(2026-09-24, 확인용 크롬 창이 자꾸 떠 앞 화면을 가림)였고 1.6.2 가 그것을 일반 규칙처럼 옮겼다.
반영: 3-2 를 「Aside 기본 → 사이트가 안 받으면·창이 필요 없으면 헤드리스」로. 해석 하나: 사이트가 **자동 조작 자체를 막는 것**(캡차·403·robots·약관)은 헤드리스로 바꾸면 우회가 되므로 바꾸지 않고 1절대로 멈춘다 — 「허락 안 할 때」를 Aside 가 그 사이트에서 거절·조작 불가인 경우로 읽었다.

## 2026-10-17 하네스·루프 — 외부 신호 게이트 (1.6.7)

사용자 원문: 「현재 스킬대로 할때 하네스, 루프 엔지니어링이 적용되는 구조인지 그렇지 않다면 딥 리서치로 github 스타 10만개 이상 수준의 방법을 찾아서 적용하는게 효과적이라면 적용해」.
판정(조사 에이전트, 파일:줄 대조): 하네스 부분(지도·진실원·주입은 있음, 기계적 강제 없음 — hooks.json은 SessionStart뿐), 루프 부분(상한·원장·재개는 superpowers가 공급, **외부 신호가 턴 종료를 막는 장치와 장시간 외부 작업 규칙이 없음**).
근거(별 수 2026-10-17 GitHub API): OpenAI "Harness engineering"(2026-02-11 — 환경 설계·피드백 루프, 불변식을 린터·CI로 기계 강제), Anthropic "Effective harnesses for long-running agents"(2025-11-26 — 실패 양상 "declares victory too early"), Anthropic "Building effective agents"(2024-12-19 — ground truth from the environment, 반복 상한), Claude Code 문서(Stop exit 2·`stop_hook_active`·연속 차단 상한 8, `/goal` = 소형 모델이 대화 증거로 완료 판정·백그라운드 30분 점검, 백그라운드 명령 30분 한도), garrytan/gstack 136,686★ `bin/gstack-verify-gate`(선언 명령·재진입도 재검사·상한 뒤 경고), obra/superpowers 300,693★(원장·상한 — 중복 금지), anthropics/claude-code 151,255★ `plugins/ralph-wiggum`(완료 약속 문자열 루프).
반영: Stop 훅 `hooks/verify-gate.sh`(AGENTS.md `<!-- dev:verify: 명령 -->` 선언 + M·L BUILD·VERIFY + 미커밋 변경일 때만, 3회 연속 빨강이면 경고 후 통과, 자체 시험 `hooks/test-verify-gate.sh` 6/6) · rules.md 세션 관리에 `/goal` 권하기 · VERIFY 행에 장시간 외부 작업은 시작/받기 분리 · spec-template 검증에 기대 출력.
반영 안 함: 완료 약속 문자열 루프(ralph-wiggum) — 종료 신호가 모델의 자기 선언이라 위 「자기 재채점 삭제」(Opus 5 지침)와 같은 부류. 새 진행 파일·SubagentStop 재확인 훅 — NEXT.md·tasks.md·superpowers 원장과 중복, 서브에이전트 재확인은 과잉.
모델 지침과의 관계: 게이트는 모델에게 「다시 확인하라」고 시키지 않는다 — 환경이 빨간 신호를 돌려줄 뿐이다.
계기 사건(메이플 측정 장면): 30분 실기기 측정을 한 스크립트가 `sleep`으로 붙들어 백그라운드 30분 한도에 잘릴 뻔함 → 시작/받기(`fetch`) 분리.

## 2026-10-17 세 분석기 실측 (1.6.4)

사용자 원문: 「IDA 로그인했어 rea로 분석 돌려봐」 · 「우선 그럼 hooper 까지 써서 비교는 해봐 그럼」 · 「테스트끝나는데로 스킬 플러그인 업데이트도 진행」.
측정(원작 게임 클라이언트 32비트 PE, rea 6.5.0): `rea xrefs <exe> 0x63b7d0 --provider ghidra|ida|hopper` → 57 · 113 · 113, objdump `call 0x63b7d0` 113. `rea function … 0x547230` → Ghidra 함수 아님 · IDA 0xb29 바이트 351줄 · Hopper 시작 0x54722e(채움 포함) 1,313줄.
찾은 함정: IDA Free 9.3 은 `-A` 에 「does not support the batch mode」, `-S` 에 「Unknown switch」 → 플러그인 환경 변수 자동 시작. 약관 동의 전에는 「License not yet accepted」. ida-free-mcp 1.1.2·1.1.3 완성본 `HOST = "0.0.0.0"`(rea 문서도 경고) → 127.0.0.1 빌드.

## 2026-10-17 위임과 메인 컨텍스트 (1.6.8)

사용자 원문: 「그런데 루프 엔지니어링이랑 하네스? 보면 작업별로 서브에이전트에서 해서 메인 컨텍스트는 차지 안하게 하던데 효과적인게 맞다면 적용해서 스킬 패치해」.
판정(조사 에이전트 sonnet, 원문 인용 대조): **조건부로만 효과**. 「작업마다 무조건 위임」이 낫다는 1차 근거는 없다.
근거(2026-10-17 확인):
- Anthropic "Effective context engineering for AI agents" — 서브에이전트는 수만 토큰을 쓰고 1,000~2,000 토큰 요약만 돌려준다(메인 컨텍스트 절약의 실제 기전).
- Claude Code 문서 sub-agents — 곁가지 일이 다시 안 볼 검색 결과·로그·파일 내용으로 메인을 덮을 때, 스스로 끝나고 요약을 돌려줄 수 있을 때 쓴다. 잦은 왕복·계획·구현·시험이 맥락을 공유하는 단계·빠른 소규모 수정은 메인에서.
- Anthropic "How we built our multi-agent research system" — 멀티에이전트는 채팅의 약 15배 토큰. 의존이 많거나 같은 맥락을 공유해야 하는 일은 맞지 않고, 코딩은 연구보다 병렬화할 몫이 적다. 브리프가 부실하면 중복·누락.
- Cognition "Don't Build Multi-Agents" — 행동에는 암묵적 결정이 실리고, 나뉜 에이전트의 결정이 어긋나면 결과가 나빠진다.
- obra/superpowers subagent-driven-development — 작업마다 새 서브에이전트 + 리뷰를 쓰지만 비용을 스스로 적고, 구현 서브에이전트 병렬은 금지.
- Anthropic "Effective harnesses for long-running agents" — 핵심은 세션마다 새 컨텍스트 + 진행 파일·git 으로 상태 복구 + 한 번에 기능 하나. 이 플러그인의 NEXT.md·`/clear` 권하기가 이미 같은 일을 한다.
반영: 위임하는 경우에 「출력이 길고 다시 볼 일 없는 일」, 위임하지 않는 경우에 「맥락을 이어 가는 연속 구현 단계」, 같은 파일·같은 결정 병렬 위임 금지, 브리프(목표·범위·정한 결정·형식·길이 상한)와 반환 확인(핵심은 경로·줄로).
반영 안 함: 작업마다 무조건 위임(비용 배수·결정 어긋남, 위 근거) · 요청당 5개 상한 삭제(조사는 수치 근거가 없다고 했지만 2026-09-29 사용자 관찰 「에이전트가 필요 이상으로 돈다」가 계기라 유지).
회귀 미실행: `eval/` 대리 A/B 를 돌리지 않았다.

## 2026-10-21 게임 이식 (1.7.0)
사용자 원문: 「지금까지 메이플 만들면서 개발 순서나 시행착오 구현 테스트 같은 전반적인 노하우 정리해서 sangchane dev 스킬에 반영해서 플러그인 업데이트해」 · 「Pc 게임을 모바일로 구현할때 필요한 노하우도 함께」.
출처(1차 — 실제 프로젝트 기록): 메이플 저장소 `WORKLOG.md`(2026-10-17~21 History 전체)·`PLAYBOOK-from-LOD.md`(LOD 6주 정리)·`docs/prd/decision-log.md`·`docs/prd/의도적-변경.md`·`docs/current-system-analysis/10-client-rules.md`·SPEC 01~30, 그리고 이 세션(SPEC 30 2차 스킬 — 역공학 위임·RE 번호 겹침·서버가 굴리는 파이널 어택).
승격 기준: 두 프로젝트(LOD·메이플)에서 반복됐거나, 한 번이라도 데이터 손실·복제·서버 사망·사용자 재지시로 이어진 것만 `game-port.md`에 넣었다. 수치(벡터 수·정답지 맞은 수)는 그 날의 실측이다.
반영: 새 참조 `game-port.md`(순서·정답 층·서버 권위 예측·시험 층과 흔들림 원인·모바일 조작·운영·시행착오 표·사용자와 일하기), `reverse-engineering.md` 3-3(역공학 서브에이전트 위임), build 본문 두 곳·design 규칙 13 ⑤에서 가리킴.
반영 안 함: 엔진 이름 고정(TS+Phaser+Capacitor는 메이플의 선택 — 규칙은 「웹 가능성을 먼저」까지), 메이플 고유 수치(공격 판정 여유·상수 값)는 프로젝트에 남김.
회귀 미실행: `evals/`를 돌리지 않았다(참조 문서 추가라 라우팅 변화 없음).

## 2026-10-25 진행 장부 — 한 번에 하나·통과는 출력 뒤·할 일 끝 ≠ 목표 (0.11.0 · 플러그인 1.8.0)

근거(2026-10-25 확인): Anthropic 「Effective harnesses for long-running agents」(기능 목록 전부 `"passes": false` 로 시작 · 「work on only one feature at a time」 · 「It is unacceptable to remove or edit tests」 · 실패 양상 「marks features as done prematurely」) · anthropics/claude-code 153,282★ `plugins/ralph-wiggum`(「Always rely on `--max-iterations` as your primary safety mechanism」) · gsd-build/get-shit-done 64,230★ `agents/gsd-verifier.md`(「Task completion ≠ Goal achievement」·「Do NOT trust SUMMARY.md claims」) · Claude Code `/goal` 문서(조건에 턴 상한).
반영: 목표와 검증 6번 — tasks.md 줄마다 `검증:`·`통과:` · 출력 본 뒤에만 예 · 시험 고쳐 통과 금지 · 새 세션은 첫 「아니오」부터 · 전부 예여도 3번 정답지 채점까지 · 루프 권할 때 반복 상한.
1.6.7 결정과의 관계: 새 진행 파일·완료 약속 문자열 루프는 여전히 안 쓴다(tasks.md 를 장부로 쓰고, ralph 에서는 반복 상한만 가져옴).

## 2026-11-16 작업 방식 7가지 — 버그 분류·리팩토링 버그 확률·오픈소스 스카우트·마무리 (0.12.0 · 플러그인 1.11.0)
사용자 원문: 프롬프트 6개(상태 머신 헌터 · 오픈소스 스카우트 · 버그 분류기 · 마무리 해결사 · CI 감사관 · 재설계자)와 「리팩토링 변경 사항을 적용할 때 버그가 발생할 가능성을 줄여줘. 현재 버그가 유입될 확률을 먼저 분석한 다음, 설계를 개선하고 목표치(x%)에 도달할 때까지 다시 측정하는 과정을 반복해」 → 「이내용대로 작업할 수 있도록 하고 해당 내용을 내 스킬에 적용할 수 있도록해」.
반영: build — 버그 경로 앞 빈도×심각도(곱 5 미만은 이슈만) · 리팩토링 경로 · EXPLORE 오픈소스 비교. 새 스킬 audit — 상태 머신 헌터 · CI 감사관 · 재설계자(보고서 먼저). rules — 「계속할까요?」 금지 · 지우기 전에만 묻기 · 끝 보고 요점 먼저.
판단(내 것, 외부 조사 안 함): 「버그 유입 확률」은 잴 수 없어 대리값으로 변이 시험의 놓친 비율을 썼다 — 바꿀 코드에 작은 실수를 넣었을 때 시험이 통과시키는 비율. 언어마다 도구(Stryker·mutmut)가 다르고 Deno 는 붙이기 어려워 글자 단위 변이 스크립트(`scripts/bug_odds.py`)로 했다. 형 검사에서 깨지는 변이도 「잡음」으로 세는 한계는 코드 주석에 적었다. 목표치 기본 10% · 최대 5바퀴는 내가 정한 값이다.
회귀 확인(1.11.1): 새 맥락 검토관(sonnet)에게 요청 12개(기존 evals 4 + 새 8)의 경로를 문서만 보고 판정시켰다 — 12/12 예상과 같음. 그때 나온 내 문서끼리의 충돌 둘(「정리해」가 버그 목록·리팩토링 두 곳에 걸림 · audit ① 이 「찾아」만 해도 고치기까지 감)을 고쳤다. 나머지 셋(goals.md 없을 때 design lite vs M · M 의 tasks.md · 리뷰 새 맥락 vs 메인)은 원래 있던 것이라 두었다.
「삭제 전에만 묻기」 범위: 파일·데이터·갈래·기능·이슈. 내가 방금 쓴 줄을 고쳐 쓰는 것은 뺐다(빼지 않으면 모든 수정이 질문이 된다).

## 2026-11-16 규칙 출력 초과 되풀이 막기 · 문서 충돌 다섯 (0.12.1 · 플러그인 1.12.0)
사용자 원문: 「손대지 않은 것들 다 고쳐 규칙출력 초과도 자꾸 반복되는데 반복되지 않도록 고쳐」.
원인(측정): rules.md 15,645자를 훅 출력 하나로 냄 → 한도 10,000자 초과. 크기 시험 `hooks/test-session-start.sh` 는 1.9.8 부터 있었지만 돌리는 장치가 없어 1.10.0 · 1.11.0 이 넘긴 채 올라갔다.
반영: 훅을 절 경계 두 조각으로(조각마다 9,300자 안, 지금 합 15,5xx자 · 남는 자리 약 3,000자) · 시험이 조각 수 초과·빠진 줄을 잡음 · `tools/check.sh` 를 커밋 훅·GitHub CI 에 걸음. 조각을 셋 이상으로 늘리지 않는 이유: 규칙은 매 세션 컨텍스트를 먹는다 — 넘치면 줄이거나 references 로 옮기는 것이 맞다.
충돌 다섯(1.11.1 검토관 보고): rules 작업 원칙 1(goals.md 없으면 design) vs 규모 판정 M 프로토타입 → 프로토타입은 FRAME 이 목표를 대신 · build M 경로에 「사용자가 tasks.md 를 요청하면 PLAN」 · rules 위임 「같은 맥락 재검토는 메인」 vs build REVIEW 새 맥락 → 메인은 구현 중 자기 점검, 최종 리뷰 1회만 새 맥락 · 「모르는 도메인」 L 은 새 제품일 때, 기존 제품에 새 기술 기능 하나는 M · 리팩토링은 M(돈·인증·DB 면 리뷰 1회 더).

## 2026-11-22 규칙 넘침이 되풀이된 진짜 원인 — 재는 단위가 OS 마다 달랐다 (플러그인 1.15.1)
사용자 원문: 「이거 왜 자꾸 넘치게 되는건지 제대로 파악해서 반복안되도록 정리하고 … 근본적인 해결 방법을 조사해봐」.
측정: macOS awk(20200816)는 `LC_ALL=C.UTF-8`·`en_US.UTF-8` 에서도 `length("가나다")` = 9(바이트). 리눅스 gawk 는 3(글자). Claude Code 한도는 「10,000 characters」, 출력마다 따로(공식 hooks 문서).
rules.md 판별 크기(글자 / 바이트): 1.8.1 5,214 / 10,848 · 1.9.8 7,185 / 14,744 · 1.11.0 7,543 / 15,515 · 1.12.0 7,942 / 16,277 · 1.14.0 9,166 / 18,480.
결론: 1.9.8 에서 규칙을 따로 낸 뒤로 규칙은 한 번도 10,000 글자를 넘지 않았다. 1.10.0 · 1.11.0 「초과」와 1.12.0 의 「15,645자」는 Mac 에서 바이트를 잰 헛경보였다. 1.12.0 이 넣은 조각 나누기도 같은 단위로 잘라, 1.14.0 에서 Mac 만 조각 3 이 생겨 끝 절(「세션 관리」 1,053자)이 세션에 실제로 빠졌다. GitHub CI 는 리눅스(글자)라 통과했다 — 한 OS 에서만 도는 시험이 다른 OS 의 고장을 못 봤다.
반영: 글자 수 = 바이트 모드(`LC_ALL=C`) awk 에서 UTF-8 이어지는 바이트(0x80~0xBF)를 뺀 길이(mawk · gawk · macOS awk 같은 답, Docker ubuntu mawk 로 확인). 크기 시험 0) 이 「가나다」= 3 글자와 python `len(rules.md)` 맞대기를 먼저 본다. CI 를 ubuntu · macos · windows 셋에서 돌린다. 조각 나누기는 그대로 두되(두 조각 ≈ 19,000 글자 자리) 지금 규칙은 첫 조각 하나에 다 들어간다. 「조각 셋 이상 금지」 결정은 그대로 — 단위가 맞으니 다시 넘칠 때만 줄인다.

## 2026-11-22 정비 문체를 안 지키던 원인 (플러그인 1.16.0)
사용자 원문: 「항공정비어로 답변하는거도 계속 안지키던데 두가지 모두 근본적인 해결 방법을 조사해봐」 → 고침 셋 다.
측정(`tools/ste_measure.py` 와 같은 검사, 이 PC 대화 기록 10-26~11-22, 300자 넘는 끝 보고 805개): 1항 첫 줄 결론 지킴 32%, 모든 항목 통과 23%, 화살표 잇기 14%, 풀지 않은 약어 6%, 90글자 넘는 문장 거의 없음. 첫 줄 실제 모양(859개): 설명으로 시작 57% · 결론 30% · 영어·코드로 시작 8% · 「~하겠습니다/네」 5% · 「등급:」 1%.
원인: ① 규칙끼리 충돌(「응답 첫 줄에 등급」 vs 「첫 줄은 결론」) ② 문체가 세션 시작 주입 묶음(9,166 글자) 30여 줄 중 하나 — 공식 output-styles 문서 「Claude Code sends the active style's instructions with every request」, 세션 시작 주입은 다시 보내지 않는다 ③ 재는 장치 없음(크기 시험은 있었고 문체 시험은 없었다). 공식 hooks 문서: Stop 훅 입력에 `last_assistant_message`, `decision: block` + `reason` 이면 Claude 가 이어서 고친다.
반영: 충돌 정리 · `output-styles/ste-korean.md`(`force-for-plugin: true`, `keep-coding-instructions: true`) · Stop 훅 `ste-check.sh`(한 번만 돌려보냄) · 측정 도구로 다시 잰다. 버린 대안: 매 질문마다 UserPromptSubmit 으로 문체를 다시 넣기(출력 스타일이 같은 일을 공식 경로로 한다), 규칙 글을 더 세게 쓰기(Opus 5.5 지침: 일반적인 강조는 효과가 없다).

## 2026-12-24 문체 검사는 통과하는데 못 알아듣는다 · 과한 제한 (플러그인 1.23.0)
사용자 원문: 「항공정비어로 답변 하라고 한거 정말 잘 안지켜지던데」 「항공정비어로 간단하고 쉽게 답변해 불필요하게 너무 길어」(12-15) 「일감 6 이런 표현도 하나도 못 알아듣겠던데」(11-30) 「1번 말투는 왜 고정하는지 모르겠네」 「요청한 만큼만 하라 이건 빼고」.
측정(이 PC 대화 기록): 12월 끝 보고의 98% 가 1.16.0 검사를 통과했다. 그 답의 길이는 가운데 값 939자 · 18줄이었다. 「무슨 말이야」가 나온 답의 원인은 긴 글, 내가 지은 말, 번호 이름, 묻지 않는 「답이 필요합니다」였다. 옛 검사는 이것을 하나도 재지 않았다. 훅이 돌려보낸 답 15개를 읽으니 12개는 원래 글도 읽는 데 문제가 없었다.
비교: 사용자가 못 알아들은 답 6개의 내용을 옛 문체와 새 문체로 한 번씩 다시 쓰게 했다(Opus 5.6, medium). 평균 1,120자에서 541자로 줄었다. 한 번씩만 돌린 작은 시험이고, 사용자가 읽고 판정한 것은 아니다.
과한 제한 점검: 다섯 명이 나눠 읽고 두 명이 반박했다. 41건 중 21건 인정, 20건 「맞지만 작다」. dev 규칙 때문에 구현을 거절하거나 멈춘 기록은 45일 동안 찾지 못했다. 그래서 규칙을 지우지 않고 적용 범위를 좁혔다. 남겨 둔 것: 리팩토링 버그 확률 재기(사용자 요청). ui 의 출발점(74개 사이트)과 의미 표 범위는 같은 날 1.24.0 에서 풀었다(사용자 「디자인 자유롭게 하고 전화번호 같은 값은 남겨서 배포해」).
되돌릴 때: 「시킨 것만」 문장은 「말마다 덧대듯 일한다」는 옛 지적에서 나왔다. 그 불만이 다시 나오면 `rules-models/opus-5-6.md` 의 범위 절부터 본다.

## 2026-11-27 서버 없는 코어에서 현업 바닥선이 통째로 빠짐 (플러그인 1.20.0)
사용자 원문: 「Rust에 서비스 레이어도 나누고 dev 코드구현 규칙과 이외에 내가 언급못하는 현업 수준의 블라인드 스팟 채워가면서 작업하고 있는거지?」 · 「dev구현 스킬에도 업데이트해 해당 부분들이 없다는거 아냐」.
사실(FM2012 이식, Rust 워크스페이스 60바퀴): 크레이트는 규칙 둘뿐. 실행 파일이 세계 고리 칸(`squads` · `nation`)을 바로 읽음. 설정 검사 없음(팀 30 개를 넣으면 경기가 남은 채 끝남). 같은 씨앗 시험 없음. 인자 오류는 `panic`. `cargo clippy` · `cargo fmt` 는 설치 안 됨, 게이트는 `cargo test` 만.
원인: ① `engineering-baseline.md` 「서버·DB가 없는 정적 도구면 해당 없음 + 사유」 — 시뮬레이션 코어가 이 줄로 표 전체를 건너뜀 ② build 공통 5 가 「SPEC마다」만 대조 — 바퀴·차수로 도는 이식 일에는 SPEC 이 없어 한 번도 안 돎 ③ 바닥선 16(품질 도구)이 「도구가 실제로 도는가」를 안 봄.
반영: 바닥선 「서버 없는 코어」 18~22(서비스 층 · 결정성 · 바깥 값으로 죽지 않음 · 배포 대상 빌드 · 성능 예산 · 저장 판 번호) · 해당 없음은 6·7·11~14 만 · 16 에 「설치 안 됨도 실패」 · build 공통 5 에 SPEC 없는 바퀴의 시작 점검 · game-port 1절에 첫 워크스페이스 층 나누기. 프로젝트 쪽은 같은 날 `sim-service` 크레이트 · fmt · clippy 0 · 결정성 시험으로 고침.

## 2026-12-23 Opus 5.6 · Fable 5.2 지침 (0.12.2 · 플러그인 1.22.0)
사용자 원문: 「opus 5.6 으로 업데이트 됐는데 지금 검색기능 만든걸로 검색해서 스킬도 최적화 해서 업데이트하자」.
읽은 것: 번들 claude-api 스킬 2.1.357 `shared/model-migration.md`(5.6 · 5.5 · 5 · Fable 5.2 절) · `prompt-audit.md` · https://claude.dev/blog/getting-the-most-out-of-opus-5-6 (2026-12-21) · platform.claude.com 「Prompting Claude Opus 5.6」 · code.claude.com model-config · prompt-caching · 유튜브 영상 7개(1개는 자막 없음).
기준: 규칙을 바꾸는 근거는 공식 문서만. 영상에만 있는 말은 넣지 않았다. 사용자가 날짜와 함께 말한 규칙은 약하게 하지 않았다.
점검: 고칠 곳 38개를 찾고 따로 검토해 1개를 버렸다(설계 템플릿에 「많이 읽지 마라」 더하기 — 이 저장소에서 본 적 없는 문제).
Fable 5.2 기본 effort: API 는 `high`, Claude Code 는 `medium`(model-config 779행). 두 값이 다르다.
비교(`claude -p`, Opus 5.6, `medium`, 파일 4개짜리 저장소, 버그 하나, 3번씩): 옛 지침 opus-5-5.md 와 새 지침 opus-5-6.md 모두 3/3 고침, 바뀐 파일 같은 2개. 시험 실행 횟수 2·1·1 대 1·1·2, 출력 토큰 평균 1,068 대 1,168. 차이 없음 — 작은 과제라 확인량 문구의 효과는 드러나지 않는다. 첫 비교는 버렸다(PowerShell 을 허용하지 않아 새 지침 쪽 시험이 막힘).
아직 안 한 것: 긴 과제에서 비교, design `effort: high` 를 `medium` 과 비교.

## 2026-12-31 obscura — 글 읽기에만 (플러그인 1.26.1)
사용자 원문: 「Sangchane dev 에 obscura? 적용하는게 효과 있는지 확인하고 있다면 적용해」.
측정(obscura 0.3.0, 맥 arm64, 봇 차단을 피하지 않는 기본판, `--obey-robots`):
- 글 읽기, 공개 페이지 12개. 정답은 Chromium 화면 글(15자 넘는 줄). obscura 는 11개에서 Chromium 과 같거나 한 줄 모자랐고, 나머지 1개(bundlephobia)는 봇 확인 화면이라 둘 다 못 읽었다. 스크립트를 안 돌리는 읽기(curl)는 9개에서 같았고 2개에서 크게 빠졌다(50/173 · 1/24).
- 지금 쓰던 Jina 와 4개 비교: nohitjerome 97/173 대 173/173 · quotes.toscrape.com/js 1/24 대 24/24 · vite 54/73 대 72/73 · raventome 108/129 대 129/129. 뒤의 둘은 주로 메뉴 같은 곁가지 글이다. Exa 는 앞의 두 페이지 본문을 대부분 읽었다.
- 속도는 Chromium 과 비슷하다(한 페이지 1.8~3.3초 대 2.4~3.5초). 빠르다는 공식 표(51ms 대 500ms)는 다시 나오지 않았다. 메모리 40~112MB.
- 화면 검사(`ui-check` 나쁜 견본): Chromium 실패 7종, obscura 2종(`h-scroll` · `font-sizes`). 맥 글꼴 폴더를 줘도 같았다. 기본 설정의 스크린샷은 한글이 네모로 나왔다.
판단: 화면 확인에는 안 쓰고, 읽은 글이 비었거나 빠졌을 때의 다음 수단으로만 넣었다. ★ 47,130 으로 흡수 기준 1항(5만)에 못 미치지만 스킬이 아니라 명령 하나이고, 재서 이득을 확인했다.
재지 않은 것: WebFetch 직접 비교, 윈도 판.
