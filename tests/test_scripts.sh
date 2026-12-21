#!/usr/bin/env bash
# SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
# Tests every Python tool in scripts/, the installer, and that every file the docs mention exists.
# Run: bash tests/test_scripts.sh      (Playwright needed for visual_qa / screenshots)
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; S="$ROOT/scripts"; F="$ROOT/tests/fixtures"
W="$(mktemp -d)"; cd "$W"
pass=0; fail=0
t() { if out=$(eval "$2" 2>&1); then pass=$((pass+1)); printf 'PASS  %s\n' "$1"; else fail=$((fail+1)); printf 'FAIL  %s\n%s\n' "$1" "$(echo "$out" | tail -5)"; fi; }

for f in "$S"/*.py; do t "compile $(basename "$f")" "python3 -m py_compile '$f'"; done
t "anti_slop: flags AI-look page (score ≥40)"     "python3 '$S/anti_slop_check.py' '$F/bad.html' | grep -E 'AI-look score: ([4-9][0-9]|100)/'"
t "anti_slop: clean page scores <30"              "python3 '$S/anti_slop_check.py' '$F/good.html' | grep -E 'AI-look score: ([0-9]|[12][0-9])/'"
t "anti_slop: Thai hype words detected"           "python3 '$S/anti_slop_check.py' '$F/bad.html' | grep -q hype-copy-th"
t "extract_design: DESIGN.md + JSON + body base"  "python3 '$S/extract_design.py' '$F/good.html' -o d.md --json d.json && grep -q '\"base\"' d.json && grep -q '## Color' d.md"
t "make_tokens: --list"                           "python3 '$S/make_tokens.py' --list | grep -q products"
t "make_tokens: 4 outputs"                        "python3 '$S/make_tokens.py' --product thai --style cultural -o tk && ls tk/tokens.css tk/tailwind.config.js tk/theme.json tk/tokens.json"
t "make_tokens: tailwind config loads in Node"    "node -e \"require('$W/tk/tailwind.config.js')\""
t "make_tokens: theme.json valid"                 "python3 -c \"import json;json.load(open('tk/theme.json'))\""
t "make_tokens: custom colors"                    "python3 '$S/make_tokens.py' --accent '#9E2B25' --bg '#F8F1E4' --text '#2B1A12' -o tk2 && grep -qi 9e2b25 tk2/tokens.css"
t "contrast_matrix: AA/FAIL ratings + HTML"       "python3 '$S/contrast_matrix.py' '#111111' '#FFFFFF' '#CCCCCC' --html c.html > c.txt && grep -q FAIL c.txt && grep -q AAA c.txt && test -s c.html"
t "contrast_matrix: tokens file"                  "python3 '$S/contrast_matrix.py' --tokens tk/tokens.json | grep -q AAA"
t "compare_designs: improvement reported"         "python3 '$S/compare_designs.py' '$F/bad.html' '$F/good.html' --md cmp.md | grep -q 'AI-look score -'"
t "moodboard: index + per-site json"              "python3 '$S/moodboard.py' '$F/bad.html' '$F/good.html' -o mb --no-shots && test -s mb/index.html && test -s mb/01.json"
t "remix_design: new palette, AA text"            "python3 '$S/remix_design.py' mb/02.json -o rx.json && python3 -c \"import json,sys;sys.path.insert(0,'$S');from design_data import contrast;p=json.load(open('rx.json'))['palette'];assert contrast(p['text'],p['bg'])>=7 and contrast(p['accent'],p['bg'])>=4.5\""
t "remix → make_tokens"                           "python3 '$S/make_tokens.py' --from-json rx.json -o tk3 && test -s tk3/tokens.css"
t "learn_from_sites: local list + rebuild"        "printf '%s | saas\n%s | food\n' '$F/good.html' '$F/bad.html' > l.txt && python3 '$S/learn_from_sites.py' l.txt -o L && python3 '$S/learn_from_sites.py' --rebuild -o L && test -s L/learned-patterns.md"
t "learned patterns in repo parse"                "python3 -c \"import json;d=json.load(open('$ROOT/references/learned/learned-patterns.json'));assert d['sites_professional']>100\""
t "motion_lint: library clean (exit 0)"           "python3 '$S/motion_lint.py' '$ROOT/assets/motion'"
t "motion_lint: catches 4 errors (exit 1)"        "! python3 '$S/motion_lint.py' '$F/bad-motion.css' && python3 '$S/motion_lint.py' '$F/bad-motion.css' | grep -q '4 error'"
t "motion_lint: --json"                           "python3 '$S/motion_lint.py' '$F/bad-motion.css' --json | python3 -c 'import json,sys;assert len(json.load(sys.stdin))>=8'"
if python3 -c "import playwright" 2>/dev/null; then
  t "visual_qa: 4 widths + axe report"            "python3 '$S/visual_qa.py' '$F/bad.html' -o qa && ls qa/360.png qa/1920.png && grep -q 'Thai line-height' qa/report.md"
  t "extract_design: screenshots"                 "python3 '$S/extract_design.py' '$F/good.html' -o s.md --screenshot shot.png && test -s shot.png && test -s shot-mobile.png"
fi
t "install.sh: syntax"                            "bash -n '$ROOT/install.sh'"
t "install.sh: global + project + uninstall"      "H=\$(mktemp -d) P=\$(mktemp -d); mkdir -p \$H/.gemini \$H/.cursor; HOME=\$H '$ROOT/install.sh' --project \$P >/dev/null && test -L \$H/.codex/skills/universal-ux-ui-design && test -L \$H/.gemini/config/skills/universal-ux-ui-design && test -f \$P/AGENTS.md && test -f \$P/.cursor/rules/universal-ux-ui-design.mdc && HOME=\$H '$ROOT/install.sh' --uninstall >/dev/null && ! test -e \$H/.codex/skills/universal-ux-ui-design"
t "install.sh: --copy mode"                       "H=\$(mktemp -d); HOME=\$H '$ROOT/install.sh' --copy >/dev/null && test -f \$H/.claude/skills/universal-ux-ui-design/SKILL.md && ! test -L \$H/.claude/skills/universal-ux-ui-design"
t "integrations: markers + cursor frontmatter"    "grep -q 'universal-ux-ui-design:start' '$ROOT/integrations/AGENTS.snippet.md' && head -1 '$ROOT/integrations/cursor-rule.mdc' | grep -q -- '---'"
t "SKILL.md: frontmatter name/description"        "head -4 '$ROOT/SKILL.md' | grep -q '^name: universal-ux-ui-design' && head -4 '$ROOT/SKILL.md' | grep -q '^description: '"
t "docs: every referenced file exists"            "cd '$ROOT' && for f in \$(grep -ohE '(references|scripts|assets|integrations|tests)/[A-Za-z_./-]+\.(md|py|txt|css|js|ts|tsx|html|mdc|sh)' SKILL.md README*.md integrations/* | sort -u); do test -e \"\$f\" || { echo missing \$f; exit 1; }; done"
t "motion.js: parses"                             "node -e \"new Function(require('fs').readFileSync('$ROOT/assets/motion/motion.js','utf8'))\""
rm -rf "$W"
echo; echo "$pass passed, $fail failed"; [ "$fail" = 0 ]
