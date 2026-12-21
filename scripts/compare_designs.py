#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
"""Compare the AI-look score of a design before and after a redesign.

Usage:
  python3 compare_designs.py <before-file-or-folder> <after-file-or-folder> [--md report.md]

Runs anti_slop_check.py on both, then reports score change and which findings were
fixed, which remain, and which are new.
"""
import argparse
import os
import re
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def run(path):
    out = subprocess.run([sys.executable, os.path.join(HERE, "anti_slop_check.py"), path],
                         capture_output=True, text=True).stdout
    score = int(re.search(r"AI-look score: (\d+)", out).group(1))
    rules = Counter(re.findall(r"\[([\w-]+)\]", out))
    contrast = len(re.findall(r" = \d+\.\d+:1", out))
    return score, rules, contrast, out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("before")
    ap.add_argument("after")
    ap.add_argument("--md")
    a = ap.parse_args()

    sb, rb, cb, _ = run(a.before)
    sa, ra, ca, out_after = run(a.after)
    fixed = sorted(set(rb) - set(ra))
    remain = sorted(set(rb) & set(ra))
    new = sorted(set(ra) - set(rb))

    def verdict(s):
        return "distinctive" if s < 30 else "some generic patterns" if s < 60 else "reads as AI-generated"

    L = ["# Before / after design check", "",
         "| | Before | After |", "|---|---|---|",
         f"| AI-look score (lower is better) | {sb} ({verdict(sb)}) | {sa} ({verdict(sa)}) |",
         f"| Pattern types found | {len(rb)} | {len(ra)} |",
         f"| Pattern hits | {sum(rb.values())} | {sum(ra.values())} |",
         f"| Contrast failures | {cb} | {ca} |", "",
         f"**AI-look score {sa - sb:+d} points** " + ("(improved)" if sa < sb else "(no improvement)" if sa == sb else "(worse)"), "",
         "## Fixed", *(f"- {r}" for r in fixed or ["—"]), "",
         "## Still present", *(f"- {r} (×{rb[r]} → ×{ra[r]})" for r in remain or []), *(["—"] if not remain else []), "",
         "## New in after", *(f"- {r}" for r in new or ["—"]), "",
         "## Remaining findings (after)", "```", out_after.strip(), "```"]
    text = "\n".join(L)
    print(text)
    if a.md:
        with open(a.md, "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
