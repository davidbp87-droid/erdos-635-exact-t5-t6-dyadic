#!/usr/bin/env python3
"""Independent exact verifier for the Erdős #635 t=5,6 dyadic values.

Uses only the definition: a<b is forbidden iff b-a>=t and (b-a)|b.
Checks, in exact rational arithmetic:
  * the construction (all odds plus the listed free set) is admissible
    and has the claimed size M;
  * every listed certificate set is a clique in the forbidden graph;
  * the fractional clique-cover weights cover every vertex >=1 and
    have total < M+1, so no admissible set has size M+1 or more.
Negative controls at the end must be rejected.
"""
import json, itertools, sys
from fractions import Fraction

def forbidden(t, a, b):
    return b - a >= t and b % (b - a) == 0

def check_case(t, N, entry):
    M = entry['M']
    S = sorted(set(range(1, N + 1, 2)) | set(entry['free_set']))
    assert len(S) == M, (t, N, len(S), M)
    for a, b in itertools.combinations(S, 2):
        assert not forbidden(t, a, b), (t, N, a, b)
    cert = entry['certificate']
    cover = [Fraction(0)] * (N + 1)
    total = Fraction(0)
    for clique, ws in cert['cliques']:
        w = Fraction(ws)
        assert w > 0
        for a, b in itertools.combinations(sorted(clique), 2):
            assert forbidden(t, a, b), (t, N, clique)
        total += w
        for v in clique:
            cover[v] += w
    for v, ws in cert['vertex']:
        w = Fraction(ws)
        assert w > 0
        total += w
        cover[v] += w
    assert min(cover[1:]) >= 1, (t, N, min(cover[1:]))
    assert total < M + 1, (t, N, total, M)
    print(f"t={t} N={N} M={M} construction OK, certificate total={float(total):.6f} < {M+1}")
    return True

def main():
    data = json.load(open('data.json'))
    for t_s, cases in sorted(data['values'].items()):
        for N_s, entry in sorted(cases.items(), key=lambda kv: int(kv[0])):
            check_case(int(t_s), int(N_s), entry)
    # Negative controls
    assert forbidden(5, 10, 15)          # difference 5 divides 15
    assert not forbidden(5, 10, 14)
    bad = json.loads(json.dumps(data['values']['5']['127']))
    bad['free_set'] = bad['free_set'] + [10]   # 10 conflicts with 15 (odd, in set)
    try:
        check_case(5, 127, bad); raise SystemExit('negative control 1 not rejected')
    except AssertionError:
        print('negative control 1 rejected')
    bad2 = json.loads(json.dumps(data['values']['5']['127']))
    bad2['certificate']['cliques'] = bad2['certificate']['cliques'][1:]
    bad2['certificate']['vertex'] = []
    try:
        check_case(5, 127, bad2); raise SystemExit('negative control 2 not rejected')
    except AssertionError:
        print('negative control 2 rejected')
    print('ALL CHECKS PASS')

if __name__ == '__main__':
    main()
