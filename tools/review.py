"""Answers from the review page: combining one player's cards without editing files by hand.

The review page (review.html, built by tools/build.py) shows each player whose cards still differ,
with a choice for each difference. "Send my answers" opens a GitHub issue holding the answers in a
block like this at the end of the issue text:

    <!-- review-answers
    {"player": "0033-dobson", "fingerprint": "3f2a...", "answers": {"0033-dobson-2|apps|...": "b"}}
    -->

When a collaborator opens or edits such an issue, .github/workflows/review.yml runs

    python tools/review.py apply

which reads the issue from the environment (ISSUE_BODY, ISSUE_NUMBER), combines the player's cards
with those answers (tools/players.py) and writes a summary for the pull request to
review-summary.md. It stops with a message, written to review-error.md, if the cards have changed
since the page was built or a question is unanswered; the workflow posts that on the issue.
"""
import hashlib
import json
import os
import re
import sys

import content
import players

BLOCK = re.compile(r"<!--\s*review-answers\s*(\{.*?\})\s*-->", re.S)


def fingerprint(group):
    """A short hash of a player's card files: answers only apply to the cards they were given for."""
    h = hashlib.sha1()
    for c in sorted(group, key=lambda c: c["id"]):
        h.update((content.CONTENT / "cards" / f"{c['id']}.md").read_bytes())
    return h.hexdigest()[:12]


def items(cards, teams):
    """The review page's items: players whose cards differ, with their questions."""
    titles = {t["id"]: t["title"] for t in teams}
    _, bio_only, other, _ = players.pending(cards)
    out = []
    for g, main, questions in sorted(bio_only + other, key=lambda x: (x[1]["number"], x[1]["id"])):
        out.append({
            "player": main["id"], "number": main["number"], "name": main["name"],
            "fingerprint": fingerprint(g),
            "cards": [{"id": c["id"], "team": titles.get(c["team"], c["team"]), "page": c["source_page"],
                       "image": c.get("image"), "main": c is main}
                      for c in sorted(g, key=lambda c: (c is not main, c["id"]))],
            "questions": questions,
        })
    return out


def parse(body):
    m = BLOCK.search(body or "")
    if not m:
        raise SystemExit("no review-answers block in the issue")
    return json.loads(m.group(1))


def summary(main, group, questions, answers, note, issue):
    """The pull request's description: what was chosen for each question."""
    teams = {t["id"]: t["title"] for t in content.load_all()[0]}
    card_team = {c["id"]: teams.get(c["team"], c["team"]) for c in group}
    lines = [f"Combines the cards of No. {main['number']} {main['name']}, from the answers in #{issue}. "
             f"The details are kept in `{main['id']}`; "
             + ", ".join(f"`{c['id']}`" for c in group if c is not main)
             + (" now takes" if len(group) == 2 else " now take") + " them from there (`same_player`).", "", "| Question | Answer |", "|---|---|"]
    for x in questions:
        a = answers[x["key"]]
        if isinstance(a, dict):
            shown = f"{a.get('other') or '(blank)'} (typed in)"
        else:
            o = next(o for o in x["options"] if o["value"] == a)
            text = o["text"] if x["kind"] not in ("bio", "representative", "honours") or not o["card"] else "this card's"
            shown = f"{text} ({card_team[o['card']]} card)" if o["card"] else text
        label = x["label"].replace("|", "/")
        lines.append(f"| {label} | {shown.replace(chr(10), ' ').replace('|', '/')} |")
    if note:
        lines += ["", "Note from the reviewer:", "", "> " + note.replace("\n", "\n> ")]
    lines += ["", f"Closes #{issue}"]
    return "\n".join(lines) + "\n"


def apply(body, issue):
    data = parse(body)
    _, _, cards = content.load_all()
    group = players.group_of(cards, data["player"])
    if not group:
        return fail(f"There is no player `{data['player']}` waiting to be combined any more.")
    if fingerprint(group) != data.get("fingerprint"):
        return fail("These cards have been changed since the review page was made, so the answers may no "
                    "longer fit. Please open the review page again (it updates a few minutes after a change) "
                    "and answer this player again.")
    answers = data.get("answers") or {}
    main, _, asked = players.compare(group)
    missing = [x["label"] for x in asked if x["key"] not in answers]
    if missing:
        then = ("The site's owner will read your note and finish it." if (data.get("note") or "").strip()
                else "Answer them on the review page and send again.")
        return fail(f"Some questions were not answered ({'; '.join(missing)}), so nothing was changed yet. {then}")
    players.link(group, answers)
    (content.ROOT / "review-summary.md").write_text(
        summary(main, group, asked, answers, (data.get("note") or "").strip(), issue))
    print(f"Combined {main['id']} from issue #{issue}")


def fail(message):
    (content.ROOT / "review-error.md").write_text(message + "\n")
    print(message)
    sys.exit(1)


if __name__ == "__main__":
    if sys.argv[1:2] != ["apply"]:
        raise SystemExit(__doc__)
    apply(os.environ.get("ISSUE_BODY", ""), os.environ.get("ISSUE_NUMBER", "?"))
