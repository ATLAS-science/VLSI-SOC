# VLSI-SoC (IFIP VLSI) Authors Atlas

**Open the atlas: https://atlas-science.github.io/VLSI-SOC/**

A map of the people of **VLSI-SoC, the IFIP/IEEE International Conference on Very Large Scale Integration**:
the conference of IFIP Working Group 10.5 on the design of chips ("VLSI": very large scale integration, many
millions of transistors on one chip) and of whole systems on one chip ("SoC").

- Every circle is a person who wrote a paper at VLSI-SoC.
- A line joins two people who wrote a paper together. A thicker line means more joint papers.
- People linked by a chain of co-authors (a co-author of a co-author, and so on) form a *group*.
  The colours show the largest groups.

Click a circle to see the person's VLSI-SoC papers and co-authors.
Type a name or a word of a title in the search box.

## One conference, two names

The conference began in 1981 in Edinburgh as **"VLSI"** (VLSI 81), held every two years: VLSI 83 Trondheim,
VLSI 85 Tokyo, VLSI 87 Vancouver, VLSI 89 Munich, VLSI 91 Edinburgh, VLSI 93 Grenoble, VLSI 95 Chiba,
VLSI 97 Gramado, VLSI 99 Lisbon. From 2001 (Montpellier) it is called **VLSI-SoC**, and from 2005 (Perth) it is
held every year. The count runs on through the change of name: VLSI 99 was the 10th, VLSI-SoC 2003 the 12th,
VLSI-SoC 2012 the 20th and VLSI-SoC 2026 the 34th. So the atlas shows it as one conference; the old name is
written next to the place in the list of meetings.

## What is inside

The atlas has the papers of VLSI 91, 93, 97 and 99 and of every VLSI-SoC from 2001 to 2026.
The exact numbers of the current build are in [`data/stats.json`](data/stats.json).

- **Two books a year.** Every year has the proceedings of the conference itself (IEEE from 2006), and from 2003
  also a later Springer book (IFIP AICT) of *revised and extended* versions of the best papers. Such a paper
  is the same work as a paper of the proceedings, by the same people, so it is **shown once**: it is left out
  when a paper of the proceedings of that year has at least half of its authors or nearly the same title.
  For 2005 and 2008 the proceedings are in no bibliographic database, so there the papers of the Springer
  book are the papers of the year.
- **PhD Forum**: from 2013 the IEEE proceedings also print the two-page abstracts of the PhD Forum, the poster
  session of young researchers. They are counted as **posters**, apart from the full papers.
- **Talks**: the keynotes, invited talks, tutorials and panels printed in the proceedings are shown with a
  label and counted apart from the papers.
- **Programmes**: for 2007, 2009, 2011, 2013-2015 and 2017-2026 (not 2025) the conference programme gives the
  sessions, the session chairs, the keynotes, tutorials, special-session talks and panels. A paper of the
  proceedings is put in its session; a paper presented in a poster session or the PhD (or Student) Forum
  is counted as a **poster**. Talks of the programme that are not in the proceedings are added as talks.
  For 2012 and 2016 only the keynotes (and the 2012 tutorial and panel) are known.

## Where the data come from

