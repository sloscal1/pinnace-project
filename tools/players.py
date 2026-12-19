"""One player, several cards: sharing a single copy of the player's details.

The same player was often issued on more than one card: card 44 Wren with Bristol City on the
front and again with Notts County, or under a second number in another team's set. Each card has
its own file (its own number, team, scan and collector notes), but the player's Career,
Representative, Honours, Biography and Sources are written once, in one of the files. The others
say where to find them with a line in their front matter:

    same_player: 0044-wren-2

and have none of those sections themselves. The site shows the shared details on every card's
page, so a correction made in the one file appears on all of them.

Usage: python3 tools/players.py [--link]

Lists the players whose cards are not linked yet, and whether their copies agree. With --link,
links every player whose copies agree (blank in one copy and filled in another counts as
agreeing): the fullest text goes into one file and the others get `same_player`. Players whose
copies disagree are left for a person to combine; tools/report.py lists them in
content/maintenance.md.
"""
import difflib
import re
import sys

import content

SHARED = ("career", "representative", "honours", "bio", "sources")
HEADINGS = {"career": "Career", "representative": "Representative", "honours": "Honours",
            "bio": "Biography", "sources": "Sources"}
SECTION_ORDER = ["Career", "Representative", "Honours", "Biography", "Sources", "Collector notes"]

# Biography lines on a card whose biography is elsewhere: "See page 735 - Card 450",
# "Included in the Reading section." They are not part of the player's story.
POINTER = re.compile(
    r"\bsee page\b|\bincluded (in|to)\b|\bcontained in\b|\bsection\.?$|\bfor (full )?(bio|biography|stats|profile)\b"
    r"|same player full bio|\bpart of the .* (set|cards)|\bdealt with\b|\bis featured in\b"
    r"|^\.?for (\w+ )?biography|full details for this player|details of this player are|^\w+ section\.?$"
    r"|biography is covered under", re.I)


def same_surname(a, b):
    """Two cards with one number are versions of the same card if the surnames (nearly) agree."""
    sa, sb = (a.get("surname") or "").lower(), (b.get("surname") or "").lower()
    return bool(sa and sb) and difflib.SequenceMatcher(None, sa, sb).ratio() >= 0.75


def see_page_card(c, by_page):
    """The card holding the full biography for a card with `see_page`: the one on that page with
    this card's number, or else one whose surname (nearly) matches."""
    if not c.get("see_page"):
        return None
    here = [o for o in by_page.get(str(c["see_page"]), []) if o is not c]
    bio = [o for o in here if o["number"] == c["number"]] or [o for o in here if same_surname(c, o)]
    return bio[0] if bio else None


def cards_by_page(cards):
    """{source page: cards}, including cards folded into another (content/merged-cards.csv)."""
    by_page, by_id = {}, {c["id"]: c for c in cards}
    for c in cards:
        by_page.setdefault(str(c["source_page"]), []).append(c)
    for m in content.load_merged():
        if m["card"] in by_id:
            by_page.setdefault(m["source_page"], []).append(by_id[m["card"]])
    return by_page


def groups(cards):
    """Lists of two or more cards of one player: same number and surname, a `see_page` pointer, or
    an existing `same_player` link. Each list is in card-file order."""
    parent = {c["id"]: c["id"] for c in cards}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(a, b):
        parent[find(a["id"])] = find(b["id"])

    by_id, by_number, by_page = {c["id"]: c for c in cards}, {}, cards_by_page(cards)
    for c in cards:
        for o in by_number.setdefault(c["number"], []):
            if same_surname(c, o):
                join(c, o)
        by_number[c["number"]].append(c)
        target = by_id.get(c.get("same_player") or "") or see_page_card(c, by_page)
        if target:
            join(c, target)
    out = {}
    for c in cards:
        out.setdefault(find(c["id"]), []).append(c)
    return [g for g in out.values() if len(g) > 1]


def apply_links(cards):
    """Give each card with `same_player` the shared sections of the card it names (for building)."""
    by_id = {c["id"]: c for c in cards}
    for c in cards:
        main = by_id.get(c.get("same_player") or "")
        if main:
            for k in SHARED:
                c[k] = main[k]


