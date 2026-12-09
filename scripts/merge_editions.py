#!/usr/bin/env python3
"""Merge every unmerged AI-Tech-Radar edition branch into the current branch.

Why this exists
---------------
Each `claude/clever-hypatia-*` branch adds one daily edition (its own
ai-radar/<date>/ folder) AND prepends an entry to the same shared files
(feed.xml, index.html cards, cards_meta.json, tags.json, ledger ...). Every
branch was cut from an older point, so a plain `git merge` conflicts on those
shared files every time.

What it does
------------
For each branch, oldest edition first, it runs a real `git merge --no-ff`
(so the branch counts as merged afterwards). When git reports conflicts it
resolves the known shared files *entry by entry* instead of picking a side:

  ai-radar/feed.xml            union of <item>s by <guid>, newest first
  ai-radar/index.html          union of edition cards by date, newest first
  ai-radar/cards_meta.json     union of per-edition lines by date
  ai-radar/tags.json           union of "editions" by date
  ai-radar/ledger/index.html   union of ENTRIES by (logged, source); latest dates
  ai-radar/archive/index.html  generated block kept, rest 3-way merged
  ai-radar/ask/index.json      kept as-is (regenerated at the end)
  ai-radar/<date>/*            older edition pages: take the newer branch's copy

Anything it does not recognise aborts THAT branch's merge (left untouched,
listed at the end) and carries on with the next one.

When all merges are done it re-runs the repo's own generators
(card_meta, edition_hero, feed_explore, archive_mindmap, build_ask_index) so the
derived blocks (search index, mind maps, subtitles) match the merged content,
then makes one "Regenerate" commit if anything changed.

It never pushes. Review with `git log --oneline` / `git diff origin/main`, then
push yourself.

Usage (from anywhere inside the repo, on the branch you want to merge INTO):
    python3 scripts/merge_editions.py --dry-run    # show the plan only
    python3 scripts/merge_editions.py              # do it

Re-runnable: already-merged branches are skipped. To undo everything:
    git reset --hard origin/main
"""
import argparse, email.utils, json, os, re, subprocess, sys, tempfile
from datetime import datetime

ROOT = subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], text=True).strip()
os.chdir(ROOT)

DATE = r"\d{4}-\d{2}-\d{2}"
EDITION_PATH_RE = re.compile(r"^ai-radar/(%s)/" % DATE)


class Unresolved(Exception):
    pass


# --------------------------------------------------------------------- git --
def git(*args, check=True):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if check and r.returncode != 0:
        raise RuntimeError("git %s failed:\n%s%s" % (" ".join(args), r.stdout, r.stderr))
    return r


def show(ref, path):
    r = git("show", "%s:%s" % (ref, path), check=False)
    return r.stdout if r.returncode == 0 else ""


def merge3(base, ours, theirs, what):
    """Line-based 3-way merge via `git merge-file`; raises if it conflicts."""
    with tempfile.TemporaryDirectory() as d:
        paths = []
        for name, text in (("ours", ours), ("base", base), ("theirs", theirs)):
            p = os.path.join(d, name)
            with open(p, "w", encoding="utf-8") as f:
                f.write(text)
            paths.append(p)
        r = subprocess.run(["git", "merge-file", "-p", *paths],
                           capture_output=True, text=True)
    if r.returncode != 0:
        raise Unresolved("%s: non-generated parts also conflict" % what)
    return r.stdout


def newer(base_item, ours_item, theirs_item):
    """Entry-level rule: the incoming branch wins only for things it changed/added."""
    return theirs_item != base_item


# ------------------------------------------------------------- feed.xml -----
ITEM_RE = re.compile(r"[ \t]*<item>.*?</item>\n", re.S)
GUID_RE = re.compile(r"<guid[^>]*>(.*?)</guid>")
PUB_RE = re.compile(r"<pubDate>(.*?)</pubDate>")
LBD_RE = re.compile(r"<lastBuildDate>(.*?)</lastBuildDate>")


