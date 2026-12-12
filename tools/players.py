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


def merge_career(a, b):
    """(merged rows, None) if two career tables agree, else (None, description of the first difference)."""
    if not a or not b:
        return (a or b), None
    if len(a) != len(b):
        return None, f"{len(a)} career rows in one, {len(b)} in the other"
    out = []
    for ra, rb in zip(a, b):
        row = dict(ra)
        if text(ra["years"]) != text(rb["years"]) or not same_club(ra["club"], rb["club"]):
            return None, f"career row {ra['years']} {ra['club']} / {rb['years']} {rb['club']}"
        row["club"] = max(ra["club"], rb["club"], key=len)
        for k in ("apps", "goals", "note"):
            row[k], ok = merge_value(ra[k], rb[k])
            if not ok:
                return None, f"{ra['years']} {ra['club']}: {k} {ra[k]} / {rb[k]}"
        out.append(row)
    return out, None


def richness(c):
    cells = sum(v not in (None, "") for e in c["career"] for v in e.values())
    return (len(" ".join(story(c))) + 10 * cells + 50 * (len(c["honours"]) + len(c["representative"])),
            -c["uid"])


def compare(group):
    """How the copies of one player's details compare.

    Returns (main, merged, bio_differs, other_differences): the card to keep the details in, the
    combined sections (when everything agrees), whether two biographies differ, and descriptions of
    any other differences."""
    by_id = {c["id"]: c for c in group}
    linked = [c for c in group if c.get("same_player") in by_id]
    main = (by_id[linked[0]["same_player"]] if linked else max(group, key=richness))
    merged = {k: main[k] for k in SHARED}
    merged["bio"] = story(main)
    bio_differs, other = False, []
    for c in group:
        if c is main or c.get("same_player") == main["id"]:
            continue
        bio = story(c)
        if bio and merged["bio"] and text(" ".join(bio)) != text(" ".join(merged["bio"])):
            bio_differs = True
        elif bio and not merged["bio"]:
            merged["bio"] = bio
        sources, ok = merge_value(merged["sources"], c["sources"])
        if ok:
            merged["sources"] = sources
        else:
            bio_differs = True
        career, why = merge_career(merged["career"], c["career"])
        if why:
            other.append(f"{c['id']}: {why}")
        else:
            merged["career"] = career
        for k in ("representative", "honours"):
            value, ok = merge_value([text(x) for x in merged[k]], [text(x) for x in c[k]])
            if not ok:
                other.append(f"{c['id']}: {HEADINGS[k]}")
            elif not merged[k]:
                merged[k] = c[k]
    return main, merged, bio_differs, other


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


def link(group):
    """Write one agreeing player's details into the main card and link the others to it."""
    main, merged, _, _ = compare(group)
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
    """(agree, bio_only, other): unlinked players' groups with compare()'s result, by outcome."""
    agree, bio_only, other = [], [], []
    for g in groups(cards):
        main, merged, bio_differs, diffs = compare(g)
        if all(c is main or c.get("same_player") == main["id"] for c in g):
            continue
        (other if diffs else bio_only if bio_differs else agree).append((g, main, diffs))
    return agree, bio_only, other


def main():
    _, _, cards = content.load_all()
    agree, bio_only, other = pending(cards)
    print(f"{len(agree)} players whose copies agree, {len(bio_only)} whose biographies differ, "
          f"{len(other)} with other differences")
    if "--link" in sys.argv:
        for g, _, _ in agree:
            link(g)
        print(f"Linked {len(agree)} players")


if __name__ == "__main__":
    main()