- **Papers and authors**: from **dblp**, the computer science bibliography: https://dblp.org/db/conf/vlsi/
  and, for VLSI 99 and VLSI-SoC 2001, https://dblp.org/db/conf/ifip10-5/ (the books of IFIP WG 10.5);
  read from the dblp XML dump (https://dblp.org/xml/). `tools/import_dblp.py` turns this into one text file
  per year in [`data/programs/`](data/programs/). Two other meetings that dblp keeps under the same name are
  left out: "VLSI Engineering" (Tokyo 1984) and the CSREA conference "VLSI '03" (Las Vegas).
- **Completeness check**: every year was compared once with Crossref (https://www.crossref.org/), the records
  of the IEEE and Springer books. dblp lists every paper of these books except: all of **VLSI 97** (Gramado,
  Chapman & Hall) and the IEEE proceedings of **VLSI-SoC 2009**, and three single papers (2013, 2015, 2024).
  These 97 papers were added from Crossref. An author there is joined to a dblp person when exactly one
  VLSI-SoC author of the years around it, or exactly one dblp person, has a fitting name; the others are
  shown by name. The other differences are front matter.
- **VLSI 95** (Chiba) was printed in one IEEE book together with ASP-DAC 95 and CHDL 95
  (https://ieeexplore.ieee.org/xpl/conhome/3478/proceeding), and its records do not say which paper belongs
  to which conference. The list of VLSI 95 best paper candidates in the front matter (p. xxii) names papers of
  the VLSI 95 sessions on pages 699-791, and the pages before 697 hold the papers of the ASP-DAC 95 and CHDL 95
  lists, so the VLSI 95 part is pages 697-856: 25 papers, added from Crossref. dblp does not list them.
  Most authors are printed with initials only; an author is joined to a dblp person when a dblp record of the
  same years has the same author together with a co-author of this paper. 9 are shown by name.
- **Programmes**: the conference web sites and their copies on the Internet Archive
  (https://web.archive.org/), the EasyChair programmes of 2017 and 2023, and the site of 2026
  (https://vlsi-soc.com/2026/program.html). The source of each year is written at the top of its file in
  [`data/programs/`](data/programs/); the programme itself is kept in [`data/programme/`](data/programme/)
  and put in by `tools/add_programme.py`.
- **Dates and places**: the dblp and Crossref records of the proceedings; for 1981-1997 the history of the
  conference by Ricardo Reis in the VLSI-SoC 2017 book (https://doi.org/10.1007/978-3-030-15663-3_12).
  They are in [`data/workshops.yaml`](data/workshops.yaml).

## How a person is found

dblp gives every author an id of their own and keeps people with the same name apart
("Gang Li 0001", "Gang Li 0015"). The atlas follows dblp exactly: one dblp person is one circle,
and the circle links to the person's dblp page. If dblp is wrong (one person split in two, or two
people joined), the fix is a line in [`data/people.yaml`](data/people.yaml). Even better, tell dblp,
so that every user of dblp gets the fix.

## Not in yet

- VLSI 81, 83, 85, 87 and 89: their books (Academic Press, North-Holland) are in no bibliographic database.
- The proceedings of 2005 and 2008 (only the later Springer books are listed). No Springer book of 2022 was found.
- The programmes (sessions, session chairs, keynotes) of 1981-2006, 2008, 2010 and 2025, the sessions of 2012
  and 2016, and the titles of a few keynotes (2007, 2023).
- Affiliations.

## One of several conference atlases

This atlas is built with the same tools and the same data format as the other conference atlases
(for example the [IWLS Authors Atlas](https://github.com/ATLAS-science/IWLS_ATLAS)). Every build also writes
[`docs/exchange.json`](docs/exchange.json) in the shared format described in
[`CONFERENCE-ATLAS.md`](CONFERENCE-ATLAS.md), so that a combined atlas can follow one person
across conferences.

## Files

| File | What it is |
|---|---|
| `data/atlas.yaml` | settings of this atlas: name, links, texts of the page |
| `data/programs/vlsisoc<year>.txt` | the papers of one conference ([format](data/programs/README.md)) |
| `data/workshops.yaml` | number, year, dates and place of every VLSI and VLSI-SoC |
| `data/people.yaml` | fixes to dblp, and the dblp id of every person |
| `data/authors.csv` | one line per person: name, papers, co-authors, group |
| `data/papers.csv` | one line per paper |
| `data/layout.json` | positions of the circles (kept between builds) |
| `docs/index.html`, `docs/atlas.js` | the web page (served by GitHub Pages) |
| `docs/exchange.json` | all data in the shared format of the conference atlases |
| `tools/` | the scripts below |

## Building it again

```
pip install -r requirements.txt
python3 tools/import_dblp.py --dblp dblp-vlsi.tsv --extra extra-vlsi.tsv
                                       # the papers (see the top of the script for the input files)
python3 tools/check_atlas.py           # are the data files correct?
python3 tools/build_atlas.py           # build docs/atlas.js, docs/exchange.json, data/*.csv, data/stats.json
python3 tools/build_atlas.py --layout  # the same, with new positions for everyone
```

The page uses [vis-network](https://visjs.github.io/vis-network/) for the drawing.

## Visit counter

The page counts visits with [GoatCounter](https://www.goatcounter.com/). It sets no cookies and
stores no personal data: only the page, the site a visitor came from, the country, the browser
and the screen size.
To tell people from robots, it also notes, once per visit, what the visitor looks like: a person (moved about the page,
stayed for a minute, opened an author's card), a robot (its browser names a device that cannot exist) or no movement at
all. It never notes which author, nor what was typed.