def feed_items(text):
    return {GUID_RE.search(m.group(0)).group(1): m.group(0)
            for m in ITEM_RE.finditer(text)}


def feed_skeleton(text):
    first = [True]

    def sub(m):
        if first[0]:
            first[0] = False
            return "@@ITEMS@@\n"
        return ""
    sk = ITEM_RE.sub(sub, text)
    return LBD_RE.sub("<lastBuildDate>@@LBD@@</lastBuildDate>", sk)


def pub_ts(item):
    return email.utils.parsedate_to_datetime(PUB_RE.search(item).group(1))


def resolve_feed(base, ours, theirs):
    if "@@ITEMS@@" in ours + theirs:
        raise Unresolved("feed.xml contains marker text")
    sk = merge3(feed_skeleton(base), feed_skeleton(ours), feed_skeleton(theirs), "feed.xml")
    if "@@ITEMS@@" not in sk:
        raise Unresolved("feed.xml: lost the item anchor")
    b, o, t = feed_items(base), feed_items(ours), feed_items(theirs)
    items = dict(o)
    for g, it in t.items():
        if g not in o or newer(b.get(g), o[g], it):
            items[g] = it
    ordered = sorted(items.values(), key=pub_ts, reverse=True)
    lbd = max(LBD_RE.search(ours).group(1), LBD_RE.search(theirs).group(1),
              key=lambda s: email.utils.parsedate_to_datetime(s))
    return sk.replace("@@ITEMS@@\n", "".join(ordered)).replace("@@LBD@@", lbd)


# ----------------------------------------------- block / card html pages ----
CARD_RE = re.compile(
    r'^[ \t]*<a href="(%s)/index\.html" class="item .*?</a>\n' % DATE, re.S | re.M)
EXPLORE_RE = re.compile(r"<!-- EXPLORE:START.*?<!-- EXPLORE:END -->", re.S)
MINDMAP_RE = re.compile(r"<!-- MINDMAP:START.*?<!-- MINDMAP:END -->", re.S)


def split_page(text, block_re, with_cards):
    block = block_re.search(text)
    if not block:
        raise Unresolved("generated block markers not found")
    sk = text[:block.start()] + "@@BLOCK@@" + text[block.end():]
    cards = {}
    if with_cards:
        first = [True]

        def sub(m):
            cards[m.group(1)] = m.group(0)
            if first[0]:
                first[0] = False
                return "@@CARDS@@\n"
            return ""
        sk = CARD_RE.sub(sub, sk)
        if not cards:
            raise Unresolved("no edition cards found")
    return sk, block.group(0), cards


def resolve_page(base, ours, theirs, block_re, with_cards, what):
    base, _ = mark_analytics(base)
    ours, oa = mark_analytics(ours)
    theirs, ta = mark_analytics(theirs)
    bsk, _, bc = split_page(base, block_re, with_cards)
    osk, oblock, oc = split_page(ours, block_re, with_cards)
    tsk, _, tc = split_page(theirs, block_re, with_cards)
    sk = merge3(bsk, osk, tsk, what)
    if with_cards:
        cards = dict(oc)
        for d, c in tc.items():
            if d not in oc or newer(bc.get(d), oc[d], c):
                cards[d] = c
        body = "".join(cards[d] for d in sorted(cards, reverse=True))
        sk = sk.replace("@@CARDS@@\n", body)
    return unmark_analytics(sk.replace("@@BLOCK@@", oblock), ta, oa)  # block regenerated at the end


# ------------------------------------------------------ cards_meta.json -----
def dump_cards_meta(obj):
    """The file's house style: one line per edition card (some branches pretty-print it)."""
    j = lambda v: json.dumps(v, ensure_ascii=False)
    out = ["{"]
    for k, v in obj.items():
        if k == "cards":
            continue
        out.append("  %s: %s," % (j(k), j(v)))
    out.append('  "cards": {')
    keys = sorted(obj.get("cards", {}), reverse=True)
    for i, d in enumerate(keys):
        body = ", ".join("%s: %s" % (j(k), j(v)) for k, v in obj["cards"][d].items())
        out.append('    "%s": { %s }%s' % (d, body, "," if i < len(keys) - 1 else ""))
    out += ["  }", "}"]
    return "\n".join(out) + "\n"


