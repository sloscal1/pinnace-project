---
# Site-wide settings. Rebuild after editing: .venv/bin/python tools/build.py
#
# style: the look visitors get by default. One of:
#   classic     plain, modern layout (not offered in the style picker)
#   programme   1920s match programme: cream paper, condensed headings, ruled tables
#   album       cigarette-card album: cards sit in slots, missing cards show as empty slots
#   club        team pages and tiles wear the club's colours (team files' `colours:` line)
#   matchday    programme + album + club together
style: matchday
# theme: light or dark is what visitors see until they use the light/dark button; system follows
# their device's setting.
theme: light
# style_picker: yes shows a "Style" switcher on every page so visitors can try the options.
# Set it to no once a style has been chosen.
style_picker: yes
# site_url: where the site is published. The 404 page uses it to link back to the site from any
# missing address.
site_url: https://www.pinnacebios.co.uk/
# giscus: comments under each player, team and feature page, stored in GitHub Discussions. Readers
# need a free GitHub account. Clear giscus_repo to take the comments off the site. The ids come from
# https://giscus.app (enter the repository there and it shows them).
giscus_repo: sloscal1/pinnace-project
giscus_repo_id: R_kgDOVWVmfA
giscus_category: Announcements
giscus_category_id: DIC_kwDOVWVmfM4DKaXF
# goatcounter: the site's code at https://www.goatcounter.com (the part before .goatcounter.com),
# which counts visits without cookies or personal data. The stats are at
# https://<code>.goatcounter.com. Leave it blank to stop counting.
goatcounter: pinnacebios
---
