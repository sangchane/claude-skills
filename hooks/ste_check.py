#!/usr/bin/env python3
"""정비 문체 검사(output-styles/ste-korean.md) — Stop 훅이 그 턴의 끝 보고를 잰다. tools/ste_measure.py 도 같은 함수를 쓴다.
재는 것: 첫 줄이 답인가 · 길이 · 번호 이름(「일감 6」) · 빈 줄(「위험: 없음」) · 풀지 않은 약어 · 긴 문장 · 긴 문단 · 화살표 잇기. 어긋나면 한 번 막고 고쳐 쓰게 한다.
1.23.0 전에는 첫 줄의 정해진 낱말을 쟀다. 98% 가 통과했는데도 사용자는 못 알아들었다(evidence.md 2026-12-24).
입력(stdin, Claude Code Stop 훅): {"last_assistant_message": "...", "stop_hook_active": false, ...}
  python3 -I hooks/ste_check.py < input.json"""
import json
import re
import sys

MIN_CHARS = 300  # 이보다 짧은 답(한두 줄 대답)은 재지 않는다
# 답이 아닌 것이 분명한 첫 줄만 잡는다: 등급 줄 · 예고 · 「…:」로 끝나는 머리말
NOT_LEAD = re.compile(r"^등급:|(겠습니다|정리합니다|설명합니다|설명드립니다|보고합니다|보고드립니다)[.。]?$|[:：]$")
ASKS = re.compile(r"[?？]|(주세요|주십시오|고르세요|정하세요|(말씀|입력|선택|답)하세요)")
LABEL = re.compile(r"(?:일감|묶음|관문|바퀴|차수|장부|덩어리|갈래) ?\d+(?:[-/]\d+)?(?! ?(?:개|건|번|장|줄|가지|곳|\d))|\d+번 ?(?:일감|묶음|관문|바퀴|갈래|덩어리)")
EMPTY = re.compile(r"(?m)^[\s*_-]*(?:위험|확인하지 않은 것)[*_]*: ?[*_]*(?:없음|없습니다)\.?\s*$")
ABBR = re.compile(r"(?<![\w./-])(?:[A-Z][A-Z0-9]+(?:-[A-Z0-9]+)*|[a-z]+\d[a-z0-9]*)(?![\w/.-]*[a-z])")
KNOWN = {"PC", "OS", "CCTV", "QR", "IP", "URL", "AI", "PDF", "ID", "OK", "PIN", "TV", "USB", "GPS", "UI", "API", "JSON", "CSS", "HTML", "SQL", "DB", "CPU", "GPU", "LTE", "SNS", "KST", "UTC", "MIT", "GPL", "BSD",
         "ON", "OFF", "A4", "CSV", "PNG", "JPG", "SVG", "PPT", "SMS", "CO2", "KB", "MB", "GB", "TB", "LED", "RAM", "SSD", "XP"}
UNIT = re.compile(r"[A-Z]+-\d+[A-Z]?")  # AHU-115 같은 설비 번호는 현장 이름이다
ABBR_MAX, LONG_LEN, LONG_MAX, PARA_MAX = 2, 70, 1, 5
LENGTH_MAX = 1200  # 문체 2항은 600자를 바란다. 여기서는 그 두 배를 넘을 때만 막는다
LISTY = re.compile(r"^\s*([-*>|#]|\d+\.)")


def plain(t):
    """코드 블록·인라인 코드·링크 주소를 지운 본문(백틱 안은 재지 않는다)."""
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"`[^`\n]*`", "X", t)
    t = re.sub(r"\]\([^)]*\)", "]", t)
    return re.sub(r"https?://\S+", "", t)


