"""Write the programme files of the VLSI-SoC atlas from dblp (and the papers dblp lacks, from Crossref).

VLSI-SoC (the IFIP/IEEE International Conference on Very Large Scale Integration) began in 1981 as
"VLSI", the conference of IFIP Working Group 10.5, held every two years (VLSI 81 in Edinburgh ... VLSI 99
in Lisbon). From 2001 it is called VLSI-SoC ("VLSI of Systems on Chip"), and from 2005 it is held every
year. The numbering runs on: VLSI 99 = 10th, VLSI-SoC 2001 = 11th, 2003 = 12th, 2012 = 20th.

The papers are not copied by hand: they come from dblp, which lists every paper with its authors and
gives every author a *dblp person id* ("pid"). Two people with the same name have different pids
(dblp prints them "Gang Li 0015", "Gang Li 0001"), so the pid tells people apart better than the name.

Every year has (up to) two books:
  - the proceedings of the conference itself (IEEE from 2006; TU Darmstadt in 2003; Kluwer and
    Chapman & Hall for the IFIP books of 1997-2001; North-Holland for 1991 and 1993);
  - from 2003 a second book, published one or two years later by Springer (IFIP AICT): "revised and
    extended" versions of the best papers of that year.
A paper of the second book is the same work as a paper of the first one, by the same people, so it is
shown once: it is left out when a paper of the first book of that year has at least half of its authors
(by dblp id) or nearly the same title. The others are kept. For 2005 and 2008 the first book is in no
bibliographic database, so the papers of the Springer book are the papers of that year.

Input files (made once from open sources; they are not kept in this repository):
  dblp tsv   one line per dblp record, TAB-separated: year, dblp key, dblp type, title, authors, pages,
             doi, crossref (the dblp key of the book). Authors are "Name#pid" joined by ";".
             Made from the dblp XML dump (https://dblp.org/xml/): conf/vlsi/ (https://dblp.org/db/conf/vlsi/)
             and, for 1999 and 2001, conf/ifip10-5/ (https://dblp.org/db/conf/ifip10-5/).
  extra tsv  rows like the dblp tsv for papers that dblp lacks (key "doi:<doi>"), from Crossref:
             VLSI 97 (Gramado) and the IEEE proceedings of VLSI-SoC 2009, and three single papers;
             VLSI 95 (Chiba): pages 697-856 of the joint book of ASP-DAC 95, CHDL 95 and VLSI 95 (25 papers).
             An author may have no dblp id ("Name#"): such a person is written by name only.

Run:  python3 tools/import_dblp.py --dblp dblp-vlsi.tsv --extra extra-vlsi.tsv
It writes data/programs/vlsisoc<year>.txt and the dblp ids of all people at the end of data/people.yaml
(after the line "# dblp ids, written by tools/import_dblp.py").

How a person is written in a programme file: "Gang Li {Gang Li Dblpgcxccffyfb}".
The page shows the name as dblp prints it, without the number ("Gang Li").
The part in braces is the person's id: the name plus the dblp pid written in letters
(digits 0-9 -> a-j, "/" -> x, "-" -> y). So every dblp person is exactly one circle.

Kinds: keynotes, invited talks, tutorials and panels printed in the proceedings are marked as such.
From 2013 the IEEE proceedings also print the two-page abstracts of the PhD Forum (the young researchers'
poster session); they are written under "@session PhD Forum" and so counted as posters.
"""
import argparse
import collections
import difflib
import html
import pathlib
import re

from atlas_lib import DATA, PROGRAMS, config, name_key, title_key

MARK = "# dblp ids, written by tools/import_dblp.py (do not edit by hand below this line)"
CONF = config()["id"]
SHORT = config()["short"]
SUFFIX = re.compile(r"\s+\d{4}$")          # dblp homonym number: "Gang Li 0015"
# dblp keys that are other meetings: "VLSI Engineering" (Tokyo 1984) and the CSREA "VLSI '03" (Las Vegas)
NOT_VLSISOC = {"conf/vlsi/1984", "conf/vlsi/2003"}
# conf/ifip10-5 has other IFIP WG 10.5 books too; only these two are VLSI conferences
FROM_IFIP = {"conf/ifip10-5/1999": "conf/vlsi/1999", "conf/ifip10-5/2001": "conf/vlsi/2001"}
# the Springer (IFIP) books of revised and extended papers
POST = re.compile(r"^conf/vlsi/(\d{4})socs$|^conf/vlsi/(2005|2009)soc$")
FRONT = re.compile(r"^(foreword|preface|erratum\b|correction to\b|front matter|vlsi-soc: an enduring tradition)", re.I)
KEYNOTE = re.compile(r"^keynotes?(\s*\d+)?\s*[:-]\s*|\(keynote[^)]*\)", re.I)
INVITED = re.compile(r"\(invited[^)]*\)|^invited (talk|paper)s?:\s*", re.I)
TUTORIAL = re.compile(r"^(embedded )?tutorials?\b[^:]*:\s*((embedded )?tutorial \d+:\s*)?", re.I)
PANEL = re.compile(r"^panel\b[^:]*:\s*|^introduction to panel discussion\s*", re.I)
PHD = re.compile(r"^ph\.?d\.? forum:\s*", re.I)
PHD_FROM = 2013          # from 2013 the PhD Forum abstracts (2 pages) are printed in the IEEE proceedings


