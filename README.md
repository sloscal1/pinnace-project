# The Pinnace Collection Biographies

A static website of the Pinnace football card biographies, built from Markdown files in `content/`.

## Maintaining the site: start here

No programming or GitHub experience is needed. Everything below happens in a web browser, on a
computer (a phone works, but is fiddly). The site is at https://www.pinnacebios.co.uk/
and the files behind it are at https://github.com/sloscal1/pinnace-project.

### 1. Get set up (once)

1. **Make a free GitHub account** at https://github.com/signup. Note your username.
2. **Ask the site's owner to add you as a collaborator**, giving them your username. (For the
   owner: on the repository page, Settings → Collaborators → Add people.)
3. **Accept the invitation.** It arrives by email, or open
   https://github.com/sloscal1/pinnace-project/invitations while signed in. Until you accept, GitHub
   will offer to "fork" the project when you try to edit. Don't; accept the invitation instead.

### 2. Find something to do

Open the maintainers page: https://www.pinnacebios.co.uk/maintainers.html (it is not
linked from the rest of the site; bookmark it). The checklist at the top lists what still needs
checking or fixing, with progress. Each item names:

- a card, like `0929-martin`, which links to the card on the site;
- a page, like `p344`, which links to the page index lower down. The index gives the original
  Publisher file (`page344.pub`) for checking against the book.

**Players with several cards that disagree** have their own page,
https://www.pinnacebios.co.uk/review.html (also linked from the maintainers page). Open a player,
pick the right version of each difference (or type the right value), and press **Send my answers**.
GitHub opens with the answers filled in as an issue: press **Submit new issue**. That's all: a
pull request with the change is made automatically for the owner to check, and once it's merged the
player drops off the list. Not sure about something? Leave it and write a note; the owner will see it.

### 3. Make an edit

Each card, team and feature is a text file under `content/`. To change one:

1. On https://github.com/sloscal1/pinnace-project press `t` (or click "Go to file") and type the
   card's name from the checklist, e.g. `0929-martin`. Click the file.
2. Click the **pencil icon** ("Edit this file"), near the top right of the file.
3. Make the change. The **Preview** tab shows how it reads.
4. Click **Commit changes...** (green button). This is GitHub's "save". Write a short note of what
   you changed, e.g. "Card 929: Bristol City goals", leave "Commit directly to the main branch"
   selected, and click **Commit changes**.
5. About two minutes later the site has your change; reload the page to see it. The repository's
   **Actions** tab shows progress: a yellow dot while it builds, a green tick when it's live. A red
   cross means the site couldn't be built (usually a typo in the file's format, see below): open
   the file again and check your change, or open an issue (section 5).

Made a mistake? Every saved version is kept. Open the file, click **History**, and you can see and
copy back any earlier version.

### 4. Tick off the item

The checklist is itself a file, `content/maintenance.md`. Edit it as above and change the item's
`- [ ]` to `- [x]`. Hand-written items (and the "Notes" section at the end) can be changed or added
freely. The sections marked "generated" are refreshed automatically each time the site is
published: an item disappears once the problem it describes is fixed, and ticked items stay ticked.

### What the files look like

A card file (here `content/cards/0929-martin.md`, shortened) starts with lines of facts between
`---` lines, then sections:

    ---
    uid: 169
    number: 929
    name: James Colin Martin
    born: 2nd December 1898, Stoke on Trent, Staffordshire, England
    ...
    ---

    ## Career

    | Years | Club | Apps | Goals | Note |
    |---|---|---|---|---|
    | 1926-1927 | Bristol C | 40 | 16 |  |

    ## Biography

    Paragraphs of text, with a blank line between paragraphs.

    ## Collector notes

    Variants, misprints and so on.

- Facts are `name: value`, one per line. Leave the value empty rather than deleting the line.
- Never change a card's `uid`: visitors' saved checklists depend on it.
- Each career row has five cells separated by `|`, even when some are empty: years, club, apps,
  goals, note. Years are written `1926-1927` (earlier year first, both between 1870 and 1960) or
  `1926`, or left empty if the book gives none. The club cell holds only the club: years, apps,
  goals and remarks such as "(1916 amateur)" go in their own cells, and two clubs with their own
  years get a row each. Apps and goals are numbers or empty (put "? apps" or "apps not known" in
  the note). The publish step checks these rules and stops, with a red cross, if a row breaks one;
  the Actions log names the file and the row.
