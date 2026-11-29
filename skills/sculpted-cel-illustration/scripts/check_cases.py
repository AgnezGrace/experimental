#!/usr/bin/env python3
"""Validate evaluation fixtures, not agent behavior."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
cases = json.loads((root/'evals/cases.json').read_text(encoding='utf-8'))
assert isinstance(cases,list) and cases
assert len({c['id'] for c in cases}) == len(cases)
for case in cases:
    assert set(case) == {'id','prompt','activate','checks'}, case
    assert isinstance(case['activate'],bool)
    assert isinstance(case['prompt'],str) and case['prompt'].strip()
    assert isinstance(case['checks'],list) and all(isinstance(s,str) and s.strip() for s in case['checks'])
    assert case['checks']
positive = sum(c['activate'] for c in cases)
assert 0 < positive < len(cases)
print(f'PASS: {len(cases)} valid fixtures ({positive} positive, {len(cases)-positive} negative); activation not measured')
