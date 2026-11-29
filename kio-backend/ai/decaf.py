# [decaf.py] 디카페인 말투 처리: '카페인 없는 라떼' → 디카페인 메뉴로 바꾸기, 디카페인 버전이 없는 메뉴를 원하면 알려 주기
import re

# '카페인 없는 라떼' → '디카페인 라떼' (메뉴판에 디카페인 버전이 있을 때만). 안 바꾸면 카페인 있는 일반 라떼가 주문된다
_RE_DECAF_WORDS = r"(?<!디)카페인\s*(?:이\s*)?(?:없는|안\s*들어간|안\s*든|빠진|뺀|프리)\s*"


# "아이스 아메리카노 주세요 디카페인으로 주세요" — 메뉴 이름 따로, '디카페인으로'를 뒤(또는 앞)에 따로 말하는 표현
_RE_DECAF_TAIL = r"(?<!\S)디카페인\s*(?:으로\s*요?|로\s*요?|걸로|버전(?:으로)?|이요|있는\s*걸로)"


# 메뉴 이름 → 그 메뉴의 디카페인 버전 이름(없으면 None). '카페라떼' → '디카페인 라떼', '바닐라라떼' → '디카페인 바닐라라떼'
def decaf_version(menu_name: str, menus: list[dict]) -> str | None:
    if menu_name.startswith("디카페인"):
        return None
    cur = menu_name.replace(" ", "")
    best = None
    for m in menus:
        n = m["name"]
        if not n.startswith("디카페인") or m.get("sold_out"):
            continue
        base = n[len("디카페인"):].replace(" ", "")
        if base and cur.endswith(base) and (best is None or len(base) > len(best[0])):
            best = (base, n)
    return best[1] if best else None


# 말한 메뉴 이름 앞에 '디카페인'을 붙일 자리 목록. 디카페인 메뉴의 본 이름(라떼·아메리카노…)을 긴 것부터 찾는다
_RE_BASE_PREFIX_OK = re.compile(r"(?:아이스|핫|따뜻한|뜨거운|차가운|시원한|랑|이랑|하고|와|과|그리고|또|잔)$")


def _decaf_slots(query: str, menus: list[dict], skip: tuple[int, int]) -> list[tuple[int, int]]:
    bases = sorted({m["name"][len("디카페인"):].strip() for m in menus if m["name"].startswith("디카페인")} - {""}, key=len, reverse=True)
    taken: list[tuple[int, int]] = [skip]
    slots: list[tuple[int, int]] = []  # (붙일 위치, 지울 글자 수) — '카페라떼'는 '카페'를 지우고 '디카페인 라떼'로
    for base in bases:
        for mm in re.finditer(r"\s*".join(map(re.escape, base)), query):
            s, e = mm.start(), mm.end()
            drop = 0
            if query[max(0, s - 2):s] == "카페":  # '카페라떼'의 '라떼' → 앞의 '카페'부터가 메뉴 이름
                s -= 2
                drop = 2
            pre = query[:s].rstrip()
            if re.search(r"디카페인$", pre):
                continue
            if pre and re.search(r"[가-힣]$", query[:s]) and not _RE_BASE_PREFIX_OK.search(query[:s]):
                continue  # 다른 말 중간(바닐라라떼 속 '라떼')이면 건너뜀
            if any(s < te and ts < e for ts, te in taken):
                continue
            taken.append((s, e))
            slots.append((s, drop))
    return slots


# 한 문장에 메뉴 + '디카페인으로'가 따로 나오면 말한 메뉴 전부를 '디카페인 메뉴'로 합친다. 해당 없으면 None
def _merge_decaf_tail(query: str, menus: list[dict]) -> str | None:
    tail = re.search(_RE_DECAF_TAIL, query)
    if not tail:
        return None
    slots = _decaf_slots(query, menus, (tail.start(), tail.end()))
    if not slots:
        return None
    shift = tail.end() - tail.start()
    out = query[:tail.start()] + query[tail.end():]
    for s, drop in sorted(slots, reverse=True):  # 뒤에서부터 넣어야 앞 위치가 안 밀린다
        pos = s if s < tail.start() else s - shift
        out = out[:pos] + "디카페인 " + out[pos + drop:]
    out = re.sub(r"\s{2,}", " ", out).strip()
    if not re.search(r"주세요|줘|줄래|주라|할게|부탁|담아|주문|원해", out):
        out += " 주세요"  # 동사 없이 "라떼 디카페인으로"만 말해도 주문으로 읽히게 한다
    return re.sub(r"(주세요|줘|줄래)\s+\1", r"\1", out)


def decaf_phrase(query: str, menus: list[dict]) -> str:
    merged = _merge_decaf_tail(query, menus)
    if merged is not None:
        query = merged
    if not re.search(_RE_DECAF_WORDS, query):
        return query
    for m in menus:
        name = m["name"]
        base = name[len("디카페인"):].strip() if name.startswith("디카페인") else ""
        if base:
            query = re.sub("(" + _RE_DECAF_WORDS + ")(?=" + r"\s*".join(map(re.escape, base)) + ")", "디카페인 ", query)
    return query


# '카페인 없는 카푸치노 줘' 처럼 디카페인을 원하는데 메뉴판에 디카페인 버전이 없는 경우 → 일반 메뉴로 바로 주문하지 않고 먼저 확인한다
_RE_TEMP_WORD = r"(?:아이스|핫|따뜻한|뜨거운|차가운|시원한)?\s*"


def decaf_unavailable(query: str, menus: list[dict]) -> dict | None:
    names = {m["name"] for m in menus}
    for m in menus:
        name = m["name"]
        if name.startswith("디카페인") or not m.get("caffeine") or f"디카페인 {name}" in names:
            continue
        base = r"\s*".join(map(re.escape, name))
        if re.search("(?:" + _RE_DECAF_WORDS + r"|디카페인\s*)" + _RE_TEMP_WORD + base, query):
            return m
        # "카푸치노 주세요 디카페인으로" — 메뉴를 먼저 말하고 디카페인을 뒤에 붙인 경우
        if re.search(base + r"[^디]{0,14}" + _RE_DECAF_TAIL, query) or re.search(_RE_DECAF_TAIL + r"[^디]{0,10}" + _RE_TEMP_WORD + base, query):
            return m
    return None