def problems(msg):
    """어긋난 항목 목록(빈 목록 = 통과)."""
    body = plain(msg)
    if len(body.strip()) < MIN_CHARS:
        return []
    out = []
    first = next((l for l in msg.splitlines() if l.strip()), "").strip()
    head = re.sub(r"^[\s#>*_-]+|[\s*_]+$", "", first)
    lead = re.split(r"(?<=[.!?])\s", head)[0]  # 첫 문장만 본다
    title = first.startswith("#") and not re.search(r"[다요까][.!?]?$", head)
    if NOT_LEAD.search(lead) or title or not re.search("[가-힣]", head):
        out.append(f"첫 줄: 답이 아닙니다(「{head[:40]}」). 결과나 물어본 것의 답을 한국어 첫 문장으로 쓰세요.")
    elif head.startswith("답이 필요") and not ASKS.search(body):
        out.append("첫 줄: 「답이 필요합니다」라고 하고 묻지 않았습니다. 물을 것 하나를 바로 묻거나, 결과를 첫 문장으로 쓰세요.")
    size = len(body.strip())
    if size > LENGTH_MAX:
        out.append(f"길이: {size}자입니다. 결과·사용자가 할 일·위험만 남기고 600자 안팎으로 줄이세요. 과정·시험 이름·커밋 번호·내부 구조부터 빼세요. 실패와 확인 못 한 것, 사용자가 자세히 달라고 한 부분은 남기세요.")
    labels = sorted({m.group(0) for m in LABEL.finditer(re.sub(r"「[^」]*」", "", body))})
    if labels:
        out.append(f"번호 이름: 사용자는 번호가 무엇인지 모릅니다({', '.join(labels[:5])}). 번호 대신 무엇인지 쓰세요.")
    if EMPTY.search(body):
        out.append("빈 줄: 「위험: 없음」처럼 내용이 없는 줄은 빼세요.")
    arrows = [l for l in body.splitlines() if l.count("→") >= 2]
    if arrows:
        out.append(f"화살표: 잇기 {len(arrows)}줄(「{arrows[0].strip()[:40]}」). 단계는 문장으로 나눠 쓰세요.")
    named = re.sub(r"「[^」]*」", "", body)  # 화면 글자를 그대로 옮긴 것은 재지 않는다
    explained = {m.group(1) for m in re.finditer(r"([A-Za-z][\w-]*)\s?\(", body)} | {w for m in re.finditer(r"\(([^)]*)\)", body) for w in re.findall(r"[A-Za-z][\w-]*", m.group(1))}
    bare = sorted({a for a in ABBR.findall(named) if a not in KNOWN and not UNIT.fullmatch(a) and a not in explained})
    if len(bare) > ABBR_MAX:
        out.append(f"약어: 풀지 않은 약어·내부 용어 {len(bare)}개({', '.join(bare[:6])}). 빼거나 처음 나올 때 괄호로 풀어 쓰세요.")
    prose = [l for l in body.splitlines() if l.strip() and not LISTY.match(l)]
    longs = [s for l in prose for s in re.split(r"(?<=[.!?])\s+", l.strip()) if len(s) > LONG_LEN]
    if len(longs) > LONG_MAX:
        out.append(f"긴 문장: {LONG_LEN}글자 넘는 문장 {len(longs)}개(「{longs[0][:40]}…」). 한 문장에 한 가지로 나누세요.")
    run = worst = 0
    for l in body.splitlines():
        run = run + 1 if l.strip() and not LISTY.match(l) else 0
        worst = max(worst, run)
    if worst > PARA_MAX:
        out.append(f"문단: {worst}줄짜리 문단이 있습니다. 다섯 줄 이하로 나누세요.")
    return out


def main():
    try:
        data = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    except ValueError:
        return 0
    if data.get("stop_hook_active"):  # 이미 한 번 돌려보냈다 — 고쳐 쓴 답은 다시 막지 않는다
        return 0
    found = problems(data.get("last_assistant_message") or "")
    if found:
        reason = "정비 문체 검사(dev): 끝 보고가 한 번 읽고 알기 어렵습니다. 아래를 고쳐 끝 보고 전체를 다시 쓰세요. 이 검사 이야기는 쓰지 마세요.\n- " + "\n- ".join(found)
        sys.stdout.buffer.write((json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