def link_problems(cards):
    """Mistakes in `same_player` lines, as a list of messages."""
    by_id, out = {c["id"]: c for c in cards}, []
    for c in cards:
        target = c.get("same_player")
        if not target:
            continue
        where = f"content/cards/{c['id']}.md: same_player {target}"
        if target not in by_id:
            out.append(f"{where}: there is no card {target}")
        elif by_id[target].get("same_player"):
            out.append(f"{where}: that card has its own same_player line; name "
                       f"{by_id[target]['same_player']} instead")
        own = [HEADINGS[k] for k in SHARED if c[k]]
        if own:
            out.append(f"{where}: this card still has its own {', '.join(own)}. Move anything worth keeping "
                       f"to {target} and delete the sections here; the site shows {target}'s")
    return out


# ---------------------------------------------------------------- comparing the copies

def text(s):
    s = re.sub(r"[‘’`]", "'", s or "")
    s = re.sub(r"[“”]", '"', s)
    s = re.sub(r"[–—]", "-", s)
    return re.sub(r"\s+", " ", s).strip()


def story(c):
    """A card's biography paragraphs, or none if it only points to another page."""
    bio = [b for b in c["bio"] if text(b)]
    return [] if all(POINTER.search(b) for b in bio) else bio


def same_club(a, b):
    if content.norm(a) == content.norm(b):
        return True
    pa, pb = content.norm(a).split(), content.norm(b).split()
    if len(pa) != len(pb):
        return False
    for x, y in zip(pa, pb):
        if x.startswith(y) or y.startswith(x):  # "c" for City or County, "th" for Thistle
            continue
        x, y = content.ABBREV.get(x, x), content.ABBREV.get(y, y)  # "utd" for United
        if not (x.startswith(y) or y.startswith(x)):
            return False
    return True


def merge_value(a, b):
    """(merged, ok): blank and filled agree; two different filled values do not."""
    if a is None or a == "" or a == [] or a == {}:
        return b, True
    if b is None or b == "" or b == [] or b == {}:
        return a, True
    return a, text(str(a)) == text(str(b))


class Questions:
    """The questions a person must answer to combine a player's cards, and their answers.

    Each question has a stable key (the card it is about, what differs and where), so answers
    given on the review page can be applied later by tools/review.py. ask() returns the answer if
    there is one, else records the question and returns None."""

    def __init__(self, answers=None):
        self.answers = answers or {}
        self.asked = []

    def ask(self, key, kind, label, options, other=False):
        if key in self.answers:
            return self.answers[key]
        self.asked.append({"key": key, "kind": kind, "label": label, "options": options, "other": other})
        return None


def option(value, text_, card=None):
    return {"value": value, "text": str(text_) if text_ not in (None, "") else "(blank)", "card": card}


def row_label(r):
    return f"{r['years'] or 'no years'} {r['club']}".strip()


def years_of(value):
    """{"years", "from", "to"} for a years answer typed on the review page ("1912-1915", "1913", "")."""
    m = re.match(r"^\s*(\d{4})(?:\s*[-–]\s*(\d{4}))?\s*$", value or "")
    if not m:
        return {"years": (value or "").strip(), "from": None, "to": None}
    a, b = int(m.group(1)), int(m.group(2)) if m.group(2) else None
    return {"years": f"{a}-{b}" if b else str(a), "from": a, "to": b}


def chosen(answer, a, b):
    """The value an answer picks: a, b, or the text typed under "other"."""
    if isinstance(answer, dict):
        return answer.get("other", "")
    return b if answer == "b" else a


