#!/usr/bin/env python3
"""Pick the rules of the remake book that apply to one scene.

The book (references/NN-*.md) holds almost 300 rules; loading all of it is wasteful.
Describe what happens in the scene, in Russian or English, and get only the
rules that matter, the ready-made English prompt phrases and the check questions.

  python3 scripts/pick_rules.py "a hand strokes a silk pillowcase"
  python3 scripts/pick_rules.py --checks "рука поджигает лоскут шёлка"
  python3 scripts/pick_rules.py --always          # rules that apply to every scene
  python3 scripts/pick_rules.py --chapter 21      # one chapter in full
  python3 scripts/pick_rules.py --list            # chapters

Python 3.9+, standard library only, no network.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent / "references"
SHOW = ("правило", "почему", "плохо", "кадр", "движение", "проверка")
ENDING = r"(?:s|es|ed|d|ing|er|y|ies|ping|ning|ting)?(?![a-z])"


def load() -> list[dict]:
    chapters = []
    for path in sorted(BOOK.glob("[0-9][0-9]-*.md")):
        text = path.read_text(encoding="utf-8")
        head = re.search(r"^# (\d+)\. (.+)$", text, re.M)
        if not head:
            sys.exit(f"{path.name}: no chapter heading '# N. Title'")
        rules = []
        for block in re.split(r"(?m)^(?=### )", text)[1:]:
            lines = block.strip().splitlines()
            num, title = lines[0][4:].split(" ", 1)
            rule = {"id": num, "title": title}
            for line in lines[1:]:
                m = re.match(r"- ([а-яё]+): (.+)", line.strip())
                if m:
                    rule[m[1]] = m[2].strip()
            rules.append(rule)
        chapters.append({"n": int(head[1]), "title": head[2], "file": path.name, "rules": rules})
    if not chapters:
        sys.exit(f"no chapters in {BOOK}")
    return chapters


def has(words: str, text: str) -> bool:
    """Any trigger word in the text. Russian: from the start of a word (trailing space = whole word). English: whole word with endings."""
    for word in words.split("|"):
        whole, word = word.endswith(" "), word.strip().lower()
        if not word:
            continue
        if re.search(r"[a-z]", word):
            pattern = r"(?<![a-z])" + re.escape(word) + ENDING
        else:
            pattern = r"(?<![а-яёa-z])" + re.escape(word) + (r"(?![а-яё])" if whole else "")
        if re.search(pattern, text):
            return True
    return False


def show(rule: dict, checks: bool) -> None:
    if checks:
        if rule.get("проверка"):
            print(f"[{rule['id']}] {rule['проверка']}")
        return
    print(f"\n[{rule['id']}] {rule['title']}")
    for key in SHOW:
        if rule.get(key):
            print(f"  {key}: {rule[key]}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scene", nargs="?", default="", help="what happens in the scene, Russian or English")
    ap.add_argument("--always", action="store_true", help="rules that apply to every scene")
    ap.add_argument("--chapter", type=int, help="one chapter in full")
    ap.add_argument("--list", action="store_true", help="list chapters")
    ap.add_argument("--checks", action="store_true", help="print only the check questions")
    a = ap.parse_args()
    book = load()
    if a.list:
        for c in book:
            print(f"{c['n']:>2}  {c['title']}  ({len(c['rules'])} rules, {c['file']})")
        return 0
    if a.chapter is not None:
        picked = [r for c in book if c["n"] == a.chapter for r in c["rules"]]
    elif a.scene or a.always:
        low = f" {a.scene.lower()} "
        picked = [r for c in book for r in c["rules"]
                  if (a.scene and r.get("слова") and has(r["слова"], low) and (not r.get("нужно") or has(r["нужно"], low)))
                  or (a.always and r.get("всегда") == "да")]
    else:
        ap.error("give a scene, --always, --chapter N or --list")
    if not picked:
        print("No rules matched. Describe the action and the material more concretely, or open a chapter: --list", file=sys.stderr)
        return 1
    for r in picked:
        show(r, a.checks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
