#!/usr/bin/env python3
"""Claude가 일을 Codex에 나눠 맡길 때 쓰는 실행기 — 일 종류로 모델·reasoning effort를 고르고 `codex exec`로 넘긴다.

  python3 <dev>/tools/codex_run.py --kind build -C <저장소> -o <결과.md> <지시문 파일>
  종류(서브에이전트 모델 고르기와 같은 기준, rules.md 「모델·effort·위임」):
    bulk     기계적 대량(이름 바꾸기·문구 일괄)      → 빠른 모델 · low
    survey   패턴 반복·조사·문서 정리              → 주력 모델 · medium
    build    기능 하나 구현(M)                    → 주력 모델 · high
    judge    판단 집약(역분석·불변식·보안·설계, L)  → 최상위 모델 · high
    research 원인 불명·장기 조사                   → 최상위 모델 · xhigh
모델 이름은 Codex가 받아 둔 목록(~/.codex/models_cache.json)의 설명으로 고른다 — 새 모델이 나와도 이 파일을 안 고쳐도 된다.
--model·--effort로 직접 줄 수 있다. 긴 일은 --resume-on-limit: 사용량 한도로 멈추면 창이 새로 시작할 때까지 기다렸다가 앞 회차 보고를 붙여 남은 일부터 다시 맡긴다(이미 도는 일에 이어 붙일 때는 --only-if-limited). 맥락(NEXT 블록 + Claude 메모리 목록 + 지시문으로 돌린 프로젝트 질문 훅 + --query로 찾은 그래프 노드)은 이 실행기가
지시문 앞에 직접 붙인다 — Codex 훅(hooks/codex-context.py)은 사용자가 /hooks로 승인해야 돌아서(명령 해시 신뢰), 승인 전에도 같은 맥락이 가게.
지시문은 표준 입력(-)으로 주고 닫는다 — 열어 두면 「Reading additional input from stdin」에서 멈추고(2026-10-26), 윈도우 codex.cmd는 인자의 |·줄바꿈을 깬다(2026-10-30)."""
import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

KINDS = {  # 종류 → (모델 설명에서 찾을 말, effort)
    "bulk": ("Fast and affordable", "low"),
    "survey": ("Latest workhorse", "medium"),
    "build": ("Latest workhorse", "high"),
    "judge": ("Frontier", "high"),
    "research": ("Frontier", "xhigh"),
}
ORDER = ["low", "medium", "high", "xhigh", "max", "ultra"]
CODEX_HOME = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
STOP_USED = 90  # 쓴 비율(%)이 이 이상이면(남은 사용량 10% 이하) 새 일을 맡기지 않고, 맡긴 일은 정리해 끝내게 한다 — Claude가 이어서 한다(사용자 2026-10-31)
PREAMBLE = """[Claude가 나눠 맡긴 일 — Claude Code 세션과 같은 조건으로 한다]
- 이 저장소의 AGENTS.md(네비게이션·규약·검증 게이트)를 먼저 따른다. 근거·구조는 grep으로 헤매기 전에 AGENTS.md에 적힌 볼트 인덱스·질의 도구·그래프부터 본다.
- 아래 「맥락」은 Claude 세션이 받는 것과 같은 NEXT 블록과 이 요청에 걸린 볼트·그래프 노트다. 그 노트부터 본다.
- 노트에 이미 적힌 결론(값·근거 주소)은 다시 조사하지 않고 그대로 쓴다. 조사는 노트에 없는 빈칸만 한다(사용자 2026-11-02 「rea를 몇 번을 하는 거야」).
- 빈칸을 실행 파일에서 찾을 때는 MCP `rea`(reverse-engineer-anything 스킬)를 먼저 쓴다 — 함수 디컴파일·호출자·xref. objdump·grep은 rea가 못 할 때만. 찾은 결론은 같은 작업에서 볼트 노트에 올려 다음에 다시 찾지 않게 한다.
- 끝나면 한국어로 보고한다: 한 일 · 바꾼 파일 · 검증 명령과 결과 줄 · 못 한 것.
- 단계 사이마다 `python3 {runner} --usage`로 남은 사용량을 본다. 「stop」이 true면(남은 것 10% 이하) 새 단계를 시작하지 말고, 지금까지 한 것·바꾼 파일·남은 일을 보고하고 끝낸다 — Claude가 이어서 한다.

"""