def resolve_cards_meta(base, ours, theirs):
    b, o, t = (json.loads(x) for x in (base, ours, theirs))
    res = dict(o)
    for k in t:
        if k != "cards" and t[k] != b.get(k):
            res[k] = t[k]
    cards = dict(o.get("cards", {}))
    bc = b.get("cards", {})
    for d, v in t.get("cards", {}).items():
        if d not in cards or newer(bc.get(d), cards[d], v):
            cards[d] = v
    res["cards"] = cards
    return dump_cards_meta(res)


# ----------------------------------------------------- archive month list ---
SECTION_RE = re.compile(r'^  <section class="month">\n.*?^  </section>\n', re.S | re.M)
ROW_RE = re.compile(r'^      <li class="row">\n.*?^      </li>\n', re.S | re.M)
ROW_DATE_RE = re.compile(r'href="\.\./(%s)/index\.html"' % DATE)
MHEAD_RE = re.compile(r'(<div class="mhead"><h2>)(.*?) <span class="ct">\d+ editions?</span>(</h2>.*?</div>\n)', re.S)


def parse_section(sec):
    rows = {}
    for m in ROW_RE.finditer(sec):
        rows[ROW_DATE_RE.search(m.group(0)).group(1)] = m.group(0)
    h = MHEAD_RE.search(sec)
    if not h or not rows:
        raise Unresolved("archive: unparseable month section")
    first = ROW_RE.search(sec)
    last = list(ROW_RE.finditer(sec))[-1]
    return {"month": h.group(2), "rows": rows, "head": sec[:first.start()],
            "tail": sec[last.end():]}


def split_months(text):
    secs, first = {}, [True]

    def sub(m):
        p = parse_section(m.group(0))
        secs[p["month"]] = p
        if first[0]:
            first[0] = False
            return "@@MONTHS@@\n"
        return ""
    sk = SECTION_RE.sub(sub, text)
    if not secs:
        raise Unresolved("archive: no month sections found")
    return sk, secs


def build_section(p, rows):
    n = len(rows)
    head = MHEAD_RE.sub(lambda m: '%s%s <span class="ct">%d edition%s</span>%s' % (
        m.group(1), m.group(2), n, "" if n == 1 else "s", m.group(3)), p["head"], count=1)
    return head + "".join(rows[d] for d in sorted(rows, reverse=True)) + p["tail"]


def resolve_archive(base, ours, theirs):
    base, _ = mark_analytics(base)
    ours, oa = mark_analytics(ours)
    theirs, ta = mark_analytics(theirs)
    bsk, bm = split_months(strip_block(base, MINDMAP_RE)[0])
    osk, om = split_months(strip_block(ours, MINDMAP_RE)[0])
    tsk, tm = split_months(strip_block(theirs, MINDMAP_RE)[0])
    sk = merge3(bsk, osk, tsk, "archive/index.html")
    months = {k: dict(v) for k, v in om.items()}
    for k, tp in tm.items():
        bp = bm.get(k)
        if k not in months:
            months[k] = dict(tp, rows=dict(tp["rows"]))
            continue
        mp = months[k]
        rows = dict(mp["rows"])
        for d, r in tp["rows"].items():
            if d not in rows or newer(bp["rows"].get(d) if bp else None, rows[d], r):
                rows[d] = r
        if bp is None or tp["head"] != bp["head"]:   # wrap-up link etc. changed upstream
            mp["head"], mp["tail"] = tp["head"], tp["tail"]
        mp["rows"] = rows
    order = sorted(months, key=lambda m: datetime.strptime(m, "%B %Y"), reverse=True)
    body = "".join(build_section(months[k], months[k]["rows"]) for k in order)
    out = sk.replace("@@MONTHS@@\n", body)
    # put ours' generated mind-map block back where it was
    return unmark_analytics(restore_block(out, ours, MINDMAP_RE), ta, oa)


