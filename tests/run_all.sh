#!/usr/bin/env bash
# SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
# Runs the whole test suite: scripts + installer, CSS/JS components, the 20 signature interactions, React components (all in Chromium).
cd "$(dirname "$0")/.."
code=0
echo "== Scripts, installer, docs";            bash tests/test_scripts.sh || code=1
echo; echo "== CSS/JS micro-interactions";      python3 tests/test_motion_components.py | tail -1 || code=1
python3 tests/test_motion_components.py >/dev/null 2>&1 || { python3 tests/test_motion_components.py | grep FAIL; code=1; }
echo; echo "== 20 signature interactions";     python3 tests/test_signature_components.py | tail -1
python3 tests/test_signature_components.py >/dev/null 2>&1 || { python3 tests/test_signature_components.py | grep FAIL; code=1; }
echo; echo "== React + Motion components";      python3 tests/test_react_components.py | tail -1
python3 tests/test_react_components.py >/dev/null 2>&1 || { python3 tests/test_react_components.py | grep FAIL; code=1; }
echo; [ $code = 0 ] && echo "ALL TESTS PASSED" || echo "SOME TESTS FAILED"
exit $code