def merge_career(a, b, q=None, ids=("", "")):
    """(merged rows, []) if two career tables agree (or every difference has been answered), else
    (None, [descriptions of the differences]). `q` collects the questions; `ids` are the cards the
    two tables come from (the first is the card the details are kept in).

    Rows are matched by club, not position. A row on one card that covers several rows on the other
    (the same clubs, within its years) is replaced by them if their appearances add up to its total:
    more detail is better than an aggregate. Rows only one card has are kept, in that card's order."""
    q = q or Questions()
    if not a or not b:
        return (a or b), []
    ida, idb = ids
    n_asked = len(q.asked)
    used = ({}, {})  # (a index -> rows to show in its place, b index -> a index it is shown with)

    # 1. One row covering several on the other card.
    for x, y, forward in ((a, b, True), (b, a, False)):
        xs_used, ys_used = (used[0], used[1]) if forward else (used[1], used[0])
        for i, r in enumerate(x):
            if i in xs_used:
                continue
            parts = [j for j, s in enumerate(y) if j not in ys_used and within(s, r) and covers(r["club"], s["club"])]
            if len(parts) < 2:
                continue
            total = [s["apps"] for s in (y[j] for j in parts) if isinstance(s["apps"], int)]
            keep = "split"
            if isinstance(r["apps"], int) and total and sum(total) != r["apps"]:
                split_card, whole_card = (idb, ida) if forward else (ida, idb)
                keep = q.ask(f"{idb}|split|{row_label(r)}", "split",
                             f"{row_label(r)}: {r['apps']} appearances in one row, but the separate rows add up to "
                             f"{sum(total)}. Which should the career table show?",
                             [option("split", "; ".join(f"{row_label(y[j])}: {y[j]['apps'] if y[j]['apps'] is not None else '?'} apps"
                                                        for j in parts), split_card),
                              option("combined", f"{row_label(r)}: {r['apps']} apps", whole_card)])
            if forward:
                used[0][i] = [dict(r)] if keep == "combined" else [dict(b[j]) for j in parts]
                for j in parts:
                    used[1][j] = i
            else:
                for n, j in enumerate(parts):
                    used[0][j] = ([dict(r)] if n == 0 else []) if keep == "combined" else [dict(a[j])]
                used[1][i] = parts[-1]

    # 2. One row for one row, by club (same years first).
    for i, ra in enumerate(a):
        if i in used[0]:
            continue
        free = [j for j in range(len(b)) if j not in used[1] and fuller_clubs(ra["club"], b[j]["club"])]
        if not free:
            continue
        j = next((j for j in free if text(b[j]["years"]) == text(ra["years"])), free[0])
        used[0][i], used[1][j] = [merge_row(ra, b[j], q, ids)], i

    # 2b. Same years, and one club name is the other plus a suffix ("Aberdare" / "Aberdare A").
    for i, ra in enumerate(a):
        if i in used[0] or not ra["years"].strip():
            continue
        j = next((j for j in range(len(b)) if j not in used[1] and text(b[j]["years"]) == text(ra["years"])
                  and suffix_only(ra["club"], b[j]["club"])), None)
        if j is not None:
            used[0][i], used[1][j] = [merge_row(ra, b[j], q, ids)], i

    # Rows left on both cards with the same years are probably one row spelt two ways.
    for i, ra in enumerate(a):
        for j, rb in enumerate(b):
            if i in used[0] or j in used[1] or not ra["years"].strip() or text(ra["years"]) != text(rb["years"]):
                continue
            answer = q.ask(f"{idb}|same-years|{row_label(ra)}|{rb['club']}", "same-years",
                           f"{ra['years']}: the cards name different clubs. Is it one club spelt two ways, or two clubs?",
                           [option("a", row_label(ra), ida), option("b", row_label(rb), idb),
                            option("both", "Two different clubs: keep both rows")])
            if answer == "a":
                used[0][i], used[1][j] = [dict(ra)], i
            elif answer == "b":
                used[0][i], used[1][j] = [dict(rb)], i

    # 3. Rows only one card has stay, in that card's order.
    out, extras_after, anchor = [], {}, -1
    for j, rb in enumerate(b):
        if j in used[1]:
            anchor = used[1][j]
        else:
            extras_after.setdefault(anchor, []).append(dict(rb))
    out += extras_after.get(-1, [])
    for i, ra in enumerate(a):
        out += used[0].get(i, [dict(ra)])
        out += extras_after.get(i, [])

    # Checks on the result: a widened year range must not overlap its neighbours, and no club may
    # appear twice with the same years.
    for k, row in enumerate(out):
        widened = row.pop("_widened", None)
        if widened:
            before = [r["to"] or r["from"] for r in out[k - 1:k] if k and r["from"]]
            after = [r["from"] for r in out[k + 1:k + 2] if r["from"]]
            if any(row["from"] < y for y in before) or any((row["to"] or row["from"]) > y for y in after):
                ya, yb = widened
                answer = q.ask(f"{idb}|overlap|{row['club']}|{ya}|{yb}", "years",
                               f"{row['club']}: the cards give {ya or 'no years'} and {yb or 'no years'}. "
                               f"{row['years']} would overlap the row before or after. Which years are right?",
                               [option("a", ya, ida), option("b", yb, idb)], other=True)
                if answer is not None:
                    row.update(years_of(chosen(answer, ya, yb)))
    dupes = []
    for k, row in enumerate(out):
        if any(same_club(row["club"], r["club"]) and row["years"] and r["years"] == row["years"] for r in out[:k]):
            answer = q.ask(f"{idb}|duplicate|{row_label(row)}", "duplicate",
                           f"{row_label(row)} appears twice once the cards are combined.",
                           [option("one", "It is one spell: keep one row"), option("both", "Two spells: keep both rows")])
            if answer == "one":
                dupes.append(k)
    out = [r for k, r in enumerate(out) if k not in dupes]
    new = q.asked[n_asked:]
    return (None, [describe(x) for x in new]) if new else (out, [])