def code(pid):
    out = []
    for c in pid.lower():
        if c.isdigit():
            out.append("abcdefghij"[int(c)])
        elif c.isalpha():
            out.append(c)
        elif c == "/":
            out.append("x")
        else:
            out.append("y")
    return "Dblp" + "".join(out)


def clean_title(t):
    t = html.unescape(t).strip().replace("|", "/")
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\s+", " ", t)
    if t.endswith(".") and not t.endswith(".."):
        t = t[:-1]
    if t and t[:1] in "@#":
        t = "​" + t     # a title may not start like a command or a comment
    return t


def span(pages):
    m = re.match(r"(?:[A-Za-z]*)(\d+)(?:\s*-\s*[A-Za-z]*(\d+))?$", (pages or "").strip())
    if not m:
        return 99
    a, b = int(m.group(1)), int(m.group(2) or m.group(1))
    return b - a + 1


def first_page(pages):
    m = re.match(r"\d+", pages or "")
    return int(m.group()) if m else 10 ** 6


def read_tsv(path):
    return [l.split("\t") for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def kind_of(title, pages, year, post):
    """(kind prefix, title without its label, PhD Forum?)"""
    for rx, kind in ((KEYNOTE, "@keynote "), (TUTORIAL, "@talk "), (PANEL, "@panel "), (INVITED, "@invited ")):
        if rx.search(title):
            return kind, rx.sub("", title).strip(" -:") or title, False
    if PHD.search(title):
        return "", PHD.sub("", title), True
    if not post and year >= PHD_FROM and span(pages) <= 2:
        return "", title, True
    return "", title, False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dblp", required=True)
    ap.add_argument("--extra", nargs="*", default=[])
    args = ap.parse_args()
    lines = []
    for f in read_tsv(args.dblp) + [f + [""] * (8 - len(f)) for x in args.extra for f in read_tsv(x)]:
        book = FROM_IFIP.get(f[7], f[7])
        if book in NOT_VLSISOC or not book.startswith("conf/vlsi/"):
            continue
        lines.append(f[:7] + [book])
    # one id per dblp person, even when papers print the name in two ways: the most used spelling
    spellings = collections.defaultdict(collections.Counter)
    for f in lines:
        for a in html.unescape(f[4]).split(";"):
            if a:
                name, _, pid = a.rpartition("#")
                if pid:
                    spellings[pid][SUFFIX.sub("", name).strip()] += 1
    main_name = {pid: sorted(c.items(), key=lambda x: (-x[1], x[0]))[0][0] for pid, c in spellings.items()}
    pid_of = {}

    def person(a):
        name, _, pid = a.rpartition("#")
        shown = SUFFIX.sub("", name).strip()
        if not pid:
            return shown
        full = f"{main_name[pid]} {code(pid)}"
        pid_of[name_key(full)] = pid
        return f"{shown} {{{full}}}"

    def pids(f):
        return {a.rpartition("#")[2] or a.rpartition("#")[0] for a in html.unescape(f[4]).split(";") if a}

    by_year = collections.defaultdict(lambda: {"main": [], "post": []})
    for f in lines:
        m = re.match(r"conf/vlsi/(\d{4})", f[7])
        year = int(m.group(1))
        by_year[year]["post" if POST.match(f[7]) else "main"].append(f)
    for year in sorted(by_year):
        main_recs, post_recs = by_year[year]["main"], by_year[year]["post"]
        head = [f"# {SHORT} {year}"]
        crossref = sum(1 for f in main_recs + post_recs if f[1].startswith("doi:"))
        books = sorted({f[7] for f in main_recs + post_recs})
        src = " and ".join(f"https://dblp.org/db/conf/{'ifip10-5' if year in (1999, 2001) else 'vlsi'}/ ({b})"
                           for b in books if any(not f[1].startswith('doi:') for f in main_recs + post_recs if f[7] == b))
        if src:
            head += [f"# source: {src}",
                     "#   (dblp XML dump https://dblp.org/xml/ of 2026-12-04, read 2026-12-15)"]
        if crossref and year == 1995:
            head += [f"# source: Crossref (https://api.crossref.org/), read 2026-12-15: {crossref} papers that dblp does not list",
                     "#   Most names are printed with initials only. A person is joined to a dblp person when a dblp record of",
                     "#   1989-2002 has that name together with a co-author of the paper; the others are written by name only."]
        elif crossref:
            head += [f"# source: Crossref (https://api.crossref.org/), read 2026-12-15: {crossref} papers that dblp does not list",
                     "#   A person is joined to a dblp person when exactly one VLSI-SoC author of the years around it, or",
                     "#   exactly one dblp person, has a fitting name; the others are written by name only."]
        if year == 1995:
            head += ["# The IEEE book of 1995 holds three conferences held together in Chiba: ASP-DAC 95, CHDL 95 and VLSI 95.",
                     "#   Its records do not say which paper belongs to which conference. The VLSI 95 part is pages 697-856:",
                     "#   the list of VLSI 95 best paper candidates (p. xxii, https://doi.org/10.1109/ASPDAC.1995.486192) names",
                     "#   papers of its sessions V-2 to V-7 on pages 699-791, and the pages before 697 hold the papers of the",
                     "#   ASP-DAC 95 and CHDL 95 candidate lists. Only these 25 papers are shown here."]
        if year == 1995:
            head.append("# The papers of VLSI 95, in the order of their first pages.")
        elif main_recs:
            head.append("# All papers of the proceedings, in the order of their first pages.")
        else:
            head.append("# GAP: the proceedings of the conference itself are in no bibliographic database; the papers here are"
                        " those of the Springer book of revised and extended papers of this year.")
        if post_recs and main_recs:
            head.append("# The Springer book of revised and extended papers of this year: a paper of it is left out when it is"
                        " the same work as a paper of the proceedings (at least half of its authors, or nearly the same title).")
        head.append("# GAP: no sessions or session chairs (the proceedings list the papers only).")
        body, left, seen, phd = [], [], set(), []
        recs = main_recs if main_recs else post_recs
        if main_recs:
            for f in post_recs:
                P = pids(f)
                same = [g for g in main_recs if len(P & pids(g)) * 2 >= max(1, len(P))
                        or difflib.SequenceMatcher(None, title_key(f[3]), title_key(g[3])).ratio() >= 0.85]
                if FRONT.search(clean_title(f[3])):
                    continue
                if same:
                    left.append(f"# extended version in the Springer book, shown once: {clean_title(f[3])}")
                else:
                    recs = recs + [f]
        for f in sorted(recs, key=lambda f: (POST.match(f[7]) is not None and bool(main_recs), first_page(f[5]), f[1])):
            year_, key, typ, title, authors, pages = f[:6]
            title = clean_title(title)
            if typ == "Editorship":
                continue
            people = [person(a) for a in html.unescape(authors).split(";") if a]
            if FRONT.search(title):
                left.append(f"# front matter, not a paper: {title}")
                continue
            if not people:
                left.append(f"# no authors, left out: {title}")
                continue
            tk = title_key(title)
            if tk in seen:
                left.append(f"# listed twice, kept once: {title}")
                continue
            seen.add(tk)
            kind, title, is_phd = kind_of(title, pages, year, POST.match(f[7]) is not None)
            line = f"{kind}{title} | {'; '.join(people)}"
            (phd if is_phd else body).append(line)
        if phd:
            body += ["@session PhD Forum |"] + phd
        (PROGRAMS / f"{CONF}{year}.txt").write_text("\n".join(head + left + body) + "\n", encoding="utf-8")
        print(f"{CONF}{year}.txt: {len(body) - (1 if phd else 0)} items ({len(phd)} PhD Forum), {len(left)} left out")
    # dblp ids of every person in every programme file
    path = DATA / "people.yaml"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    head = text.split(MARK)[0].rstrip() + "\n\n"
    old = {}
    for m in re.finditer(r"- \{id: (name:[a-z0-9-]+), dblp: \"([^\"]+)\"\}", text.split(MARK)[1] if MARK in text else ""):
        old[m.group(1)] = m.group(2)
    old.update(pid_of)
    used = set()
    for p in PROGRAMS.glob(f"{CONF}*.txt"):
        for m in re.finditer(r"\{([^}]+)\}", p.read_text(encoding="utf-8")):
            used.add(name_key(m.group(1)))
    body = [f"  - {{id: {k}, dblp: \"{old[k]}\"}}" for k in sorted(used) if k in old]
    if "info:" not in head:
        head += "info:\n"
    path.write_text(head + MARK + "\n" + "\n".join(body) + "\n", encoding="utf-8")
    print(f"people.yaml: {len(body)} dblp ids")


if __name__ == "__main__":
    main()
