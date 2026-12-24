#!/usr/bin/env python3
"""정비 문체 준수율 재기 — 이 PC 의 Claude Code 대화 기록(~/.claude/projects/*/*.jsonl)에서 턴마다 끝 보고를 뽑아
hooks/ste_check.py 와 같은 검사로 주마다 센다. 기록은 읽기만 하고 밖으로 보내지 않는다.
  python3 -I tools/ste_measure.py [--since 2026-10-26]
2026-11-22 기준선(10-26~11-22, 300자 넘는 끝 보고 805개): 1항 지킴 32% · 모든 항목 통과 23%. 1.23.0 에서 재는 항목을 바꿔 그 숫자와 바로 견줄 수 없다."""
import argparse
import collections
import glob
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "hooks"))
from ste_check import MIN_CHARS, plain, problems  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    _s.reconfigure(encoding="utf-8", errors="replace")


KEYS = ("첫 줄", "길이", "번호 이름", "빈 줄", "약어", "긴 문장", "문단", "화살표")


def text_of(m):
    c = m.get("message", {}).get("content")
    if isinstance(c, str):
        return c
    return "\n".join(b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text")


def user_turn(m):
    """사용자가 친 말(도구 결과·명령 출력·메타 줄은 뺀다)."""
    if m.get("type") != "user" or m.get("isMeta"):
        return False
    c = m.get("message", {}).get("content")
    if isinstance(c, str):
        return not c.startswith("<")
    return any(isinstance(b, dict) and b.get("type") == "text" and not b.get("text", "").startswith("<") for b in c or [])


def finals(since):
    """턴마다 마지막 답 (날짜, 글)."""
    out = []
    for f in glob.glob(os.path.expanduser("~/.claude/projects/*/*.jsonl")):
        last = None
        try:
            lines = [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]
        except (OSError, ValueError):
            continue
        for m in lines:
            if m.get("isSidechain"):
                continue
            if user_turn(m):
                if last:
                    out.append(last)
                last = None
            elif m.get("type") == "assistant" and text_of(m).strip():
                last = (m.get("timestamp", "")[:10], text_of(m))
        if last:
            out.append(last)
    return [x for x in out if x[0] >= since and len(plain(x[1]).strip()) >= MIN_CHARS]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--since", default="2026-10-26")
    o = a.parse_args()
    weeks = collections.defaultdict(lambda: collections.Counter())
    for day, text in finals(o.since):
        wk = weeks[day[:8] + ("1" if day[8:] < "08" else "2" if day[8:] < "15" else "3" if day[8:] < "22" else "4")]
        found = {p.split(":")[0] for p in problems(text)}
        wk["답"] += 1
        wk["통과"] += not found
        for k in KEYS:
            wk[k] += k in found
    print("어긋난 비율. 주(월-n째) · 끝 보고 · 모두 통과 · " + " · ".join(KEYS))
    for w in sorted(weeks):
        c = weeks[w]
        print(f"{w}  {c['답']:5d}  {100 * c['통과'] // c['답']:3d}%  " + " ".join(f"{100 * c[k] // c['답']:4d}%" for k in KEYS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