def describe(question):
    """A question as one line for the maintenance checklist."""
    if question["kind"] in ("bio", "representative", "honours"):
        return f"{question['label']} differs"
    texts = " / ".join(o["text"] for o in question["options"] if o["card"])
    return f"{question['label'].split('. ')[0].split(': the cards')[0]}" + (f": {texts}" if texts else "")


SUFFIXES = {"a", "ath", "athletic", "fc", "afc", "t", "town", "u", "utd", "united", "c", "city", "r", "rovers",
            "w", "wanderers", "co", "county", "borough"}


def suffix_only(ca, cb):
    """Whether one club name is the other with a suffix added ("Aberdare" / "Aberdare A")."""
    wa, wb = content.norm(ca).split(), content.norm(cb).split()
    short, long_ = sorted((wa, wb), key=len)
    return bool(short) and long_[:len(short)] == short and set(long_[len(short):]) <= SUFFIXES


def within(s, r):
    """Whether row s's years lie inside row r's."""
    if not (s["from"] and r["from"]):
        return False
    return r["from"] <= s["from"] and (s["to"] or s["from"]) <= (r["to"] or r["from"])


def merge_row(ra, rb, q=None, ids=("", "")):
    """Two rows for the same club, combined. Differences become questions in `q`; until they are
    answered the first card's value stands."""
    q = q or Questions()
    ida, idb = ids
    row = dict(ra)
    row["club"] = fuller_clubs(ra["club"], rb["club"]) or max(ra["club"], rb["club"], key=len)
    where = row_label(ra)
    if text(ra["years"]) != text(rb["years"]):
        span = wider_years(ra, rb)
        if span:
            row.update(span, _widened=(ra["years"], rb["years"]))
        else:
            answer = q.ask(f"{idb}|years|{where}", "years", f"{ra['club']}: years",
                           [option("a", ra["years"], ida), option("b", rb["years"], idb)], other=True)
            if answer is not None:
                row.update(years_of(chosen(answer, ra["years"], rb["years"])))
    names = {"apps": "appearances", "goals": "goals", "note": "note"}
    for k in ("apps", "goals", "note"):
        value, ok = merge_value(ra[k], rb[k])
        if not ok:
            answer = q.ask(f"{idb}|{k}|{where}", k, f"{where}: {names[k]}",
                           [option("a", ra[k], ida), option("b", rb[k], idb)], other=True)
            if answer is not None:
                value = chosen(answer, ra[k], rb[k])
                if k != "note":
                    value = int(value) if str(value).strip().isdigit() else (str(value).strip() or None)
        row[k] = value
    return row


def different_players(a, b):
    """Whether two cards' careers share so few clubs that they are probably two players (brothers
    with one surname, or a wrong number): under a third of the shorter career's clubs in common."""
    ca = [x for r in a["career"] for x in clubs(r["club"])]
    cb = [x for r in b["career"] for x in clubs(r["club"])]
    if len(ca) < 2 or len(cb) < 2:
        return False
    shared = sum(any(same_club(x, y) for y in cb) for x in ca)
    return shared / min(len(ca), len(cb)) < 1 / 3


def clubs(cell):
    """The clubs in a career cell ("Hyde Utd, Wombwell & Goole Town"), each without a count ("x2")."""
    return [re.sub(r"\s+x\s*\d+\s*$", "", p).strip(" &") for p in re.split(r",\s*|\s+&\s+", cell or "")
            if p.strip(" &")]


def covers(cell, other):
    return all(any(same_club(x, y) for y in clubs(cell)) for x in clubs(other))


def fuller_clubs(ca, cb):
    """The cell to keep when two career cells name the same clubs (spellings aside) or one names all
    the other's and more ("Hyde Utd, Wombwell" and "Hyde United, Wombwell, Goole Town"); else None."""
    if same_club(ca, cb):
        return max(ca, cb, key=len)
    if covers(ca, cb):
        return ca
    if covers(cb, ca):
        return cb
    return None