def strip_block(text, block_re):
    m = block_re.search(text)
    if not m:
        raise Unresolved("generated block markers not found")
    return text[:m.start()] + "@@BLOCK@@" + text[m.end():], m.group(0)


def restore_block(stripped, source_text, block_re):
    return stripped.replace("@@BLOCK@@", block_re.search(source_text).group(0))


# ------------------------------------------------- analytics snippet --------
ANALYTICS_RE = re.compile(r"<!-- analytics: GoatCounter.*?</script>\n", re.S)


def mark_analytics(text):
    """Swap the GoatCounter snippet for a fixed marker (its comment text differs per branch)."""
    m = ANALYTICS_RE.search(text)
    return (ANALYTICS_RE.sub("@@ANALYTICS@@\n", text, count=1), m.group(0) if m else None)


def unmark_analytics(text, *candidates):
    block = next((c for c in candidates if c), None)   # first non-empty: newest branch first
    return text.replace("@@ANALYTICS@@\n", block or "")


# ------------------------------------------------------------ tags.json -----
def resolve_tags(base, ours, theirs):
    b, o, t = (json.loads(x) for x in (base, ours, theirs))
    res = dict(o)
    for k in t:
        if k != "editions" and t[k] != b.get(k):
            res[k] = t[k]
    be = {e["date"]: e for e in b.get("editions", [])}
    oe = {e["date"]: e for e in o.get("editions", [])}
    for e in t.get("editions", []):
        d = e["date"]
        if d not in oe or newer(be.get(d), oe[d], e):
            oe[d] = e
    res["editions"] = [oe[d] for d in sorted(oe, reverse=True)]
    # same formatting as the file on main (verified round-trip, no trailing newline)
    return json.dumps(res, indent=2, ensure_ascii=False)


# -------------------------------------------------------------- ledger ------
ENTRIES_RE = re.compile(r"(var ENTRIES = \[\n)(.*?)(\n\];)", re.S)
ENTRY_SPLIT_RE = re.compile(r'(?m)^(?=  \{ logged:)')
ENTRY_KEY_RE = re.compile(r'logged:"([^"]+)",\s*source:"([^"]*)"')
TOUCHED_RE = re.compile(r"Last touched (\d{1,2} [A-Za-z]+ \d{4})")
TODAY_RE = re.compile(r"var TODAY = new Date\('(%s)T00:00:00Z'\);" % DATE)


def split_ledger(text):
    m = ENTRIES_RE.search(text)
    if not m:
        raise Unresolved("ledger: ENTRIES array not found")
    entries = {}
    order = []
    for chunk in ENTRY_SPLIT_RE.split(m.group(2)):
        if not chunk.strip():
            continue
        k = ENTRY_KEY_RE.search(chunk)
        if not k:
            raise Unresolved("ledger: unparseable entry")
        key = (k.group(1), k.group(2))
        entries[key] = chunk.rstrip("\n") + "\n"
        order.append(key)
    sk = text[:m.start()] + m.group(1) + "@@ENTRIES@@" + m.group(3) + text[m.end():]
    touched = TOUCHED_RE.search(text)
    today = TODAY_RE.search(text)
    if not (touched and today):
        raise Unresolved("ledger: date markers not found")
    sk = TOUCHED_RE.sub("Last touched @@TOUCHED@@", sk)
    sk = TODAY_RE.sub("var TODAY = new Date('@@TODAY@@T00:00:00Z');", sk)
    return sk, entries, order, touched.group(1), today.group(1)


