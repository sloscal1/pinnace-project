# Maintenance checklist

Things to check or fix, found while moving the book from Publisher to this site. Tick an item by
changing `- [ ]` to `- [x]` (on GitHub: open this file, click the pencil, edit, commit). The site's
maintainers page shows this list with progress, and links each card (`0198-mcmenemy`) and page
(`p344`, the original Publisher page) to the site.

The sections marked "generated" are refreshed from the content files by
`python3 tools/report.py`, which keeps ticks. Everything else is written by hand: add items or notes
anywhere outside the generated sections.

## Needs a decision

- [ ] p285 `1877-three`: "A card anomaly in terms of identification. This image could be one of three." Decide what the card page should say.
- [ ] p958 `1174-`: a heading with no text. The scan reads "A. H. Collins".
- [ ] p964, p965 (Woking): cards with a name and empty birth/death lines only (`1424-shaw`, `2428-crane`).
- [ ] Card 558: given to both `0558-thompson` (p137) and `0558-jones` (p139a), and Thompson's page shows the E. Jones scan. An external checklist gives 558 as E. Jones.
- [ ] p432 `0625-lodge`: listed as Lodge, but the scan reads "J. Barrass" with 625 printed on it.
- [ ] p236 `2318-green`: listed as "F.N.E. Green", but the scan reads "F. N. S. Creek".
- [ ] p761 `2057-foweather`: given 2057, the same as `2057-short`; Foweather's scan shows 1763.
- [ ] p67, p183, p186, p189, p210, p856: one more card scan than cards. The extra scan is with the team's photos; it may be a second version of one of the cards. (p592 done: the J. FINLAY spelling of 889 is `0889-finlay-2`.)
- [ ] p822 `1732-clark`: the Biography starts mid-sentence ("1911/12 on their books without making the first eleven..."). The Publisher page starts the same way, and the opening is not on the pages either side (821, 823) or anywhere else in the book, so it was lost in the original. It probably said he joined Hull City in 1911.
- [ ] `0266-quinn` / `0266-quinn-2`: the register-based sources (Wikipedia, mufcinfo) spell the surname Quin, one n. Decide whether to follow them or the cards' Quinn.
- [ ] `0120-graham`: the 1922 club is given as Brighton & Hove Albion, but Wikipedia and the Grecian Archive say New Brighton. Check the .pub page.
- [ ] p144 (Bristol Rovers): a page about 'Tancy' Lea's 1921 Cup Final shirt and programme, shown as team photos and a note. It could become a feature.
- [ ] Copyright: confirm the statement in `COPYRIGHT.md` with Michael Postles.
- [ ] Wikipedia credit: many card biographies are adapted from Wikipedia without naming the article. CC BY-SA asks for credit, so add a source footnote linking the article (as the features have) when checking each card.
- [ ] Unidentified players: the compiler could not trace these and they are notes on the team page. Where the page gives card numbers (p236, p281) they are also name-only cards. p220 Civil Service, p224 Clapton, p236 Corinthians, p281 Dulwich Hamlet, p658 Oxford City, p906 Tufnell Park, p948 West Norwood, p980 Wycombe Wanderers.
- [ ] Unidentified players have numbered cards: the scans on those team pages show card numbers (on Civil Service, numbers in the 2390s and 2400s) and some names differ from the typed list (scan "A. E. Batchelor", typed "A.E.Butcher"; "F. J. Hayns" / "F.J. Haynes"). Decide whether they should be name-only cards on the checklist, as on p236 and p281. On p220, C.W. Harbridge is now card `0146-harbridge-3`, the Civil Service version of card 146.
- [x] p342 `1399-morgan`: the name line is a research note ("Although H. Morgan was probably a Grimsby player, research has found no trace..."). The player is presumably H. Morgan; set the name. Done: named H. Morgan; the note is the card's biography.
- [x] p344: Thomas 'Tommy' Talks has a biography but no "Card" heading, so he is not a card yet. His text is at the end of `0941-smith`; his scan is with the Grimsby Town photos. Done: card `0942-talks`.
- [x] p303: Andrew Nesbit Wilson's biography has no "Card" heading either. His scan shows card 382 with Dunfermline on the front, so he is `0382-wilson-2`, a second version of `0382-wilson` (Middlesbrough, p551). Check the two biographies against each other: they differ in places (e.g. his son's details). Done: the card exists; combining the two is tracked under "Same player, details to combine".
- [x] p56a `1147-brown`: the 1915-1924 career row (181 apps) had no club. Done: Raith R, as the Biography says.

## Same player, names disagree

Cards that are clearly one person but spell the name differently. The fuller name has already been copied across wherever the cards agreed; these need someone to choose, so nothing was changed.