def extra_clubs(ca, cb):
    """Clubs named in one cell and not the other."""
    return ([x for x in clubs(ca) if not any(same_club(x, y) for y in clubs(cb))]
            + [x for x in clubs(cb) if not any(same_club(x, y) for y in clubs(ca))])


def wider_years(ra, rb):
    """The years to keep when the two rows' years differ only in detail: the range, when one gives a
    single year inside the other's range ("1914" and "1914-1915"), or the years, when one is blank.
    As {"years", "from", "to"}; else None."""
    for one, span in ((ra, rb), (rb, ra)):
        if not one["years"].strip() and span["from"]:
            return {"years": span["years"], "from": span["from"], "to": span["to"]}
        if one["from"] and not one["to"] and span["from"] and span["to"] \
                and span["from"] <= one["from"] <= span["to"]:
            return {"years": f"{span['from']}-{span['to']}", "from": span["from"], "to": span["to"]}
    return None


def richness(c):
    cells = sum(v not in (None, "") for e in c["career"] for v in e.values())
    return (len(" ".join(story(c))) + 10 * cells + 50 * (len(c["honours"]) + len(c["representative"])),
            -c["uid"])


def compare(group, answers=None):
    """How the copies of one player's details compare.

    Returns (main, merged, questions): the card to keep the details in, the combined sections, and
    the questions still to answer (each a dict: key, kind, label, options, other). With no questions
    left, `merged` is what the shared sections should be. `answers` ({key: answer}) are applied."""
    q = Questions(answers)
    by_id = {c["id"]: c for c in group}
    linked = [c for c in group if c.get("same_player") in by_id]
    main = (by_id[linked[0]["same_player"]] if linked else max(group, key=richness))
    merged = {k: main[k] for k in SHARED}
    merged["bio"] = story(main)
    for c in group:
        if c is main or c.get("same_player") == main["id"]:
            continue
        ids = (main["id"], c["id"])
        bio = story(c)
        if bio and merged["bio"]:
            # One biography containing all of the other (pointer lines aside) agrees: keep the fuller.
            told = [[b for b in x if not POINTER.search(b)] for x in (merged["bio"], bio)]
            fuller = fuller_list(*told)
            if fuller is None:
                answer = q.ask(f"{c['id']}|bio", "bio", "Biography",
                               [option("a", "\n\n".join(merged["bio"]), main["id"]), option("b", "\n\n".join(bio), c["id"]),
                                option("both", "Both: this card's text, then the other's")])
                if answer == "b":
                    merged["bio"] = bio
                elif answer == "both":
                    merged["bio"] = merged["bio"] + [p for p in told[1] if letters([p]) not in letters(told[0])]
            elif fuller is told[1] and fuller != told[0]:
                merged["bio"] = bio
        elif bio:
            merged["bio"] = bio
        merged["sources"] = {**c["sources"], **merged["sources"]}
        career, _ = merge_career(merged["career"], c["career"], q, ids)
        if career is not None:
            merged["career"] = career
        for k in ("representative", "honours"):
            fuller = fuller_list(merged[k], c[k])
            if fuller is None:
                answer = q.ask(f"{c['id']}|{k}", k, HEADINGS[k],
                               [option("a", "\n".join(merged[k]), main["id"]), option("b", "\n".join(c[k]), c["id"]),
                                option("both", "Both lists")])
                if answer == "b":
                    fuller = c[k]
                elif answer == "both":
                    fuller = merged[k] + [x for x in c[k] if letters([x]) not in letters(merged[k])]
            if fuller is not None:
                merged[k] = fuller
    return main, merged, q.asked


def letters(items):
    """A list's words and figures only: "1912/13" and "1912–13", or one line or two, read the same."""
    words = re.sub(r"\bapps?\b", lambda m: "appearance" + ("s" if m.group(0) == "apps" else ""), " ".join(items).lower())
    return re.sub(r"[^a-z0-9]", "", words)


def fuller_list(a, b):
    """The fuller of two lists if one says everything the other does (ignoring punctuation, spacing and
    how seasons are written), else None."""
    la, lb = letters(a), letters(b)
    if lb in la:
        return a
    if la in lb:
        return b
    return None


# ---------------------------------------------------------------- writing the files

