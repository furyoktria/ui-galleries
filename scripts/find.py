#!/usr/bin/env python3
"""Search the gallery index.

Examples:
  find.py --source navbar --tag mega-menu --tag saas
  find.py --source footer --tag dark --tag finance --limit 10
  find.py --source cta --tag pricing --tag dark
  find.py --source scrolltide --kind shader
  find.py --source 3dicons --q wallet
  find.py --q "finance" --json
  find.py --source footer --tag dark --sort newest
  find.py --source hero --sample --limit 8

A search with no result prints the reason: a tag that does not exist (with the
nearest real tags), or the tag that removes the last matches.
"""
import argparse, datetime, difflib, json, os, random, re, sys
from collections import Counter

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
SOURCES = {
    "navbar": "navbar-gallery.json",
    "footer": "footer-design.json",
    "cta": "cta-gallery.json",
    "hero": "supahero.json",
    "scrolltide": "scrolltide.json",
    "3dicons": "3dicons.json",
}


def norm(s):
    return re.sub(r"[^a-z0-9]+", "-", str(s).lower()).strip("-")


def tags_of(src, r):
    """Flatten every facet of a record into one tag list."""
    t = []
    for k in ("type", "style", "styles", "types", "industry", "mode", "category",
              "kind", "tier", "tags", "angles"):
        v = r.get(k)
        if isinstance(v, list):
            t += v
        elif v:
            t.append(v)
    return sorted({norm(x) for x in t if x})


def load(sources):
    out = []
    for src in sources:
        path = os.path.join(DATA, SOURCES[src])
        if not os.path.exists(path):
            continue
        for r in json.load(open(path)):
            out.append({"source": src, "name": r.get("name"), "url": r.get("url"),
                        "site_url": r.get("site_url"), "tags": tags_of(src, r),
                        "date_added": iso_date(r.get("date_added"))})
    return out


def iso_date(text):
    """'April 8, 2026' -> '2026-04-08'. None when the gallery gives no date."""
    try:
        return datetime.datetime.strptime(str(text), "%B %d, %Y").date().isoformat()
    except ValueError:
        return None


def near_tags(word, vocab, n=4):
    """Real tags that a person who typed `word` probably meant, best guess first."""
    flat = word.replace("-", "")
    scored = []
    for t in vocab:
        tf = t.replace("-", "")
        score = difflib.SequenceMatcher(None, flat, tf).ratio()
        if len(flat) >= 3 and len(tf) >= 3 and (flat in tf or tf in flat):
            score = max(score, 0.9)          # megamenu / mega-menu, tech / fintech
        elif len(flat) >= 4 and tf[:3] == flat[:3]:
            score = max(score, 0.8)          # fintech / finance
        if score >= 0.7:
            scored.append((-round(score, 1), -vocab[t], t))
    return [t for _, _, t in sorted(scored)[:n]]


def explain_empty(rows, want, anyw):
    """Say why `rows` has no match for the AND tags `want` and the OR tags `anyw`."""
    vocab = Counter(t for r in rows for t in r["tags"])
    hints = []
    for w in want + anyw:
        if w not in vocab:
            near = near_tags(w, vocab)
            hints.append(f"no tag '{w}' in these sources" +
                         (". Nearest: " + ", ".join(f"{t} ({vocab[t]})" for t in near) if near
                          else ". Run with --facets to see the tags"))
    if hints or len(want) < 2:
        return hints
    # Every tag exists, so the combination is the problem. Show what each one costs.
    for w in want:
        rest = [x for x in want if x != w]
        n = sum(1 for r in rows if all(x in r["tags"] for x in rest)
                and (not anyw or any(x in r["tags"] for x in anyw)))
        if n:
            hints.append(f"without '{w}': {n} match(es)")
    return hints or ["each tag exists, but no item has them together. Use fewer tags"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--source", action="append", choices=sorted(SOURCES))
    p.add_argument("--tag", action="append", default=[], help="all tags must match (repeatable)")
    p.add_argument("--any", action="append", default=[], help="at least one of these tags must match")
    p.add_argument("--kind", help="scrolltide kind: template, component, section, ui, shader")
    p.add_argument("--q", help="substring of name, url or tag")
    p.add_argument("--limit", type=int, default=25)
    p.add_argument("--sort", choices=["name", "newest"], default="name",
                   help="newest: by the date the gallery added the item (footer and hero only)")
    p.add_argument("--sample", action="store_true",
                   help="pick --limit items at random, not the first ones in the list")
    p.add_argument("--seed", type=int, help="make --sample repeatable")
    p.add_argument("--json", action="store_true")
    p.add_argument("--facets", action="store_true", help="list tag counts instead of items")
    a = p.parse_args()

    rows = everything = load(a.source or sorted(SOURCES))
    want = [norm(t) for t in a.tag]
    anyw = [norm(t) for t in a.any]
    if a.kind:
        want.append(norm(a.kind))
    rows = [r for r in rows if all(w in r["tags"] for w in want)]
    if anyw:
        rows = [r for r in rows if any(w in r["tags"] for w in anyw)]
    if a.q:
        q = a.q.lower()
        rows = [r for r in rows if q in " ".join([str(r["name"]), str(r["url"]), str(r["site_url"]), *r["tags"]]).lower()]

    hints = explain_empty(everything, want, anyw) if not rows and (want or anyw) else []
    if a.sort == "newest":
        if rows and not any(r["date_added"] for r in rows):
            hints.append("--sort newest has no effect: these sources give no date")
        rows.sort(key=lambda r: r["date_added"] or "", reverse=True)

    if a.facets:
        for h in hints:
            print(f"Hint: {h}")
        c = Counter(t for r in rows for t in r["tags"])
        for t, n in c.most_common(a.limit):
            print(f"{n:5}  {t}")
        return
    total = len(rows)
    if a.sample and total > a.limit:
        picked = set(random.Random(a.seed).sample(range(total), a.limit))
        rows = [r for i, r in enumerate(rows) if i in picked]
    rows = rows[: a.limit]
    if a.json:
        json.dump({"total": total, "hints": hints, "items": rows}, sys.stdout, indent=1, ensure_ascii=False)
        print()
        return
    print(f"{total} match(es), showing {len(rows)}\n")
    for h in hints:
        print(f"Hint: {h}")
    if not rows:
        return
    print("| source | name | live site | gallery page | tags |")
    print("|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['source']} | {r['name']} | {r['site_url'] or '-'} | {r['url']} | {', '.join(r['tags'][:8])} |")


if __name__ == "__main__":
    main()