def resolve_ledger(base, ours, theirs):
    base, _ = mark_analytics(base)
    ours, oa = mark_analytics(ours)
    theirs, ta = mark_analytics(theirs)
    bsk, be, _, _, _ = split_ledger(base)
    osk, oe, oorder, otouched, otoday = split_ledger(ours)
    tsk, te, _, ttouched, ttoday = split_ledger(theirs)
    sk = merge3(bsk, osk, tsk, "ledger/index.html")
    entries, order = dict(oe), list(oorder)
    for key, chunk in te.items():
        if key not in oe:
            # insert before the first existing entry that is older (list is newest-first)
            pos = next((i for i, k in enumerate(order) if k[0] < key[0]), len(order))
            order.insert(pos, key)
            entries[key] = chunk
        elif newer(be.get(key), oe[key], chunk):
            entries[key] = chunk
    parse = lambda s: datetime.strptime(s, "%d %B %Y")
    touched = max(otouched, ttouched, key=parse)
    today = max(otoday, ttoday)
    body = "".join(entries[k] for k in order).rstrip("\n")
    out = (sk.replace("@@ENTRIES@@", body)
             .replace("@@TOUCHED@@", touched).replace("@@TODAY@@", today))
    return unmark_analytics(out, ta, oa)


# ------------------------------------------------------- dispatcher ---------
def resolve(path, base, ours, theirs):
    if path == "ai-radar/feed.xml":
        return resolve_feed(base, ours, theirs)
    if path == "ai-radar/index.html":
        return resolve_page(base, ours, theirs, EXPLORE_RE, True, path)
    if path == "ai-radar/archive/index.html":
        return resolve_archive(base, ours, theirs)
    if path == "ai-radar/cards_meta.json":
        return resolve_cards_meta(base, ours, theirs)
    if path == "ai-radar/tags.json":
        return resolve_tags(base, ours, theirs)
    if path == "ai-radar/ledger/index.html":
        return resolve_ledger(base, ours, theirs)
    if path == "ai-radar/ask/index.json":
        return ours                       # rebuilt by build_ask_index.py at the end
    if EDITION_PATH_RE.match(path):
        return theirs                     # re-touched older edition page: newer branch wins
    raise Unresolved("no rule for %s" % path)


# ------------------------------------------------------------- driver -------
def unmerged_branches(prefix):
    out = git("branch", "-r", "--no-merged", "HEAD").stdout.split()
    return [b for b in out if "->" not in b and b.startswith("origin/" + prefix)]


def new_edition_dates(branch):
    names = git("diff", "--name-only", "--diff-filter=A", "HEAD...%s" % branch).stdout.split("\n")
    return sorted({m.group(1) for n in names for m in [EDITION_PATH_RE.match(n)] if m})


def merge_branch(branch, dates):
    base_ref = git("merge-base", "HEAD", branch).stdout.strip()
    msg = "Merge %s (edition %s)" % (branch, ", ".join(dates))
    r = git("merge", "--no-ff", "--no-commit", branch, check=False)
    if r.returncode == 0:
        git("commit", "-q", "-m", msg)
        return "clean"
    conflicted = git("diff", "--name-only", "--diff-filter=U").stdout.split()
    if not conflicted:
        git("merge", "--abort", check=False)
        raise Unresolved("merge failed: %s" % (r.stdout + r.stderr).strip()[:300])
    try:
        for path in conflicted:
            res = resolve(path, show(base_ref, path), show("HEAD", path), show(branch, path))
            with open(path, "w", encoding="utf-8") as f:
                f.write(res)
            git("add", "--", path)
        git("commit", "-q", "-m", msg)
    except Exception:
        git("merge", "--abort", check=False)
        raise
    return "resolved %d shared file(s)" % len(conflicted)


GENERATORS = ["card_meta", "edition_hero", "feed_explore", "archive_mindmap", "build_ask_index"]


def regenerate():
    for g in GENERATORS:
        r = subprocess.run([sys.executable, "scripts/%s.py" % g], capture_output=True, text=True)
        print("  %-16s %s" % (g, "ok" if r.returncode == 0 else "FAILED\n" + r.stderr[-400:]))
    if git("status", "--porcelain", "--untracked-files=no").stdout.strip():
        git("add", "-A", "ai-radar")
        git("commit", "-q", "-m",
            "Regenerate derived files (cards, hero subtitles, explore, mind maps, ask index) after merging edition branches")
        print("  committed regenerated files")
    else:
        print("  nothing to regenerate")