def section_md(key, value):
    if key == "career":
        return content.career_to_md(value).rstrip() if value else ""
    if not value:
        return ""
    if key == "bio":
        body = "\n\n".join(value)
    elif key == "sources":
        body = "\n".join(f"[^{k}]: {v}" for k, v in value.items())
    else:
        body = "\n".join(f"- {x}" for x in value)
    return f"## {HEADINGS[key]}\n\n{body}"


def split_sections(body):
    """[(heading or None, text)] in file order, the text of each including its heading line."""
    parts, cur, lines = [], None, []
    for line in body.splitlines():
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            parts.append((cur, "\n".join(lines).strip()))
            cur, lines = m.group(1).strip(), [line]
        else:
            lines.append(line)
    parts.append((cur, "\n".join(lines).strip()))
    return [(h, t) for h, t in parts if h or t]


def rewrite(path, replace, front=None):
    """Replace sections of a card file ({heading: Markdown, "" to delete}) and front matter values,
    leaving everything else in the file as it is."""
    raw = path.read_text()
    m = re.match(r"^(---\n.*?\n---\n?)(.*)$", raw, re.S)
    head, body = m.group(1), m.group(2)
    for key, value in (front or {}).items():
        line = f"{key}: {value}"
        if re.search(rf"^{key}:.*$", head, re.M):
            head = re.sub(rf"^{key}:.*$", line, head, flags=re.M)
        else:
            head = re.sub(r"^(see_page:.*)$", rf"\1\n{line}", head, flags=re.M)
    parts = split_sections(body)
    done = set()
    out = []
    for h, t in parts:
        if h in replace:
            done.add(h)
            t = replace[h]
        out.append((h, t))
    for h, t in replace.items():  # sections the file did not have yet, in the usual order
        if h not in done and t:
            i = next((n for n, (oh, _) in enumerate(out)
                      if oh in SECTION_ORDER and SECTION_ORDER.index(oh) > SECTION_ORDER.index(h)), len(out))
            out.insert(i, (h, t))
    path.write_text(head + "\n" + "\n\n".join(t for _, t in out if t).rstrip() + "\n")


def link(group, answers=None):
    """Write one player's details into the main card and link the others to it. Every difference
    must be settled, by agreement or by `answers`."""
    main, merged, questions = compare(group, answers)
    if questions:
        raise ValueError("unanswered: " + ", ".join(x["key"] for x in questions))
    cards_dir = content.CONTENT / "cards"
    changes = {}
    for k in SHARED:
        own = main["bio"] if k == "bio" else main[k]
        if merged[k] != own:
            changes[HEADINGS[k]] = section_md(k, merged[k])
    if changes:
        rewrite(cards_dir / f"{main['id']}.md", changes)
    for c in group:
        if c is not main and c.get("same_player") != main["id"]:
            rewrite(cards_dir / f"{c['id']}.md", {HEADINGS[k]: "" for k in SHARED},
                    front={"same_player": main["id"]})
    return main


def pending(cards):
    """(agree, bio_only, other, different): unlinked players' groups, by outcome, each as
    (group, main card, questions). `different` holds cards grouped by number and surname whose
    careers share almost no clubs: probably two players, so they are not compared (its third item
    lists the pairs)."""
    agree, bio_only, other, different = [], [], [], []
    for g in groups(cards):
        main, merged, questions = compare(g)
        if all(c is main or c.get("same_player") == main["id"] for c in g):
            continue
        apart = [f"{x['id']} / {y['id']}" for n, x in enumerate(g) for y in g[n + 1:]
                 if not x.get("same_player") and not y.get("same_player") and different_players(x, y)]
        if apart:
            different.append((g, main, apart))
        elif not questions:
            agree.append((g, main, questions))
        else:
            (bio_only if all(x["kind"] == "bio" for x in questions) else other).append((g, main, questions))
    return agree, bio_only, other, different


def group_of(cards, card_id):
    """The group of cards (one player) that card_id belongs to, or None."""
    return next((g for g in groups(cards) if any(c["id"] == card_id for c in g)), None)


def main():
    _, _, cards = content.load_all()
    agree, bio_only, other, different = pending(cards)
    print(f"{len(agree)} players whose copies agree, {len(bio_only)} whose biographies differ, "
          f"{len(other)} with other differences, {len(different)} probably two players")
    if "--link" in sys.argv:
        for g, _, _ in agree:
            link(g)
        print(f"Linked {len(agree)} players")


if __name__ == "__main__":
    main()