- To credit a source, see "Sources and footnotes" below.
- **A player on more than one card** (another club on the front, or a second number) has his
  Career, Representative, Honours, Biography and Sources in one card's file only. The other cards
  have a line `same_player: 0044-wren-2` naming that file, and no such sections of their own (they
  keep their Collector notes). Every card's page shows the shared details, so correct them in the
  named file. The maintenance checklist lists players whose cards still need combining.
- To replace a card scan: open the `content/img` folder, click **Add file → Upload files**, and
  upload the new image with exactly the same file name as the old one (the card file's `image:`
  line gives it, e.g. `card-0929-martin.jpg`).

### 5. Contact the owner about bigger things

For anything beyond fixing the content of a page, open an **issue**: a message thread the owner is
notified about. For example: the site looks broken or won't build, a change would affect many
pages, an idea for a new feature, or you're unsure how something should be done.

1. Go to https://github.com/sloscal1/pinnace-project/issues and click **New issue**.
2. Choose **Bigger problem or idea** and fill in the boxes. Include links to the pages concerned;
   screenshots can be dragged into the box.
3. Click **Submit new issue**. Replies appear on the issue and are emailed to you.

Issues are public, so don't put private details in them.

## Editing

`content/` is the source of truth. Edit it by hand, or in the GitHub web editor, like a wiki:

- `content/cards/<number>-<surname>.md`: one card. The front matter holds the facts, followed by
  `## Career` (a Markdown table), `## Representative`, `## Honours`, `## Biography` and
  `## Collector notes` (variants, misprints and so on). A card with `same_player: <card id>` takes
  its Career, Representative, Honours, Biography and Sources from that card (see `tools/players.py`).
- `content/teams/<id>.md`: a team section (title, order, source pages, photos, optional notes).
- `content/features/<id>.md`: a feature article in Markdown (`###` subheadings). `team:` is the
  team section it belongs with, which is where it sits in the original book. Leave it empty for
  the "About the collection" pages. `related:` lists other teams the article mentions. It was
  generated automatically, so prune it as you like.
- `content/img/`: card scans and photographs.

### Sources and footnotes

Cite a source with a Markdown footnote: put `[^1]` (or `[^bbc]`, any short name) where the claim is,
and the source on its own line. In a card it goes under a `## Sources` heading; in a feature, at
the end of the text:

    [^1]: Simkin, John. "Robert Kelly". Spartacus Educational. https://spartacus-educational.com/...

The site numbers footnotes in order and links them to a Sources list at the bottom of the page.
Web addresses anywhere in the text become links; write one as `<https://...>` if it ends in
punctuation such as a full stop, so the whole address is linked.

Much of the text was copied from Wikipedia with its reference numbers ("[6]") but not the reference
list. The migration turns those into footnotes whose source reads `TO TRACE: ...`; the page shows
"Source not yet traced", and every build lists them (along with footnotes that have no source line)
until the real reference is filled in.

Each card's `uid` is permanent. Visitors' checklists and share links are keyed by it, so never
change or reuse one. A new card gets the next unused number.

If one physical card has been entered twice (same number, team and scan), copy anything worth keeping
into one file, delete the other, and add a line to `content/merged-cards.csv` with the deleted card's
id, uid and `source_page`, and the id of the card it joined. Ticks on the old uid move across and its
old address redirects. Two versions of a card that really differ (another club or photograph) stay
as separate files. Write a nickname as `William Thomas 'Tom' Smith`; `tools/check.py` catches
unclosed quotes and repeated entries.

## Look and feel

`content/site.md` holds the site-wide settings:

- `style` is the default look: `classic`, `programme` (1920s match programme), `album` (cigarette-card
  album, where cards you don't have show as empty numbered slots), `club` (team pages in the club's colours)
  or `matchday` (programme + album + club).
- `style_picker: yes` shows a "Style" switcher in the corner of every page so visitors can try each look.
  Links can preselect one with `?style=album`. Set it to `no` once a style is chosen.

Club colours come from the `colours:` line in each team file (`#primary, #secondary`). Teams left blank use
the site's normal colours. The styles themselves are layers in `web/style.css` (search for "styles").
Every page has a light/dark button; until a visitor uses it, the site follows their device setting.

## Review page: answers to pull requests

`review.html` (built by `review_page` in `tools/build.py` from `tools/review.py`) has a form for each
player whose cards still differ: each difference from `tools/players.py` is a question with a stable
key, e.g. `0033-dobson-2|apps|1919-1920 Barnsley`. Sending opens a GitHub issue whose text ends in a
`<!-- review-answers {...} -->` block. `.github/workflows/review.yml` runs on issues from
collaborators that contain such a block: `tools/review.py apply` combines the player's cards with the
answers and the workflow opens a pull request (branch `review/issue-N`, "Closes #N"). Editing the
issue re-runs it and updates the same pull request. If the cards changed after the page was built (a
fingerprint of the card files is in the block) or a question is unanswered, nothing is changed and
the workflow says why on the issue.