def verify(merged):
    """Report anything a merged branch carried (card, feed item, tags/meta entry) that the result lost."""
    text = lambda p: open(p, encoding="utf-8").read()
    cards = {m.group(1) for m in CARD_RE.finditer(text("ai-radar/index.html"))}
    feed = set(re.findall(r"ai-radar-(%s)</guid>" % DATE, text("ai-radar/feed.xml")))
    tags = {e["date"] for e in json.loads(text("ai-radar/tags.json"))["editions"]}
    meta = set(json.loads(text("ai-radar/cards_meta.json"))["cards"])
    problems, n = [], 0
    for b, dates in merged:
        b_cards = {m.group(1) for m in CARD_RE.finditer(show(b, "ai-radar/index.html"))}
        b_feed = set(re.findall(r"ai-radar-(%s)</guid>" % DATE, show(b, "ai-radar/feed.xml")))
        try:
            b_tags = {e["date"] for e in json.loads(show(b, "ai-radar/tags.json"))["editions"]}
            b_meta = set(json.loads(show(b, "ai-radar/cards_meta.json"))["cards"])
        except ValueError:
            b_tags = b_meta = set()
        for d in dates:
            n += 1
            for name, theirs, ours in (("landing card", b_cards, cards), ("feed item", b_feed, feed),
                                       ("tags.json entry", b_tags, tags), ("cards_meta.json entry", b_meta, meta)):
                if d in theirs and d not in ours:
                    problems.append("%s lost for %s (from %s)" % (name, d, b))
    return n, problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="show the plan, change nothing")
    ap.add_argument("--prefix", default="claude/clever-hypatia-", help="branch name prefix to merge")
    ap.add_argument("--no-regenerate", action="store_true", help="skip the generator scripts")
    args = ap.parse_args()

    if git("status", "--porcelain", "--untracked-files=no").stdout.strip():
        sys.exit("Working tree not clean - commit or stash first.")
    if not git("config", "user.email", check=False).stdout.strip():
        sys.exit("No git identity. Run:\n  git config user.name 'Your Name'\n  git config user.email you@example.com")
    git("fetch", "--prune", "-q")

    plan, skipped = [], []
    for b in unmerged_branches(args.prefix):
        dates = new_edition_dates(b)
        (plan if dates else skipped).append((b, dates))
    plan.sort(key=lambda x: x[1][0])

    cur = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    print("Merging into %s: %d edition branch(es)" % (cur, len(plan)))
    for b, why in skipped:
        print("  SKIP %s  (adds no new edition folder - e.g. an older version of a shared page)" % b)
    if args.dry_run:
        for b, dates in plan:
            print("  would merge %-45s %s" % (b, ", ".join(dates)))
        return

    ok, failed = 0, []
    for i, (b, dates) in enumerate(plan, 1):
        try:
            how = merge_branch(b, dates)
            ok += 1
            print("  [%d/%d] %-45s %s  -> %s" % (i, len(plan), b, ",".join(dates), how))
        except Exception as e:
            failed.append((b, dates, str(e)))
            print("  [%d/%d] %-45s %s  -> FAILED, left unmerged: %s" % (i, len(plan), b, ",".join(dates), e))

    if ok and not args.no_regenerate:
        print("Regenerating derived files:")
        regenerate()

    failed_names = {f[0] for f in failed}
    n, problems = verify([(b, ds) for b, ds in plan if b not in failed_names])
    print("\nDone: %d merged, %d failed, %d skipped. %d new edition folders checked on %s." % (
        ok, len(failed), len(skipped), n, cur))
    for p in problems:
        print("  CHECK: " + p)
    for b, dates, e in failed:
        print("  UNMERGED: %s (%s): %s" % (b, ",".join(dates), e))
    print("\nNothing was pushed. Review, then `git push` yourself.")
    print("To undo all of this:  git reset --hard origin/%s" % cur)


if __name__ == "__main__":
    main()