- [ ] `0245-gould` / `0245-gould-2`: William Ross or William Rose. No source found for either; the cards also disagree on his birth year (1899 or 1892). Needs his Ayr birth entry (ScotlandsPeople).
- [ ] `0892-paton` / `0892-paton-2`: Henry or Harold D. Sources give only "Harry D. Paton" / "H.D. Paton" (London Hearts, Newcastle United Mad), so the D is likely right but Henry or Harold needs his 1897 Larkhall birth entry (ScotlandsPeople).
- [x] `0076-cresswell` / `0076-cresswell-2`: Warnsford or Warneford. Done: Warneford (Wikipedia, Everton Heritage Society); death year set to 1973 on both, as every source gives.
- [x] `0098-mccrae` / `0098-mccrae-2`: James Clark Fulton or James Fulton Clark. Done: James Clark Fulton (Wikipedia, mufcinfo).
- [x] `0120-graham` / `0120-graham-2`: Joseph/John Gilpin or Joseph Gilpin. Done: Joseph Gilpin (Wikipedia, Exeter City's Grecian Archive).
- [x] `0172-armstrong` / `0172-armstrong-2` / `0172-armstrong-3`: Williams or William. Done: Williams (Wikipedia, citing Canary Citizens); no source has William.
- [x] `0266-quinn` / `0266-quinn-2`: "Wiliam John Joseph" or John Joseph. Done: John Joseph 'Jack' (Wikipedia, from the Scottish registers; mufcinfo). No source has William.
- [x] `0382-wilson` / `0382-wilson-2`: Nisbet or Nesbit. Done: Nesbit (Wikipedia, Hamilton Accies Memory Bank, London Hearts). The Scottish Football Historians Group has Nisbet; only the birth register would settle it.
- [x] `0534-robson` / `0534-robson-2`: Edward 'Ned' or Ernest 'Ed'. Done: Edward 'Ned' (Wikipedia has Edward Riddell, as "Ed Robson"; a Portsmouth profile has "sometimes known as Ned"). No source has Ernest.
- [x] `0565-jennings` / `0565-jennings-2`: 'Billy' or 'Bill'. Done: 'Bill' (Hatters Heritage, OzWhite's Leeds history).
- [x] `0639-kasher` / `0653-kasher`: Joseph William Robinson or John William. Done: Joseph William Robinson (Wikipedia, citing the Encyclopaedia of Stoke City; 1911 census has Joseph William).
- [x] `0759-palmer` / `0759-palmer-2`: 'Billy' or 'Bill'. Done: 'Billy' (Wikipedia). Everton's encyclopedia has 'Bill', so either is defensible. Wikipedia gives his death as 1955, not April 1958; not changed.
- [x] `0826-hawes` / `0826-hawes-2`: Albert Robert or Arthur Robert. Done: Arthur Robert (Wikipedia, worldfootball, vintagefootballers); 'Tricky', from the book's biography, on both.
- [x] `0905-o-brien` / `0905-o-brien-2`: Terrance or Terence. Done: Terence (NI Football blog; the usual spelling). Wikipedia has Terrance.

## Same player, details to combine (generated)

A player issued on more than one card (a different club on the front, or a second number) has his
Career, Representative, Honours, Biography and Sources written once, in one card's file. Each of the
other cards has a `same_player:` line naming that file and none of those sections, and the site shows
the shared details on every card's page. A fix made in the one file then appears on all of them.

Where all copies agreed, the cards have been linked already. The players below still have a separate
copy on each card, and the copies differ. To combine one, open the card named "keep in" and make
its sections the best version, taking anything worth keeping from the other card(s). Then in each
other card delete the Career, Representative, Honours, Biography and Sources sections (keep
Collector notes), and below the `see_page:` line add `same_player:` and the "keep in" card's name,
e.g. `same_player: 0044-wren-2`. The item disappears from the list once the cards are linked.

<!-- generated: same-player-bio -->
<details><summary>Only the biographies differ (7)</summary>

- [ ] keep in `0020-branston-2` (Rotherham County, p764); combine `0020-branston` (Preston North End, p699) into it
- [ ] keep in `0061-meehan` (Chelsea, p206); combine `0061-meehan-2` (Manchester Utd, p537) into it
- [ ] keep in `0069-blair-2` (Sheffield Wednesday, p795); combine `0069-blair` (Cardiff City, p181) into it
- [ ] keep in `0126-fitchford` (Port Vale, p680); combine `1743-fitchford` (Port Vale, p688) into it
- [ ] keep in `0146-harbridge` (Charlton, p195); combine `0146-harbridge-3` (Civil Service, p220), `0146-harbridge-2` (Reading, p737) into it
- [ ] keep in `0190-bell-2` (Dundee, p295); combine `0190-bell` (Albion Rovers, p31a) into it
- [ ] keep in `0507-morgan` (Coventry City, p238); combine `0507-morgan-2` (Crystal Palace, p252a) into it

</details>
<!-- end generated -->

<!-- generated: same-player-other -->
<details><summary>Career, Representative or Honours differ (124)</summary>

- [ ] keep in `0003-weston-2` (Stoke, p856); combine `0003-weston` (Aston Villa, p11a) into it. Differs: 0003-weston: Honours; the biographies differ too
- [ ] keep in `0005-taylor-2` (Sheffield Wednesday, p795); combine `0005-taylor` (Huddersfield Town, p421) into it. Differs: 0005-taylor: Honours
- [ ] keep in `0017-millership` (Barnsley, p64); combine `0017-millership-2` (Rotherham County, p763) into it. Differs: 0017-millership-2: 5 career rows in one, 6 in the other; 0017-millership-2: Representative; the biographies differ too
- [ ] keep in `0024-burton-2` (Nottingham Forest, p634); combine `0024-burton` (Derby Co, p273) into it. Differs: 0024-burton: 4 career rows in one, 3 in the other
- [ ] keep in `0029-lane-2` (Millwall, p559); combine `0029-lane` (Birmingham, p79) into it. Differs: 0029-lane: 7 career rows in one, 6 in the other; the biographies differ too
- [ ] keep in `0031-whitehouse` (Birmingham, p77); combine `0031-whitehouse-2` (Birmingham, p80a) into it. Differs: 0031-whitehouse-2: 4 career rows in one, 6 in the other
- [ ] keep in `0033-dobson` (Barnsley, p67); combine `0033-dobson-2` (Norwich City, p613) into it. Differs: 0033-dobson-2: career row 1914-1915 Kimberworth Old Boys / 1914 Kimberworth Old Boys; the biographies differ too
- [ ] keep in `0051-ronald` (Nottingham Forest, p634); combine `0051-ronald-2` (Watford, p920) into it. Differs: 0051-ronald-2: 1920-1921 Watford: goals 0 / 9; the biographies differ too
- [ ] keep in `0053-feerberry` (Brighton & Hove, p125); combine `0053-feebery` (Exeter City, p319a) into it. Differs: 0053-feebery: career row 1907-1908 Hucknall, Bulwell White Star (Both Nottinghamshire t...
- [ ] keep in `0055-colebourne` (Swindon Town, p875); combine `0055-coleburne` (Exeter City, p319a) into it. Differs: 0055-coleburne: career row 1911-1913 Atherton x2, Tyldesley Celtic /  Atherton, Tyldesl...; the biographies differ too
- [ ] keep in `0074-charlton-2` (South Shields, p805); combine `0074-charlton` (Newport County, p571), `0074-charlton-3` (West Ham United, p936) into it. Differs: 0074-charlton: career row 1915-1918 Colombia School Sunderland, Southwick Columbia's, S...; the biographies differ too
- [ ] keep in `0079-bliss-2` (Tottenham Hotspur, p892); combine `0079-bliss` (Clapton Orient, p225) into it. Differs: 0079-bliss: career row 1907-1911 New Invention, Bilston United, Willenhall Swifts, Will...; 0079-bliss: Representative
- [ ] keep in `0099-puddefoot` (Falkirk, p322); combine `0099-puddefoot-2` (West Ham United, p937) into it. Differs: 0099-puddefoot-2: 7 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0107-fazackerley` (Everton, p305); combine `0107-fazackerley-2` (Sheffield United, p785), `0107-fazackerley-3` (Wolverhampton Wanderers, p969) into it. Differs: 0107-fazackerley-2: 7 career rows in one, 10 in the other; 0107-fazackerley-2: Honours; the biographies differ too
- [ ] keep in `0114-hird-2` (Bury, p165); combine `0114-hird` (Blackpool, p90) into it. Differs: 0114-hird: career row 1912-1914 Bolton Church ads Club, Bolton Parish Church, Horwich R...
- [ ] keep in `0121-simms-2` (South Shields, p808); combine `0121-simms` (Luton Town, p489) into it. Differs: 0121-simms: career row 1909-1911 South Shields Adelaide, Murton Colliery Welfare / 1909...; the biographies differ too
- [ ] keep in `0122-elvey` (Arsenal, p49); combine `0122-elvey-2` (Bolton Wanderers, p99) into it. Differs: 0122-elvey-2: 4 career rows in one, 3 in the other
- [ ] keep in `0134-douglas-2` (Leicester City, p459); combine `0134-douglas` (Burnley, p157), `0134-douglas-3` (Oldham Ath, p645) into it. Differs: 0134-douglas-3: 9 career rows in one, 6 in the other; 0134-douglas: 9 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0135-currie-2` (Wigan, p956); combine `0135-currie` (Leicester City, p458) into it. Differs: 0135-currie: 3 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0138-hart` (Airdrie, p26); combine `0138-hart-2` (Everton, p307) into it. Differs: 0138-hart-2: 4 career rows in one, 3 in the other; the biographies differ too
- [ ] keep in `0139-watson` (Airdrie, p26a); combine `0139-watson-2` (Bradford City, p110) into it. Differs: 0139-watson-2: 4 career rows in one, 3 in the other
- [ ] keep in `0149-stevens-2` (Hull City, p429); combine `0149-stevens` (Coventry City, p239) into it. Differs: 0149-stevens: career row 1923-1925 Dudley Bean x2, Litchfield City / 1923-1925 Dudley B...
- [ ] keep in `0150-mercer-2` (Sheffield United, p786); combine `0150-mercer` (Hull City, p429) into it. Differs: 0150-mercer: 1913-1921 Hull C: goals 26 / 27; the biographies differ too
- [ ] keep in `0152-morrall` (Grimsby Town, p344); combine `0152-morrall-2` (Hull City, p429) into it. Differs: 0152-morrall-2: 4 career rows in one, 3 in the other
- [ ] keep in `0158-mcbain-2` (Everton, p308); combine `0158-mcbain` (Ayr Utd, p46a), `0158-mcbain-3` (Manchester Utd, p539) into it. Differs: 0158-mcbain-3: 10 career rows in one, 9 in the other; 0158-mcbain: 10 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0160-richardson-2` (Millwall, p560); combine `0160-richardson` (Ayr Utd, p44) into it. Differs: 0160-richardson: 7 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0163-mcdougall-2` (Falkirk, p321); combine `0163-mcdougall` (Ayr Utd, p46a) into it. Differs: 0163-mcdougall: 5 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0165-doran-2` (Manchester City, p526); combine `0165-doran` (Brighton & Hove, p125) into it. Differs: 0165-doran: career row 1911-1919 Newcastle St Wilfred's, Gillingham, Gravesend, Pontypr...; the biographies differ too
- [ ] keep in `0170-stringfellow-2` (Portsmouth, p691); combine `0170-stringfellow` (Hearts, p358) into it. Differs: 0170-stringfellow: 8 career rows in one, 9 in the other; the biographies differ too
- [ ] keep in `0172-armstrong` (Norwich City, p613); combine `0172-armstrong-2` (Portsmouth, p691), `0172-armstrong-3` (Sheffield Wednesday, p798) into it. Differs: 0172-armstrong-2: career row 1911-1912 Hedgefield, Scotswood / 1911-1912 Hedgfield, Sco...
- [ ] keep in `0173-amos-2` (Millwall, p559); combine `0173-amos` (Brentford, p117) into it. Differs: 0173-amos: career row 1920-1922 Brentford / 1913-1922 Brentford; the biographies differ too
- [ ] keep in `0183-gilchrist-2` (Preston North End, p700); combine `0183-gilchrist` (Glasgow Celtic, p254) into it. Differs: 0183-gilchrist: 11 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0187-hillhouse` (Albion Rovers, p31); combine `0187-hillhouse-2` (Third Lanark, p883) into it. Differs: 0187-hillhouse-2: 6 career rows in one, 4 in the other
- [ ] keep in `0191-troup-2` (Everton, p311a); combine `0191-troup` (Dundee, p295) into it. Differs: 0191-troup: 5 career rows in one, 7 in the other
- [ ] keep in `0192-gibbon-2` (Luton Town, p489); combine `0192-gibbon` (Dundee, p295) into it. Differs: 0192-gibbon: 5 career rows in one, 6 in the other
- [ ] keep in `0221-lavery` (Port Vale, p681); combine `0221-lavery-2` (St Mirren, p778) into it. Differs: 0221-lavery-2: 13 career rows in one, 14 in the other
- [ ] keep in `0225-hugall-2` (Hamilton Acc, p351); combine `0225-hugall` (Clapton Orient, p225) into it. Differs: 0225-hugall: 5 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0231-wall` (Hamilton Acc, p351); combine `0231-wall-2` (Oldham Ath, p646), `0231-wall-3` (Rochdale, p758) into it. Differs: 0231-wall-2: 7 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0232-taylor-2` (Oldham Ath, p647); combine `0232-taylor` (Huddersfield Town, p422) into it. Differs: 0232-taylor: 6 career rows in one, 5 in the other; 0232-taylor: Honours
- [ ] keep in `0234-heathcote-2` (Notts County, p627); combine `0234-heathcote` (Blackpool, p91) into it. Differs: 0234-heathcote: 8 career rows in one, 6 in the other; the biographies differ too
- [ ] keep in `0245-gould-2` (Glasgow Rangers, p750); combine `0245-gould` (Queens Park, p708) into it. Differs: 0245-gould: career row 1919-1921 Queens Park / 1919-1920 Queens Park; the biographies differ too
- [ ] keep in `0246-dickson` (Hamilton Acc, p351); combine `0246-dickson-2` (Queens Park, p708) into it. Differs: 0246-dickson-2: career row 1918-1921 QPR (Scot) / 1918-1921 Queens Park; the biographies differ too
- [ ] keep in `0251-jones-2` (West Bromwich Albion, p928); combine `0251-jones` (Swansea Town, p771) into it. Differs: 0251-jones: 1920-1922 Swansea T: apps 74 / 78; 0251-jones: Representative; the biographies differ too
- [ ] keep in `0252-brown` (Northampton Town, p603); combine `0252-brown-2` (Swansea Town, p772) into it. Differs: 0252-brown-2: 6 career rows in one, 7 in the other
- [ ] keep in `0260-little` (Hamilton Acc, p352); combine `0260-little-2` (Motherwell, p514) into it. Differs: 0260-little-2: 6 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0262-cashmore-2` (Notts County, p627); combine `0262-cashmore` (Cardiff City, p181) into it. Differs: 0262-cashmore: career row 1910-1912 Sparkhill Avondale, Bromsgrove Rovers, Stourbridge ...; the biographies differ too
- [ ] keep in `0265-morris-2` (Manchester City, p528); combine `0265-morris` (Clyde, p172) into it. Differs: 0265-morris: 8 career rows in one, 6 in the other
- [ ] keep in `0266-quinn` (Ayr Utd, p44); combine `0266-quinn-2` (Clyde, p172) into it. Differs: 0266-quinn-2: career row 1910-1912 Nelson, Arthurlie, Chorley, Ecclesborough / 1910-191...; the biographies differ too
- [ ] keep in `0278-walker-2` (St Mirren, p779); combine `0278-walker` (Dumbarton, p288) into it. Differs: 0278-walker: 6 career rows in one, 5 in the other
- [ ] keep in `0279-mcdermiad` (Glasgow Rangers, p750); combine `0279-mcdermid` (Dumbarton, p288) into it. Differs: 0279-mcdermid: career row 1916-1917 Queens Park / 1916-1917 QPR (Scotland); the biographies differ too
- [ ] keep in `0280-scott-2` (Third Lanark, p885); combine `0280-scott` (Dumbarton, p288) into it. Differs: 0280-scott: 5 career rows in one, 4 in the other
- [ ] keep in `0282-cock` (Chelsea, p205); combine `0282-cock-2` (Everton, p311a), `0282-cock-3` (Notts County, p628) into it. Differs: 0282-cock-3: 8 career rows in one, 7 in the other; the biographies differ too
- [ ] keep in `0286-peers` (Port Vale, p682); combine `0286-peers-2` (Wolverhampton Wanderers, p969) into it. Differs: 0286-peers-2: 5 career rows in one, 7 in the other; 0286-peers-2: Representative; the biographies differ too
- [ ] keep in `0287-harrison-3` (Wolverhampton Wanderers, p970); combine `0287-harrison` (Manchester Utd, p538), `0287-harrison-2` (Port Vale, p682) into it. Differs: 0287-harrison-2: 6 career rows in one, 5 in the other; 0287-harrison-2: Honours; 0287-harrison: 6 career rows in one, 5 in the other; the biographies differ too
- [ ] keep in `0292-pearson-2` (Port Vale, p683); combine `0292-pearson` (Liverpool, p479) into it. Differs: 0292-pearson: career row 1910-1911 Hebburn Colliery, Hebburn Argyle / 1910-1911 Hebburn...; the biographies differ too
- [ ] keep in `0306-broad` (Millwall, p562); combine `0306-broad-2` (Stoke, p858) into it. Differs: 0306-broad-2: Honours
- [ ] keep in `0307-mcalpine` (Gillingham, p336); combine `0307-mcalpine-2` (Millwall, p561) into it. Differs: 0307-mcalpine-2: 6 career rows in one, 5 in the other; the biographies differ too
- [ ] keep in `0329-clennell` (Cardiff City, p184); combine `0329-clennell-2` (Everton, p311a) into it. Differs: 0329-clennell-2: 7 career rows in one, 9 in the other; 0329-clennell-2: Honours
- [ ] keep in `0330-kirsopp-2` (Everton, p305); combine `0330-kirsopp` (Bury, p166) into it. Differs: 0330-kirsopp: 8 career rows in one, 7 in the other
- [ ] keep in `0340-walker-2` (Merthyr Town, p500); combine `0340-walker` (Bristol City, p139a) into it. Differs: 0340-walker: 9 career rows in one, 8 in the other
- [ ] keep in `0341-crompton` (Bristol Rovers, p141); combine `0341-crompton-2` (Exeter City, p313) into it. Differs: 0341-crompton-2: 6 career rows in one, 7 in the other
- [ ] keep in `0382-wilson` (Middlesbrough, p551); combine `0382-wilson-2` (Dunfermline, p303) into it. Differs: 0382-wilson-2: 11 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0393-raitt-2` (Everton, p311b); combine `0393-raitt` (Dundee, p296) into it. Differs: 0393-raitt: career row 1913-1914 Buckhaven Victoria, Buckhaven Thistle / 1913-1915 Buck...
- [ ] keep in `0400-trotter-2` (Sheffield Wednesday, p799); combine `0400-trotter` (Bury, p166) into it. Differs: 0400-trotter: career row 1918-1919 Parsons Turbine Works / 1918 Parsons Turbine Works; the biographies differ too
- [ ] keep in `0409-harris-2` (Leeds United, p448); combine `0409-harris` (Bristol City, p135) into it. Differs: 0409-harris: 5 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0410-roulson-3` (Swansea Town, p772); combine `0410-roulson` (Birmingham, p76) into it. Differs: 0410-roulson: career row 1911 Cammell Laird (Merseyside) / 1910-1912 Cammell Laird (She...; the biographies differ too
- [ ] keep in `0416-steele-2` (Huddersfield Town, p423); combine `0416-steele` (Bristol Rovers, p142) into it. Differs: 0416-steele: 5 career rows in one, 4 in the other; 0416-steele: Honours; the biographies differ too
- [ ] keep in `0417-bethune-2` (Brentford, p118); combine `0417-bethune` (Bristol Rovers, p151) into it. Differs: 0417-bethune: 3 career rows in one, 10 in the other
- [ ] keep in `0419-croal-2` (Fulham, p331); combine `0419-croal` (Chelsea, p208) into it. Differs: 0419-croal: 6 career rows in one, 5 in the other; the biographies differ too
- [ ] keep in `0425-harwood` (Portsmouth, p693); combine `0425-harwood-2` (Swansea Town, p772) into it. Differs: 0425-harwood-2: career row 1908-1909 Tooting Graveney, Southend United / 1908-1919 Toot...
- [ ] keep in `0429-utley` (Manchester City, p527); combine `0429-utley-2` (Sheffield United, p788) into it. Differs: 0429-utley-2: 4 career rows in one, 6 in the other; 0429-utley-2: Honours; the biographies differ too
- [ ] keep in `0436-hopkin-2` (Manchester Utd, p540); combine `0436-hopkin` (Liverpool, p481) into it. Differs: 0436-hopkin: career row 1912 Darlington — Tottenham H (wartime guest) / 1912 Darlington; the biographies differ too
- [ ] keep in `0441-harrop-2` (Sheffield United, p789); combine `0441-harrop` (Aston Villa, p11a) into it. Differs: 0441-harrop: career row 1900 Ranmoor Wesleyans / 1900-1903 Ranmoor Wesleyans; the biographies differ too
- [ ] keep in `0456-fotheringham` (Airdrie, p26); combine `0456-fotheringham-2` (Dundee, p296) into it. Differs: 0456-fotheringham-2: 6 career rows in one, 5 in the other; the biographies differ too
- [ ] keep in `0489-crawford-2` (Reading, p740); combine `0489-crawford` (Millwall, p562) into it. Differs: 0489-crawford: 6 career rows in one, 5 in the other; the biographies differ too
- [ ] keep in `0490-wood` (South Shields, p809); combine `0490-woods` (Newcastle Utd, p595) into it. Differs: 0490-woods: career row 1911-1915 Norwich C* / 1911 Norwich C; the biographies differ too
- [ ] keep in `0528-lea` (Bristol Rovers, p143); combine `0528-lea-2` (Wolverhampton Wanderers, p971) into it. Differs: 0528-lea-2: career row 1913-1922 Wolves / 1913-1922 Wolverhampton W
- [ ] keep in `0542-langford-2` (Swindon Town, p878); combine `0542-langford` (Halifax Town, p410) into it. Differs: 0542-langford: 6 career rows in one, 5 in the other
- [ ] keep in `0554-burkinshaw-2` (Halifax Town, p410); combine `0554-burkinshaw` (Birmingham, p77) into it. Differs: 0554-burkinshaw: 5 career rows in one, 3 in the other
- [ ] keep in `0563-beel-2` (Merthyr Town, p501); combine `0563-beel` (Chesterfield, p214) into it. Differs: 0563-beel: 8 career rows in one, 10 in the other; the biographies differ too
- [ ] keep in `0564-williams` (Merthyr Town, p502); combine `0564-williams-2` (Sheffield Wednesday, p798) into it. Differs: 0564-williams-2: career row 1919 Pentrebach / 1919-1920 Pentrebach; 0564-williams-2: Honours; the biographies differ too
- [ ] keep in `0574-dickinson-2` (Sheffield Wednesday, p799); combine `0574-dickinson` (Bradford PA, p108a) into it. Differs: 0574-dickinson: 4 career rows in one, 3 in the other
- [ ] keep in `0575-crosier` (Bradford PA, p108a); combine `0575-crozier` (Grimsby Town, p344) into it. Differs: 0575-crozier: career row 1911-1914 Middlesbrough / 1910-1914 Middlesbrough
- [ ] keep in `0577-mclean` (Bradford PA, p104); combine `0577-mclean-2` (Dundee, p297) into it. Differs: 0577-mclean-2: 7 career rows in one, 12 in the other; the biographies differ too
- [ ] keep in `0581-allan` (Bury, p167); combine `0581-allan-2` (Reading, p740) into it. Differs: 0581-allan-2: 4 career rows in one, 6 in the other; the biographies differ too
- [ ] keep in `0613-wood-2` (Newport County, p572); combine `0613-wood` (Gillingham, p338) into it. Differs: 0613-wood: career row 1911-1916 Fulham / 1911-1915 
- [ ] keep in `0617-cheetham` (Bradford City, p111); combine `0617-cheetham-2` (Hull City, p430) into it. Differs: 0617-cheetham-2: career row  Thatto Heath / 1919 Thatto Heath
- [ ] keep in `0620-gilhooley-2` (Sunderland, p869); combine `0620-gilhooley` (Hull City, p431) into it. Differs: 0620-gilhooley: career row 1912-1914 Glencraig Celtic, G. Celtic (trial) Abercorn, Vale...; the biographies differ too
- [ ] keep in `0622-brandon` (Bradford PA, p108); combine `0622-brandon-2` (Hull City, p431) into it. Differs: 0622-brandon-2: 7 career rows in one, 5 in the other; the biographies differ too
- [ ] keep in `0628-howarth-2` (Leeds United, p450); combine `0628-howarth` (Bristol Rovers, p143) into it. Differs: 0628-howarth: 1913-1921 Bristol C: goals 23 / 22
- [ ] keep in `0629-wood` (Leeds United, p452); combine `0629-wood-2` (Sheffield Wednesday, p799) into it. Differs: 0629-wood-2: career row 1919 Crook Town /  Crook Town
- [ ] keep in `0633-bown` (Halifax Town, p411); combine `0633-bown-2` (Leicester City, p459) into it. Differs: 0633-bown-2: 5 career rows in one, 4 in the other
- [ ] keep in `0643-whitworth-2` (Northampton Town, p607); combine `0643-whitworth` (Crystal Palace, p249) into it. Differs: 0643-whitworth: 8 career rows in one, 5 in the other
- [ ] keep in `0646-campbell-2` (Swansea Town, p773); combine `0646-campbell` (Oldham Ath, p648) into it. Differs: 0646-campbell: career row 1919-1920 Queens Park / 1919 Queens Park
- [ ] keep in `0651-dempster-2` (Sunderland, p870); combine `0651-dempster` (Airdrie, p26a) into it. Differs: 0651-dempster: 7 career rows in one, 8 in the other
- [ ] keep in `0680-thorpe` (Blackburn Rovers, p85); combine `0680-thorpe-2` (Lincoln City, p466) into it. Differs: 0680-thorpe-2: 7 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0697-waddell-2` (Oldham Ath, p651); combine `0697-waddell` (Birmingham, p73), `0697-waddell-3` (Preston North End, p704) into it. Differs: 0697-waddell: 16 career rows in one, 9 in the other; the biographies differ too
- [ ] keep in `0702-wood-2` (Huddersfield Town, p424); combine `0702-wood` (Blackpool, p95) into it. Differs: 0702-wood: career row 1911-1913 Hylton Colliery, Sunderland, South Shields / 1912 South...; 0702-wood: Honours; the biographies differ too
- [ ] keep in `0704-swann-2` (Leeds United, p452); combine `0704-swann` (Huddersfield Town, p425) into it. Differs: 0704-swann: 6 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0708-boocock` (Bradford City, p113); combine `0708-boocock-2` (Darlington, p267) into it. Differs: 0708-boocock-2: career row 1908-1909 Sunfield Rovers / 1908 Sunfield Rovers; the biographies differ too
- [ ] keep in `0724-harrold` (Accrington Stanley, p14); combine `0724-harrold-2` (Nottingham Forest, p639) into it. Differs: 0724-harrold-2: 6 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0730-pembleton` (Millwall, p564); combine `0730-pembleton-2` (Notts County, p630) into it. Differs: 0730-pembleton-2: 1922-1927 Millwall: apps 132 / 133
- [ ] keep in `0758-walter` (Bristol Rovers, p146); combine `0758-walter-2` (Huddersfield Town, p426) into it. Differs: 0758-walter-2: career row 1914-1919 Gloucestershire Regiment, Horfield Utd / 1918-1919 ...; the biographies differ too
- [ ] keep in `0759-palmer` (Bristol Rovers, p147); combine `0759-palmer-2` (Gillingham, p339) into it. Differs: 0759-palmer-2: 9 career rows in one, 8 in the other; the biographies differ too
- [ ] keep in `0776-march-2` (Portsmouth, p694); combine `0776-march` (Brighton & Hove, p129) into it. Differs: 0776-march: 4 career rows in one, 2 in the other
- [ ] keep in `0788-bailey` (Charlton, p194); combine `0788-bailey-2` (Clapton Orient, p228) into it. Differs: 0788-bailey-2: 1919-1921 West Ham Utd: apps 84 / 38; the biographies differ too
- [ ] keep in `0790-leach-2` (Queens Park Rangers, p718); combine `0790-leach` (Aston Villa, p11b) into it. Differs: 0790-leach: 4 career rows in one, 7 in the other; the biographies differ too
- [ ] keep in `0793-young` (Aston Villa, p11c); combine `0793-young-2` (Arsenal, p54) into it. Differs: 0793-young-2: 5 career rows in one, 4 in the other
- [ ] keep in `0826-hawes` (South Shields, p813); combine `0826-hawes-2` (Sunderland, p872) into it. Differs: 0826-hawes-2: career row 1913-1915 CEYMS Norwich, Boulton & Paul, Norwich City (all ama...; the biographies differ too
- [ ] keep in `0849-thompson-2` (Tranmere Rovers, p900); combine `0849-thompson` (Millwall, p566) into it. Differs: 0849-thompson: 1922-1923 Tranmere R: goals 5 / 7; the biographies differ too
- [ ] keep in `0863-walker-2` (Newport County, p576); combine `0863-walker` (Accrington Stanley, p13) into it. Differs: 0863-walker: 7 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0866-lythgoe-2` (Newport County, p571); combine `0866-lythgoe` (Manchester City, p520), `0866-lythgoe-3` (Norwich City, p618) into it. Differs: 0866-lythgoe-3: career row 1911-1912 Newbury FC, Walkden Central / 1911-1912 Newbury FC...; 0866-lythgoe: career row 1911-1912 Newbury FC, Walkden Central /  Newbury, Walkden Central
- [ ] keep in `0867-devlin-2` (Newport County, p577); combine `0867-devlin` (Exeter City, p315) into it. Differs: 0867-devlin: 5 career rows in one, 4 in the other; the biographies differ too
- [ ] keep in `0874-moore-2` (Leeds United, p451); combine `0874-moore` (Brighton & Hove, p130) into it. Differs: 0874-moore: 9 career rows in one, 7 in the other; the biographies differ too
- [ ] keep in `0881-toms-2` (Oldham Ath, p652); combine `0881-toms` (Coventry City, p241) into it. Differs: 0881-toms: 1922-1923 Coventry C: note Eccles Utd, CWS Margarine Works. / Eccles Utd, & ...
- [ ] keep in `0899-read-2` (Reading, p743); combine `0899-read` (Queens Park Rangers, p718) into it. Differs: 0899-read: 6 career rows in one, 5 in the other; 0899-read: Representative; the biographies differ too
- [ ] keep in `0900-faulkner-2` (South Shields, p810); combine `0900-faulkner` (Queens Park Rangers, p719) into it. Differs: 0900-faulkner: 8 career rows in one, 9 in the other
- [ ] keep in `0905-o-brien` (Leicester City, p463); combine `0905-o-brien-2` (Queens Park Rangers, p721) into it. Differs: 0905-o-brien-2: 10 career rows in one, 15 in the other; 0905-o-brien-2: Honours; the biographies differ too
- [ ] keep in `0930-myers-2` (Northampton Town, p608); combine `0930-myers` (Aberdare, p36a) into it. Differs: 0930-myers: 9 career rows in one, 11 in the other
- [ ] keep in `0969-poulton` (Bristol City, p137); combine `0969-poulton-2` (Middlesbrough, p555) into it. Differs: 0969-poulton-2: 6 career rows in one, 7 in the other; the biographies differ too
- [ ] keep in `1091-wilson-2` (Tottenham Hotspur, p898); combine `1091-wilson` (Huddersfield Town, p426) into it. Differs: 1091-wilson: 6 career rows in one, 5 in the other; 1091-wilson: Honours
- [ ] keep in `1369-duncan` (Leicester City, p464); combine `0216-duncan` (Leicester City, p458), `0216-duncan-2` (Raith Rovers, p726) into it. Differs: 0216-duncan: 3 career rows in one, 4 in the other
- [ ] keep in `1423-wallace-2` (Motherwell, p517); combine `1423-wallace` (Clydebank, p176) into it. Differs: 1423-wallace: 3 career rows in one, 2 in the other
- [ ] keep in `1902-getgood` (Southampton, p824); combine `1902-getgood-2` (Wolverhampton Wanderers, p975) into it. Differs: 1902-getgood-2: 12 career rows in one, 13 in the other; the biographies differ too

</details>
<!-- end generated -->

## Card numbers given to different players (generated)

<!-- generated: conflicts -->
Card numbers given to players with different names (42). Usually a typo in the number or the name; correct the card file, or tick the item if both are right.

- [ ] **119**: `0119-metcalf` (Accrington Stanley, p16a), `0119-osmond` (Clapton Orient, p227), `0119-metcalf-2` (Stockport County, p847), `0119-metcalf-3` (Swindon Town, p875)
- [ ] **123**: `0123-elvey` (Luton Town, p491), `0123-dunn` (Luton Town, p494)
- [ ] **135**: `0135-anderson` (Clyde, p173c), `0135-currie` (Leicester City, p458), `0135-currie-2` (Wigan, p956)
- [ ] **165**: `0165-doran` (Brighton & Hove, p125), `0165-doran-2` (Manchester City, p526), `0165-scott` (St Mirren, p783)
- [ ] **225**: `0225-hugall` (Clapton Orient, p225), `0225-hugall-2` (Hamilton Acc, p351), `0225-o-hagen` (St Mirren, p778)
- [ ] **254**: `0254-neish` (Clydebank, p176), `0254-ellson` (Halifax Town, p410)
- [ ] **272**: `0272-kerr` (Hibernian, p404), `0272-mcnab` (Morton, p508)
- [ ] **344**: `0344-stansfield` (Bristol Rovers, p142), `0344-smith` (Grimsby Town, p345)
- [ ] **433**: `0433-stephenson` (Huddersfield Town, p423), `0433-lyon` (Leeds United, p450)
- [ ] **515**: `0515-ferguson` (Motherwell, p515), `0515-banks` (Tottenham Hotspur, p896)
- [ ] **525**: `0525-brennan` (Manchester City, p528), `0525-cookson` (Manchester City, p534)
- [ ] **540**: `0540-travers` (Gillingham, p339), `0540-weston` (Swindon Town, p877)
- [ ] **558**: `0558-thompson` (Bristol City, p137), `0558-jones` (Bristol City, p139a)
- [ ] **639**: `0639-watson` (Northampton Town, p605), `0639-kasher` (Stoke, p859)
- [ ] **659**: `0659-allen` (West Ham United, p939), `0659-kay` (West Ham United, p940)
- [ ] **695**: `0695-elliott` (Preston North End, p702), `0695-woodhouse` (Preston North End, p702)
- [ ] **705**: `0705-brough` (Huddersfield Town, p425), `0705-slade` (Huddersfield Town, p425)
- [ ] **1162**: `1162-eatock` (Wigan, p953), `1162-whitfield` (Wigan, p954)
- [ ] **1195**: `1195-kellett` (Crewe Alex, p246), `1195-steele` (Crewe Alex, p246)
- [ ] **1216**: `1216-mcferran` (Darlington, p269), `1216-bradford` (St Mirren, p780)
- [ ] **1253**: `1253-howieson` (Airdrie, p25), `1253-griffin` (Newport County, p578)
- [ ] **1278**: `1278-gillies` (St Mirren, p781), `1278-duff` (St Mirren, p782)
- [ ] **1285**: `1285-ritchie` (Hibernian, p405), `1285-lawson` (St Mirren, p782)
- [ ] **1323**: `1323-sivewright` (Dulwich Hamlet, p281), `1323-brown` (Morton, p510)
- [ ] **1328**: `1328-darvill` (Ilford, p438), `1328-buchanan` (Morton, p512)
- [ ] **1357**: `1357-milne` (Aberdeen, p18), `1357-crighton` (Partick Thistle, p665)
- [ ] **1359**: `1359-middleton` (Aberdeen, p21b), `1359-guilliard` (Dulwich Hamlet, p281)
- [ ] **1424**: `1424-reid` (Motherwell, p518), `1424-shaw` (Woking, p964)
- [ ] **1447**: `1447-sharp` (Albion Rovers, p31c), `1447-brown` (Clyde, p173b)
- [ ] **1558**: `1558-rigby` (Exeter City, p316), `1558-wilson` (Portsmouth, p697)
- [ ] **1663**: `1663-mclean` (Ayr Utd, p46c), `1663-muir` (Ayr Utd, p46c)
- [ ] **1664**: `1664-low` (Ayr Utd, p46c), `1664-nesbit` (Ayr Utd, p46c)
- [ ] **1715**: `1715-spence` (Manchester Utd, p544), `1715-wood` (Manchester Utd, p545)
- [ ] **1754**: `1754-shaw` (Hibernian, p407), `1754-graham` (Leytonstone, p474)
- [ ] **1781**: `1781-murphy` (Derby Co, p277), `1781-slater` (Southend United, p831)
- [ ] **1782**: `1782-hampson` (Hartlepool Utd, p415), `1782-barnes` (Southend United, p832)
- [ ] **1783**: `1783-christie` (Southampton, p822), `1783-dobson` (Southend United, p832)
- [ ] **1997**: `1997-sibbald` (Southport, p835), `1997-tyler` (Stalybridge Celtic, p843)
- [ ] **2025**: `2025-cairney` (Glasgow Celtic, p259), `2025-dixon` (Halifax Town, p413)
- [ ] **2052**: `2052-harris` (Rotherham County, p768), `2052-emmett` (Rotherham County, p769)
- [ ] **2057**: `2057-foweather` (Rochdale, p761), `2057-short` (Rochdale, p761)
- [ ] **2437**: `2437-noble` (Leeds United, p454), `2437-sherwin` (Leeds United, p454)
<!-- end generated -->

## Cards missing a detail (generated)

<!-- generated: details -->
Cards with a missing detail. Often the book simply has none; check the .pub page and fill it in, or tick the item.

<details><summary>no card scan (0)</summary>


</details>

<details><summary>no career rows (80)</summary>

- [ ] `0135-anderson` (Clyde, p173c)
- [ ] `0146-harbridge` (Charlton, p195)
- [ ] `0167-spencer` (Brighton & Hove, p132a)
- [ ] `0254-neish` (Clydebank, p176)
- [ ] `0268-thomson` (Clyde, p173b)
- [ ] `0277-mackie` (Dumbarton, p288)
- [ ] `0282-cock-2` (Everton, p311a)
- [ ] `0318-collins` (Newport County, p573)
- [ ] `0319-mann` (Newport County, p573)
- [ ] `0430-feebury` (Crystal Palace, p252a)
- [ ] `0433-stephenson` (Huddersfield Town, p423)
- [ ] `0438-walker` (Aston Villa, p7)
- [ ] `0676-kirton` (Aston Villa, p9)
- [ ] `0695-woodhouse` (Preston North End, p702)
- [ ] `0799-paterson` (Derby Co, p275)
- [ ] `0959-nicholas` (Corinthians, p231)
- [ ] `0960-butcher` (Corinthians, p236)
- [ ] `0963-morrison` (Corinthians, p231)
- [ ] `0968-coleman` (Dulwich Hamlet, p279)
- [ ] `1169-goodens` (Wimbledon, p958)
- [ ] `1174-` (Wimbledon, p958)
- [ ] `1176-macey` (Wimbledon, p960)
- [ ] `1188-dickinson` (Barrow, p71d)
- [ ] `1190-charlton` (Crewe Alex, p247a)
- [ ] `1319-henderson` (Hearts, p356)
- [ ] `1323-sivewright` (Dulwich Hamlet, p281)
- [ ] `1359-guilliard` (Dulwich Hamlet, p281)
- [ ] `1367-brooker` (Dulwich Hamlet, p281)
- [ ] `1368-goodliffe` (Dulwich Hamlet, p281)
- [ ] `1370-jonas` (Dulwich Hamlet, p280)
- [ ] `1371-evans` (Dulwich Hamlet, p281)
- [ ] `1372-young` (Dulwich Hamlet, p281)
- [ ] `1373-davis` (Dulwich Hamlet, p281)
- [ ] `1374-caesar` (Dulwich Hamlet, p279)
- [ ] `1376-kendrick` (Dulwich Hamlet, p281)
- [ ] `1377-nicol` (Dulwich Hamlet, p281)
- [ ] `1399-morgan` (Grimsby Town, p342)
- [ ] `1424-shaw` (Woking, p964)
- [ ] `1452-meikle` (Airdrie, p25)
- [ ] `1524-hunt` (Dulwich Hamlet, p281)
- [ ] `1549-mcgee` (Portsmouth, p696)
- [ ] `1568-o-gorman` (Wycombe Wanderers, p979)
- [ ] `1587-howard` (Stalybridge Celtic, p841)
- [ ] `1663-mclean` (Ayr Utd, p46c)
- [ ] `1664-nesbit` (Ayr Utd, p46c)
- [ ] `1759-taylor` (Rochdale, p760)
- [ ] `1760-gee` (Rochdale, p758)
- [ ] `1789-payne` (Leytonstone, p474)
- [ ] `1812-ross` (Wimbledon, p960)
- [ ] `1877-three` (Durham, p285)
- [ ] `1960-bond` (Wimbledon, p960)
- [ ] `1977-swan` (Clydebank, p179a)
- [ ] `1980-chalmers` (Clydebank, p175)
- [ ] `1990-bower` (Casuals, p190)
- [ ] `1996-ewer` (Casuals, p191)
- [ ] `2031-mann` (Wimbledon, p962)
- [ ] `2034-stacey` (Wimbledon, p962)
- [ ] `2057-short` (Rochdale, p761)
- [ ] `2171-thomson` (Raith Rovers, p732)
- [ ] `2213-milne` (Clydebank, p179a)
- [ ] `2318-green` (Corinthians, p236)
- [ ] `2319-bell` (Corinthians, p233)
- [ ] `2320-barker` (Corinthians, p236)
- [ ] `2321-moulsdale` (Corinthians, p236)
- [ ] `2324-doggart` (Corinthians, p235)
- [ ] `2394-sharp` (Clydebank, p179)
- [ ] `2411-lowson` (Lincoln City, p467)
- [ ] `2425-mallett` (Woking, p964)
- [ ] `2426-briggs` (Woking, p964)
- [ ] `2427-gibbs` (Woking, p964)
- [ ] `2428-crane` (Woking, p965)
- [ ] `2429-ledger` (Woking, p965)
- [ ] `2430-thayers` (Woking, p965)
- [ ] `2431-harman` (Woking, p965)
- [ ] `2432-stocks` (Woking, p966)
- [ ] `2433-norcott` (Woking, p966)
- [ ] `2434-urpeth` (Woking, p966)
- [ ] `2435-griffin` (Woking, p966)
- [ ] `2436-berry` (Woking, p967)
- [ ] `2452-soulsby` (Ashington, p60)

</details>

<details><summary>no position (121)</summary>

- [ ] `0004-hardy-2` (Nottingham Forest, p634)
- [ ] `0086-boyle` (Burnley, p153)
- [ ] `0122-elvey` (Arsenal, p49)
- [ ] `0135-anderson` (Clyde, p173c)
- [ ] `0141-skiller` (Swindon Town, p875)
- [ ] `0146-harbridge` (Charlton, p195)
- [ ] `0192-gibbon` (Dundee, p295)
- [ ] `0242-walker` (Third Lanark, p883)
- [ ] `0246-dickson-2` (Queens Park, p708)
- [ ] `0246-dickson` (Hamilton Acc, p351)
- [ ] `0255-goldie` (Clydebank, p176)
- [ ] `0258-hall-3` (Millwall, p560)
- [ ] `0259-martin` (Hamilton Acc, p350)
- [ ] `0268-thomson` (Clyde, p173b)
- [ ] `0272-kerr` (Hibernian, p404)
- [ ] `0282-cock-2` (Everton, p311a)
- [ ] `0304-smith-2` (Swansea Town, p772)
- [ ] `0389-mcalpine` (Queens Park, p709)
- [ ] `0430-feebury` (Crystal Palace, p252a)
- [ ] `0433-stephenson` (Huddersfield Town, p423)
- [ ] `0465-walker` (Third Lanark, p885)
- [ ] `0538-seddon` (Bolton Wanderers, p98)
- [ ] `0633-bown` (Halifax Town, p411)
- [ ] `0635-pynegar` (Leicester City, p461)
- [ ] `0665-james` (West Ham United, p943)
- [ ] `0748-lyons` (Derby Co, p274)
- [ ] `0802-short` (Watford, p922)
- [ ] `0817-smith` (Norwich City, p618)
- [ ] `0830-hole` (Swansea Town, p774)
- [ ] `0852-walters` (Millwall, p569)
- [ ] `0876-lawrence` (Derby Co, p274)
- [ ] `0960-butcher` (Corinthians, p236)
- [ ] `0964-ashton` (Corinthians, p232)
- [ ] `1149-raeburn` (Raith Rovers, p726)
- [ ] `1174-` (Wimbledon, p958)
- [ ] `1188-dickinson` (Barrow, p71d)
- [ ] `1190-charlton` (Crewe Alex, p247a)
- [ ] `1193-moss` (Crewe Alex, p245)
- [ ] `1221-archer` (Swindon Town, p879)
- [ ] `1245-noble` (Albion Rovers, p31a)
- [ ] `1270-sneddon` (Queens Park, p710)
- [ ] `1278-duff` (St Mirren, p782)
- [ ] `1291-ford` (Alloa, p41a)
- [ ] `1292-young` (Alloa, p41a)
- [ ] `1294-quinn` (Alloa, p41b)
- [ ] `1303-mclean` (Dundee, p299)
- [ ] `1304-nicol` (Dundee, p297)
- [ ] `1319-henderson` (Hearts, p356)
- [ ] `1323-sivewright` (Dulwich Hamlet, p281)
- [ ] `1345-mcclure` (Clyde, p173b)
- [ ] `1359-guilliard` (Dulwich Hamlet, p281)
- [ ] `1367-brooker` (Dulwich Hamlet, p281)
- [ ] `1368-goodliffe` (Dulwich Hamlet, p281)
- [ ] `1371-evans` (Dulwich Hamlet, p281)
- [ ] `1372-young` (Dulwich Hamlet, p281)
- [ ] `1373-davis` (Dulwich Hamlet, p281)
- [ ] `1376-kendrick` (Dulwich Hamlet, p281)
- [ ] `1377-nicol` (Dulwich Hamlet, p281)
- [ ] `1386-bellamy` (Watford, p924)
- [ ] `1399-morgan` (Grimsby Town, p342)
- [ ] `1411-mcdonald` (Queens Park, p712)
- [ ] `1413-calderwood` (Queens Park, p713)
- [ ] `1423-wallace` (Clydebank, p176)
- [ ] `1424-shaw` (Woking, p964)
- [ ] `1439-farrell` (Clyde, p173c)
- [ ] `1451-reid` (Airdrie, p26c)
- [ ] `1452-meikle` (Airdrie, p25)
- [ ] `1524-hunt` (Dulwich Hamlet, p281)
- [ ] `1542-johnstone` (Hamilton Acc, p353)
- [ ] `1549-mcgee` (Portsmouth, p696)
- [ ] `1568-o-gorman` (Wycombe Wanderers, p979)
- [ ] `1587-howard` (Stalybridge Celtic, p841)
- [ ] `1648-harvey` (Kilmarnock, p445)
- [ ] `1654-dickson` (Queens Park, p711)
- [ ] `1655-bell` (Clydebank, p176)
- [ ] `1657-mckechnie` (Partick Thistle, p668)
- [ ] `1663-mclean` (Ayr Utd, p46c)
- [ ] `1663-muir` (Ayr Utd, p46c)
- [ ] `1664-nesbit` (Ayr Utd, p46c)
- [ ] `1674-thomson` (Hamilton Acc, p354)
- [ ] `1765-gillespie` (Aberdare, p36c)
- [ ] `1836-gatland` (Ilford, p438)
- [ ] `1877-three` (Durham, p285)
- [ ] `1883-hall` (Durham, p286)
- [ ] `1977-swan` (Clydebank, p179a)
- [ ] `1981-mcgovern` (Clydebank, p178)
- [ ] `1983-mckendrick` (Clydebank, p178)
- [ ] `1984-grant` (Clydebank, p178)
- [ ] `2015-haywood` (Chelsea, p212)
- [ ] `2032-slader` (Wimbledon, p962)
- [ ] `2033-goodchild` (Wimbledon, p962)
- [ ] `2034-stacey` (Wimbledon, p962)
- [ ] `2057-short` (Rochdale, p761)
- [ ] `2076-edelston` (Fulham, p334)
- [ ] `2109-timmins` (Walsall, p915)
- [ ] `2144-jenkins` (Brighton & Hove, p132)
- [ ] `2171-thomson` (Raith Rovers, p732)
- [ ] `2200-garratt` (Chesterfield, p215)
- [ ] `2213-milne` (Clydebank, p179a)
- [ ] `2318-green` (Corinthians, p236)
- [ ] `2319-bell` (Corinthians, p233)
- [ ] `2320-barker` (Corinthians, p236)
- [ ] `2321-moulsdale` (Corinthians, p236)
- [ ] `2383-halleron` (Dumbarton, p293)
- [ ] `2394-sharp` (Clydebank, p179)
- [ ] `2411-lowson` (Lincoln City, p467)
- [ ] `2417-fenwick` (Lincoln City, p466)
- [ ] `2425-mallett` (Woking, p964)
- [ ] `2426-briggs` (Woking, p964)
- [ ] `2427-gibbs` (Woking, p964)
- [ ] `2428-crane` (Woking, p965)
- [ ] `2429-ledger` (Woking, p965)
- [ ] `2430-thayers` (Woking, p965)
- [ ] `2431-harman` (Woking, p965)
- [ ] `2432-stocks` (Woking, p966)
- [ ] `2433-norcott` (Woking, p966)
- [ ] `2434-urpeth` (Woking, p966)
- [ ] `2435-griffin` (Woking, p966)
- [ ] `2436-berry` (Woking, p967)
- [ ] `2458-hosker` (Accrington Stanley, p16b)
- [ ] `2462-whitworth` (Chesterfield, p218)

</details>

<details><summary>no birth line (86)</summary>

- [ ] `0004-hardy-2` (Nottingham Forest, p634)
- [ ] `0135-anderson` (Clyde, p173c)
- [ ] `0167-spencer` (Brighton & Hove, p132a)
- [ ] `0210-ferrier` (Morton, p507)
- [ ] `0246-dickson-2` (Queens Park, p708)
- [ ] `0246-dickson` (Hamilton Acc, p351)
- [ ] `0254-neish` (Clydebank, p176)
- [ ] `0255-goldie` (Clydebank, p176)
- [ ] `0258-hall-3` (Millwall, p560)
- [ ] `0259-martin` (Hamilton Acc, p350)
- [ ] `0268-thomson` (Clyde, p173b)
- [ ] `0304-smith-2` (Swansea Town, p772)
- [ ] `0388-thom` (Queens Park, p709)
- [ ] `0430-feebury` (Crystal Palace, p252a)
- [ ] `0433-stephenson` (Huddersfield Town, p423)
- [ ] `0695-woodhouse` (Preston North End, p702)
- [ ] `0960-butcher` (Corinthians, p236)
- [ ] `1147-brown` (Raith Rovers, p728)
- [ ] `1174-` (Wimbledon, p958)
- [ ] `1188-dickinson` (Barrow, p71d)
- [ ] `1190-charlton` (Crewe Alex, p247a)
- [ ] `1197-harding` (Crewe Alex, p247a)
- [ ] `1245-noble` (Albion Rovers, p31a)
- [ ] `1278-duff` (St Mirren, p782)
- [ ] `1278-gillies` (St Mirren, p781)
- [ ] `1292-young` (Alloa, p41a)
- [ ] `1294-quinn` (Alloa, p41b)
- [ ] `1319-henderson` (Hearts, p356)
- [ ] `1323-sivewright` (Dulwich Hamlet, p281)
- [ ] `1345-mcclure` (Clyde, p173b)
- [ ] `1359-guilliard` (Dulwich Hamlet, p281)
- [ ] `1367-brooker` (Dulwich Hamlet, p281)
- [ ] `1368-goodliffe` (Dulwich Hamlet, p281)
- [ ] `1371-evans` (Dulwich Hamlet, p281)
- [ ] `1372-young` (Dulwich Hamlet, p281)
- [ ] `1373-davis` (Dulwich Hamlet, p281)
- [ ] `1376-kendrick` (Dulwich Hamlet, p281)
- [ ] `1377-nicol` (Dulwich Hamlet, p281)
- [ ] `1399-morgan` (Grimsby Town, p342)
- [ ] `1413-calderwood` (Queens Park, p713)
- [ ] `1418-campbell` (St Mirren, p783)
- [ ] `1424-shaw` (Woking, p964)
- [ ] `1435-hunter` (Dundee, p301a)
- [ ] `1447-brown` (Clyde, p173b)
- [ ] `1452-meikle` (Airdrie, p25)
- [ ] `1524-hunt` (Dulwich Hamlet, p281)
- [ ] `1549-mcgee` (Portsmouth, p696)
- [ ] `1565-gates` (Wycombe Wanderers, p979)
- [ ] `1567-adams` (Wycombe Wanderers, p979)
- [ ] `1568-o-gorman` (Wycombe Wanderers, p979)
- [ ] `1587-howard` (Stalybridge Celtic, p841)
- [ ] `1653-maiden` (Dundee, p298)
- [ ] `1663-mclean` (Ayr Utd, p46c)
- [ ] `1664-nesbit` (Ayr Utd, p46c)
- [ ] `1798-robertson` (Dumbarton, p289)
- [ ] `1812-ross` (Wimbledon, p960)
- [ ] `1844-winn` (Tranmere Rovers, p901)
- [ ] `1960-bond` (Wimbledon, p960)
- [ ] `1977-swan` (Clydebank, p179a)
- [ ] `1978-fleming` (Clydebank, p177)
- [ ] `1979-mcgovern` (Clydebank, p177)
- [ ] `1984-grant` (Clydebank, p178)
- [ ] `2023-mcdonald` (Queens Park, p713)
- [ ] `2032-slader` (Wimbledon, p962)
- [ ] `2057-short` (Rochdale, p761)
- [ ] `2080-brown` (Raith Rovers, p731)
- [ ] `2136-galbraith` (Clapton Orient, p229)
- [ ] `2171-thomson` (Raith Rovers, p732)
- [ ] `2213-milne` (Clydebank, p179a)
- [ ] `2318-green` (Corinthians, p236)
- [ ] `2320-barker` (Corinthians, p236)
- [ ] `2321-moulsdale` (Corinthians, p236)
- [ ] `2394-sharp` (Clydebank, p179)
- [ ] `2411-lowson` (Lincoln City, p467)
- [ ] `2425-mallett` (Woking, p964)
- [ ] `2426-briggs` (Woking, p964)
- [ ] `2427-gibbs` (Woking, p964)
- [ ] `2428-crane` (Woking, p965)
- [ ] `2429-ledger` (Woking, p965)
- [ ] `2430-thayers` (Woking, p965)
- [ ] `2431-harman` (Woking, p965)
- [ ] `2432-stocks` (Woking, p966)
- [ ] `2433-norcott` (Woking, p966)
- [ ] `2434-urpeth` (Woking, p966)
- [ ] `2435-griffin` (Woking, p966)
- [ ] `2436-berry` (Woking, p967)

</details>
<!-- end generated -->

## International record in the Biography

These cards had no Representative section; their international appearances were paragraphs of the Biography instead (the paragraph numbers counted from the top of the Biography). The lines have been moved into a `## Representative` section, wording unchanged. Where a paragraph ran on into other facts, only the international part moved (`0002-ducat`, `0030-barton`, `0287-harrison`, `0305-fort`, `0412-crosbie`, `1338-archibald`). Found by searching the wording, so other cards may still have the same problem.

- [x] `0002-ducat`: paragraphs 1, 2. "England 1910 to 1920 6 apps 1 goal, First cap v Ireland February 12th 1-1 draw Solitude…"
- [x] `0004-hardy`: paragraphs 1, 3. "England 1907 to 1920 21 apps 0 goals. All whilst with Aston Villa or Liverpool"
- [x] `0010-vizard`: paragraph 1. "Wales 1911-1926, 22 apps 1 goal"
- [x] `0030-barton`: paragraphs 1, 2. "England 1921-1924, 7 apps the first v Belgium a friendly 21st May 1921 2-0 win in Belgium"
- [x] `0038-morris`: paragraph 1. "England, two appearances, no goals, the first v Scotland 5-4 win, Hillsborough Sheffield,…"
- [x] `0039-pennington`: paragraphs 1, 2. "England 1907-1920 twenty five appearances no goals. The first v Wales, 1-1 draw, 18th May…"
- [x] `0041-wedlock`: paragraph 1. "England 26 apps 2 goals first v Ireland 16th February 1907 Home Championship 1-0 win at…"
- [x] `0065-scattergood`: paragraph 1. "England 1 app 0 goals v Wales 17th March 1913 4-3 win Home Championship at Ashton Gate,…"
- [x] `0073-smith`: paragraph 7. "Last appearance December 9th 1931, at Highbury, London, friendly v Spain a 7-1 win, Smith…"
- [x] `0078-smith`: paragraph 1. "England 2 appearance 1921-22, the first v Scotland 9th April 1921 3-0 defeat, Hampden…"
- [x] `0079-bliss`: paragraph 1. "England 1 appearance v Scotland on 9 April 1921 a 3-0 defeat at Hampden Park, Glasgow, in…"
- [x] `0094-jones`: paragraph 1. "England 1 appearance, 10h may 1923 v France, in Paris, a friendly winning 4-1. 1924…"
- [x] `0099-puddefoot-2`: paragraph 1. "England 1925-1926 two appearances the first October 24th 1925 v Ireland 0-0 draw Windsor…"
- [x] `0100-hufton`: paragraphs 1, 2. "England 1923-1929, six appearances the first November 1st 1923 v Belgium, 2-2 draw, a…"
- [x] `0178-morton`: paragraphs 1, 2. "Scotland 1920-1933 35 apps 5 goals (Includes Wartime 4 apps I goal)"
- [x] `0189-thomson`: paragraph 2. "Scotland 1 appearance v Wales 1-1 draw, 26th February, 1920, Ninian Park, Cardiff, Wales."
- [x] `0191-troup-2`: paragraph 2. "1920 to 1926 Scotland 5 appearances"
- [x] `0197-campbell`: paragraph 1. "Scotland 8 full caps 1920-1922, 1 wartime appearance and 1 Scottish XI appearance 1921."
- [x] `0232-taylor-2`: paragraph 1. "England 8 appearances1922-1926 the first 21st October 1922 v Ireland at The Hawthorns…"
- [x] `0287-harrison`: paragraph 1. "England representative team 2 appearances (no details) Honours: Wolverhampton Wanderers…"
- [x] `0288-brooks`: paragraph 1. "England 1919 0ne appearance v Wales 11th October 1919 2-1 defeat Ninian Park Wales. This…"
- [x] `0290-longworth`: paragraph 5. "England: (1920–1923) 5 caps (Ephraim also captained his country, the first Liverpool…"
- [x] `0305-fort`: paragraph 1. "England, one appearance, 21st May 1921, a friendly v Belgium 2-0 win in Brussels Jack…"
- [x] `0331-downs`: paragraph 1. "England, 1 appearance 23rd October 1920 v Ireland, 2-0 win at Roker Park Sunderland in…"
- [x] `0403-seed`: paragraph 1. "England 1921-1925. 5 appearances the first 21st May v Belgium, a friendly, 2-0 win in…"
- [x] `0405-clay`: paragraph 1. "England 1920-1922, four appearances the first v Wales 2-1 defeat Highbury London his…"
- [x] `0412-crosbie`: paragraph 1. "Scotland 1920-1922 two appearances v Wales1920 and England 1922. Victory International v…"
- [x] `0435-chedgzoy`: paragraph 2. "England 8 apps 0 goals 1920-1924 first v Wales 15th March 1920 2-1 defeat home…"
- [x] `0438-walker`: paragraphs 2, 3, 4. "England 1920-1932 18 apps 9 goals."
- [x] `0440-barson`: paragraph 1. "England 1 app v Wales March 15th 1920 2-1 defeat at Highbury London."
- [x] `0454-martin`: paragraph 1. "England two appearance the first 14th February 1914 v Ireland Ayresome Park…"
- [x] `0481-smith`: paragraph 1. "England 1919-1922 two appearances the first, v Ireland 25th October 1919, 1-1 draw at…"
- [x] `0564-williams`: paragraph 7. "First appearance 12th February 1921 v Scotland a 2-1 defeat at Aberdeen and the last on…"
- [x] `0576-turnbull`: paragraph 1. "England 1919, one appearance v Ireland, 25th October 1919, 1-1 draw at Windsor Park,…"
- [x] `0577-mclean-2`: paragraph 1. "Scotland 2 appearances 1912 full squad v England, 1918 wartime International Home Scots v…"
- [x] `0579-mccandless`: paragraph 1. "Ireland 5 apps, first 13th April 1912 v Wales Home Championship a 3-2 defeat at Ninian…"
- [x] `0588-bedford`: paragraph 1. "England 2 apps 1 goal 1923-1924 first appearance, a friendly v Sweden 21st May 1923 4-2…"
- [x] `0597-wainscoat`: paragraph 1. "England, one appearance 13th April 1929 v Scotland, Hampden Park, 1-0 defeat."
- [x] `0642-pease`: paragraph 1. "England 1927 1 appearance, British Home Championship, 12th February 1927, 3-3 draw, v…"
- [x] `0656-moore`: paragraphs 1, 2. "England 1 appearance 2 goals, 24th May 1923, a friendly v Sweden in Stockholme, 3-1 win."
- [x] `0660-tresadern`: paragraph 1. "England 1923, two appearances the first, Home Championship v Scotland 14th April 1923,…"
- [x] `0663-bishop`: paragraph 1. "England 4 appearances 1 goal. The first v 2nd April 1927 v Scotland, Hampden Park,…"
- [x] `0675-moss`: paragraphs 2, 3. "England 1921 to 1924 5 apps 0 goals First app v Ireland 22nd October 1921 1-1 draw…"
- [x] `0676-kirton`: paragraph 5. "England 1 app 1 goal Home Internation fixture v Ireland October 1921 at Windsor Park…"
- [x] `0677-dorrell`: paragraphs 1, 2, 3. "England 1924-1925 4 apps 1 goal"
- [x] `0678-sewell`: paragraph 1. "England one appearance v Wales 3rd March 1924 a 2-1 defeat at Ewood Park, Blackburn, in…"
- [x] `0687-mosscrop`: paragraph 1. "England 2 apps the first 16th March 1914 v Wales 2-0 win Home Championships the last 4th…"
- [x] `0693-mordue`: paragraph 1. "England 1912-1913 first appearance 10th February 1912 v Ireland at Dalymount Park Dublin,…"
- [x] `0712-hibbert`: paragraph 1. "England 1 app v Scotland 2nd April 1910, 2-0 defeat, Home Championship at Hampden Park,…"
- [x] `0718-williams`: paragraph 1. "England 2 appearances first v Ireland 21st October 1922 2-0 win Home International…"
- [x] `0791-stephenson`: paragraphs 1, 2. "England 1928 to 1931 3 apps 2 goals first 17th march 1928 a friendly v France, in Paris,…"
- [x] `0834-alderson`: paragraph 1. "England 1 appearance, a friendly, v France a 4-1 win in Paris, 10th May 1923"
- [x] `0899-read-2`: paragraph 1. "England 1 appearance, 21st may 1921, friendly v Belgium , 2-0 win in Brussels"
- [x] `0899-read`: paragraph 1. "England 1 appearance 21st May 1921, friendly v Belgium 2-0 win in Brussels."
- [x] `0938-jones`: paragraph 1. "Wales 20 apps 6 goals ( Jones is sporting one of his caps in the image)"
- [x] `1082-rutherford`: paragraphs 1, 2. "England 11 apps 3 goals the first, 9th april 1904, v Scotland in Glasgow, Home…"
- [x] `1095-lucas`: paragraph 1. "England 3 appearances the first 22nd October1921 v Ireland 1-1 draw Windsor Park Belfast.…"
- [x] `1114-blackburn`: paragraph 1. "England - One appearance, 17th May 1924, v France, a 3-1 friendley win, in Paris."
- [x] `1115-york`: paragraph 1. "England 1922-1926, 2 appearances both 1–0 defeats to Scotland in April 1922 and April…"
- [x] `1299-thomson`: paragraph 1. "Scotland, one appearance v Wales 1920"
- [x] `1336-meiklejohn`: paragraph 1. "Scotland 1922-1933, 15 appearances, 3 goals. 1921-1932 Scottish League XI 6 appearances,…"
- [x] `1338-archibald`: paragraph 1. "Scotland, 1921 to 1932 8 appearances, 1 goal. 1919-1933 Scottish League XI 12…"
- [x] `1471-bradford`: paragraph 1. "England 1923-1930 first game v Ireland 20th October 1923 2-1 defeat Windsor Park Belfast…"
- [x] `1476-emerson`: paragraph 1. "Ireland 11 apps one goal between 1913 and 1923"
- [x] `1483-healless`: paragraph 1. "England 1924-1928 2 appearances, first v Ireland 22nd October 1924 Home Championship, 3-1…"
- [x] `1489-magee`: paragraph 1. "England 1923-1925 five appearances the first v Wales2-2 draw Ninian Park, Cardiff, 5th…"
- [x] `1502-peacock`: paragraph 1. "England 3 apps first v France, Paris, 9th May 1929, 4-1 win. His last may 15th 1929 Spain…"
- [x] `1504-jennings`: paragraph 1. "Wales : 1914-1928 11 apps 0 goals"
- [x] `1609-godding`: paragraph 1. "Wales, 1923 two appearances. He played his first match on 17 March 1923 against Scotland…"
- [x] `1634-bryant`: paragraph 1. "England 1 appearance 21st May 1923 v France 3-2 win, a friendly played in Paris, France."
- [x] `1635-gibbins`: paragraph 2. "England 2 apps 3 goals first v France a friendly in Paris 17th may 1924 the last v France…"
- [x] `1685-kirkland`: paragraph 1. "Ireland one appearance v Italy 1927."
- [x] `1690-bullock`: paragraph 1. "England 1923 first app v Belgium 19th March 1923 6-1 win a friendly Highbury London, his…"
- [x] `1706-nelis`: paragraph 2. "Northern Ireland, 1 appearance, v England 21st October 1922 at The Hawthorns West…"
- [x] `1715-spence`: paragraph 11. "England : 2 Appearances, the first v Belgium 24th May 1926, a friendley, in Antwerp, a…"
- [x] `1735-elkes`: paragraph 11. "England : 2 appearances no goals the first 4th April 1925 v Scotland, Hampden Park a 2-0…"
- [x] `1749-mort`: paragraph 1. "England 1924-1926 3 apps 0 goals first app 3 march 1924 v Wales Ewood Park Blackburn 2-1…"
- [x] `1932-nuttall`: paragraph 1. "England 3 apps 0 goals, first v Ireland 22nd October 1927 Home Championship a 2-0 win…"
- [x] `2147-ruffell`: paragraph 2. "1926-1929 England, 6 appearances the first 17th April 1926 v Scotland 1-0 defeat Old…"
- [x] `2195-hine`: paragraph 1. "England 6 appearances 1928-1931 the first v Ireland 22nd October 1928, 2-1 win at…"

## Career rows to check (generated)

<!-- generated: career -->
Career tables with biography text in a row (0), or a card header read as a career row. Move the text to the biography, or rewrite the row from the .pub page.

<!-- end generated -->

## Sources to trace (generated)

<!-- generated: sources -->
Footnotes whose source is still `TO TRACE` (0). Find the reference in the Wikipedia article the text came from and replace the source line (see the README).

<!-- end generated -->

## Done during the migration

A record of what was checked and fixed, for reference.

- [x] Card scans: every scan placed by page order (295) or with a weak OCR match (303) was checked by eye against the name printed on the card. Three pages were wrong: p26b and p222 (fixed in the converter) and p26c, where `1451-reid` and `1255-murdoch` were swapped by hand in `content/img/`. Re-running the converter on p26c would swap them back.
- [x] Scans that look wrong but match the book: `1224-nash` and `1226-denyer` (p880, p881) show each other's names; the page notes the names were swapped when the cards were printed.
- [x] Variants: 207 card numbers appear under two or three clubs with the same player (the same photograph with a different club on the front, e.g. 62 Meredith, Manchester City and Manchester United). Each version is its own checklist entry, and the player pages link to each other.
- [x] Career-only entries: about 650 cards have career rows but no biography in the book (e.g. 327 Nicholls, p826).
- [x] Name lines with decorations ("MM & Bar", "DSC & MC"), asterisks and notes ("Personal data and position unavailable", "Known as Vivian") are split into name and name note.
- [x] Card headings written "Card419", "Card 14 24", a bare "2210", ".Card 822", "ard 875", or with a note ("Card 58 but also shown as Card 1486", p82 and p113a) are recognised; the note goes into the card's collector notes.
- [x] Continuation pages joined to the biography they continue: p71c, p262, p301, p323, p478, p523-525, p867, and p662 (its heading wrongly says "Card 199"; it continues `0198-mcmenemy`).
- [x] 73 biographies that start "Born in..." had replaced the card's birth line; re-parsed.
- [x] Nine cross-reference cards had "Please see page 52 for full bio" as their position; they now link to the full biography.
- [x] Career tables: 128 cards had apps or goals in the wrong cells (a typo in "apps" leaving the number on the club, "40 apps 16 apps" leaving the goals in the note, or a second club with mistyped years in the note). Moved into the right cells; 81 rows split out and 8 international caps moved to the representative honours.

## Notes

Free text for anything that does not fit above.