One-time setting: Settings → Actions → General → Workflow permissions → tick "Allow GitHub Actions to
create and approve pull requests".

## Maintainers page and checklist

`maintainers.html` (not linked from the rest of the site) is the maintainer's view:

- **Checklist**: `content/maintenance.md`, shown with progress. It lists what still needs checking
  or fixing after the move from Publisher. Tick an item by changing `- [ ]` to `- [x]`. Hand-written
  sections can be edited freely; the sections marked "generated" (card numbers given to different
  players, career rows, sources to trace, cards missing a detail) are refreshed from the content
  files by `python3 tools/report.py`, which keeps ticks. The publish step runs it too, so the
  maintainers page is always current.
- **Page index**: every page of the original Publisher files, with its file name, team section, and
  links to the cards or feature built from it. Filter by page ("26c"), file, team, player or number.
  In the checklist, `p344` links to that row and `0198-mcmenemy` to that card.

The site shows no page numbers, since the book was never published. The content files keep them:
`source_page` and `see_page` on cards, `pages` on teams and features, and `content/source-pages.csv`
for the file names. References in the text such as "(see page 136)" are shown on the site as links
to the player, feature or team that page holds, and dropped if the page is not on the site.

## Comments

Player, team and feature pages have a Discussion section at the bottom, run by
[giscus](https://giscus.app). Comments are stored in the repository's
[Discussions](https://github.com/sloscal1/pinnace-project/discussions), under Announcements, with
one thread per page named after its address (e.g. `players/0622-brandon`). A thread appears when
someone first comments. Readers need a free GitHub account.

The comments take their colours and fonts from `web/giscus-*.css`, one file per palette and light or
dark mode. If you change the colours in `web/style.css`, change them there too.

To moderate, open the thread in Discussions, where you can edit, hide or delete comments, or lock
the thread. Renaming a card file starts a new thread for that card, and the old one stays in
Discussions. To take comments off the site, clear `giscus_repo` in `content/site.md`.

## Publishing

The site is published with GitHub Pages. Every change saved to `main` rebuilds and redeploys it
(`.github/workflows/pages.yml`), which takes about two minutes.

## Visit counts

Visits are counted by [GoatCounter](https://www.goatcounter.com), which sets no cookies and keeps
no personal data, so the site needs no cookie banner. Set `goatcounter:` in `content/site.md` to
the site's GoatCounter code; the stats are then at `https://<code>.goatcounter.com`. Only each
page's path is sent (no query string, and shared checklists never leave the browser). The
maintainers and 404 pages aren't counted. Leave the setting blank to stop counting.

The footer shows the site's total ("· 1,234 visits") when "Allow adding visitor counts on your
website" is on in GoatCounter's site settings; with it off, the footer shows no count. GoatCounter
caches the total for up to four hours.

## Copyright

`COPYRIGHT.md` is the copyright statement; the site shows it as `copyright.html`, linked from every
page's footer ("© Copyright and sources"). In short: the compilation and Michael Postles's own text are © Michael Postles; text
adapted from Wikipedia stays under CC BY-SA; other sources remain their authors' and are credited
where used.

## Build locally

The build uses only the Python standard library.

    python3 tools/check.py      # the rules for career rows; the publish step runs it first
    python3 tools/build.py
    cd site && python3 -m http.server 8731      # then open http://localhost:8731

`site/` is plain HTML, CSS and JS and can be uploaded as is to GitHub Pages, S3 or any static host.

## Migration from Publisher

`content/` was extracted from the original MS Publisher files, which are not kept in this
repository. From now on `content/` is the master copy: edit it directly.

## Checklists

Checklists are stored in each visitor's browser. There are no accounts and no server.

- **Share link:** the list is encoded in the URL (one bit per card uid). The person you send it to
  sees a read-only view and can copy it into their own checklist.
- **History:** the last 10 versions are kept. A snapshot is taken before the first change in each
  visit, before loading a backup or shared list, before a restore, and on each share.
- **Backup:** save the list to, or load it from, a JSON file.
- **GitHub copy (optional):** a visitor with a GitHub account can paste a token that has only the
  `gist` scope. The browser then keeps a copy in a secret gist of theirs (`pinnace-checklist.json`)
  and syncs it with GitHub's API directly. The site still needs no server of its own. The browser's
  copy stays the main one. Each sync merges the two copies against the list they last agreed on, so
  changes made on different devices are combined rather than overwritten.