def usage() -> dict | None:
    """Codex 세션 기록(sessions/**/*.jsonl)의 마지막 rate_limits — 5시간·1주 창 중 큰 쓴 비율. 창이 이미 새로 시작했으면 0으로 본다. 기록이 없으면 None."""
    files = sorted((CODEX_HOME / "sessions").glob("*/*/*/*.jsonl"), key=lambda f: f.stat().st_mtime, reverse=True)
    for f in files[:5]:
        with open(f, "rb") as h:
            h.seek(max(0, f.stat().st_size - 262144)); tail = h.read().decode("utf-8", "ignore")  # 기록은 길다: 끝 256KB만
        for line in reversed(tail.splitlines()):
            if '"rate_limits"' not in line: continue
            wins = re.findall(r'"used_percent":([0-9.]+),"window_minutes":(\d+),"resets_at":(\d+)', line.split('"rate_limits"', 1)[1])
            if not wins: continue
            used = max(float(u) if int(r) > time.time() else 0.0 for u, _, r in wins)
            return {"used": used, "stop": used >= STOP_USED, "windows": [{"minutes": int(m), "used": float(u), "resets_at": int(r)} for u, m, r in wins]}
    return None


def context(cd: str, text: str, query: str) -> str:
    """Codex 훅과 같은 함수로 NEXT 블록 + Claude 메모리 목록 + 프로젝트 질문 훅 출력 + 그래프 질의(query)"""
    spec = importlib.util.spec_from_file_location("codex_context", Path(__file__).resolve().parent.parent / "hooks" / "codex-context.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    root = mod.project_root(Path(cd).resolve())
    parts = [mod.next_block(root), mod.memory_index(root),
             mod.prompt_hooks(root, {"prompt": text, "cwd": str(root), "hook_event_name": "UserPromptSubmit"}), mod.graph_hits(root, query)]
    return "## 맥락\n" + "\n\n".join(p for p in parts if p) + "\n\n## 할 일\n" if any(parts) else ""


def pick_model(kind: str) -> tuple[str | None, list[str]]:
    """(모델 이름, 그 모델이 받는 effort 목록) — 목록 파일이 없거나 맞는 설명이 없으면 (None, []) = Codex 기본 모델"""
    try:
        models = json.loads((CODEX_HOME / "models_cache.json").read_text(encoding="utf-8"))["models"]
    except (OSError, ValueError, KeyError):
        return None, []
    want = KINDS[kind][0]
    for m in models:
        desc = m.get("description") or ""
        if want in desc and "Older" not in desc:
            return m["slug"], [lv["effort"] for lv in m.get("supported_reasoning_levels", [])]
    return None, []


def fit_effort(effort: str, supported: list[str]) -> str:
    """모델이 못 받는 단계면 받는 것 중 가장 가까운 아래 단계(없으면 가장 낮은 것)"""
    if not supported or effort in supported:
        return effort
    lower = [e for e in supported if e in ORDER and ORDER.index(e) <= ORDER.index(effort)]
    return max(lower, key=ORDER.index) if lower else supported[0]


def reset_wait(u: dict) -> float:
    """한도에 걸린 창(쓴 비율 STOP_USED 이상)이 모두 새로 시작할 때까지 남은 초. 걸린 창이 없으면 0."""
    hit = [w["resets_at"] for w in u.get("windows", []) if w["used"] >= STOP_USED and w["resets_at"] > time.time()]
    return max(0.0, max(hit) - time.time()) if hit else 0.0


CONTINUE = """

## 이어서 하기 ({n}회차) — 실행기가 붙임
앞 회차는 Codex 사용량 한도(남은 것 10% 이하)로 멈췄고, 사용량이 다시 찬 뒤 실행기가 이 일을 다시 맡겼다.
앞 회차 보고(같은 파일 `{out}` 에 있던 것)는 아래와 같다. 이미 끝낸 단계·명령은 다시 하지 말고 남은 일부터 한다.
남은 일이 없으면 앞 보고를 그대로 마지막 답으로 낸다. 보고는 앞 회차 것과 합쳐 완전한 한 장으로 쓴다.

--- 앞 회차 보고 ---
{prev}
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    if "--usage" in sys.argv:  # Codex가 일하는 중에 스스로 확인한다(PREAMBLE)
        print(json.dumps(usage(), ensure_ascii=False))
        return 0
    ap.add_argument("--kind", choices=KINDS, required=True)
    ap.add_argument("--model")
    ap.add_argument("--effort", choices=ORDER)
    ap.add_argument("-C", "--cd", required=True, help="Codex가 일할 저장소")
    ap.add_argument("-o", "--out", required=True, help="Codex 마지막 답을 쓸 파일")
    ap.add_argument("prompt", help="지시문 파일(- 이면 표준 입력)")
    ap.add_argument("--query", help="그래프에서 먼저 찾을 질문(없으면 지시문 첫 줄)")
    ap.add_argument("--timeout", type=float, default=30, help="분. 넘으면 Codex를 끊고 종료 코드 4 — Claude가 상태를 보고 직접 이어 한다")
    ap.add_argument("--add-dir", action="append", default=[], help="저장소 밖에 쓰기를 허용할 폴더(여러 번). 시험 환경 폴더 등 — codex exec --add-dir")
    ap.add_argument("--net", action="store_true", help="쓰기 샌드박스 안에서 네트워크 허용(127.0.0.1 시험 서버·로컬 SQL 접속)")
    ap.add_argument("--resume-on-limit", action="store_true",
                    help="사용량 한도(남은 10%% 이하)로 멈추면 한도 창이 새로 시작할 때까지 기다렸다가 앞 회차 보고를 붙여 남은 일부터 다시 맡긴다(사용자 2026-11-30)")
    ap.add_argument("--max-rounds", type=int, default=6, help="--resume-on-limit 회차 상한")
    ap.add_argument("--only-if-limited", action="store_true",
                    help="첫 회차를 돌리지 않고, 앞서 다른 실행이 한도로 멈췄을 때만 이어 한다(이미 돌고 있던 일에 이어 붙일 때)")
    ap.add_argument("--dry-run", action="store_true", help="고른 모델·명령과 붙일 맥락을 보이고 돌리지 않음")
    a = ap.parse_args()
    u = usage()
    if u and u["stop"] and not a.dry_run and not a.resume_on_limit:
        print(json.dumps({"refused": "Codex 남은 사용량 10% 이하 — Claude가 직접 한다", **u}, ensure_ascii=False), flush=True)
        return 3
    text = sys.stdin.read() if a.prompt == "-" else Path(a.prompt).read_text(encoding="utf-8")
    ctx = context(a.cd, text, a.query or next((l.strip("#- ") for l in text.splitlines() if l.strip("#- ")), ""))
    model, supported = (a.model, []) if a.model else pick_model(a.kind)
    effort = fit_effort(a.effort or KINDS[a.kind][1], supported)
    # 윈도우는 codex가 npm 껍데기 codex.cmd라 이름만으론 못 찾고(WinError 2), cmd.exe가 인자의 |·줄바꿈을 깬다 — 실행 파일은 which로, 지시문은 표준 입력(-)으로(2026-10-30)
    cmd = [shutil.which("codex") or "codex", "exec", "-C", a.cd, "-o", a.out, "-c", f'model_reasoning_effort="{effort}"', *(["-m", model] if model else []),
           *[x for d in a.add_dir for x in ("--add-dir", d)], *(["-c", "sandbox_workspace_write.network_access=true"] if a.net else []), "-"]
    print(json.dumps({"kind": a.kind, "model": model or "(Codex 기본)", "effort": effort, "cd": a.cd, "out": a.out, "add_dir": a.add_dir, "net": a.net}, ensure_ascii=False), flush=True)
    if a.dry_run:
        print(ctx)
        return 0
    head = PREAMBLE.format(runner=Path(__file__).resolve()) + ctx

    def run_once(body: str) -> int:
        try:
            return subprocess.run(cmd, input=head + body, text=True, encoding="utf-8",
                                  env={**os.environ, "DEV_CONTEXT_INLINE": "1"}, timeout=a.timeout * 60).returncode
        except subprocess.TimeoutExpired:  # 무한정 기다리지 않는다(사용자 2026-10-31)
            print(json.dumps({"timeout_min": a.timeout, "out": a.out, "usage": usage()}, ensure_ascii=False), flush=True)
            return 4   # 입력을 다 주고 닫으니 「Reading additional input from stdin」에서 멈추지 않는다

    if not a.resume_on_limit:
        return run_once(text)
    code, rnd = 0, 0
    if not a.only_if_limited:
        if u and u["stop"]:
            rnd = -1  # 시작부터 한도 — 기다렸다가 첫 회차를 그대로 맡긴다
        else:
            code, rnd = run_once(text), 1
    while rnd < a.max_rounds:
        u = usage()
        if not (u and u["stop"]):
            return code  # 한도로 멈춘 게 아니다 — 끝
        wait = reset_wait(u)
        print(json.dumps({"limited": True, "round": max(rnd, 0), "wait_min": round(wait / 60), "resume_at": time.strftime("%Y-%m-%d %H:%M", time.localtime(time.time() + wait + 120))}, ensure_ascii=False), flush=True)
        time.sleep(wait + 120)
        out = Path(a.out)
        prev = out.read_text(encoding="utf-8") if out.exists() else "(앞 회차 보고 없음)"
        if out.exists():
            out.with_name(f"{out.stem}.round{max(rnd, 1)}{out.suffix}").write_text(prev, encoding="utf-8")
        rnd = max(rnd, 0) + 1
        body = text if rnd == 1 and not a.only_if_limited and not out.exists() else text + CONTINUE.format(n=rnd, out=a.out, prev=prev)
        code = run_once(body)
    print(json.dumps({"max_rounds": a.max_rounds, "out": a.out}, ensure_ascii=False), flush=True)
    return code


if __name__ == "__main__":
    assert fit_effort("xhigh", ["low", "medium", "high"]) == "high" and fit_effort("low", ["medium", "high"]) == "medium"
    _now = time.time()
    assert reset_wait({"windows": [{"used": 95.0, "resets_at": _now + 600}, {"used": 40.0, "resets_at": _now + 9000}]}) > 590
    assert reset_wait({"windows": [{"used": 50.0, "resets_at": _now + 600}]}) == 0
    sys.exit(main())
