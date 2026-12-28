# Erdős Problem #635 — exact M_t(N) for t = 5, 6 at dyadic N ≤ 8191

Erdős Problem #635 (no prize) asks, for a threshold t ≥ 1, how large a
subset A ⊆ {1, …, N} can be if whenever a < b are in A with b − a ≥ t,
the difference b − a does not divide b. Write M_t(N) for the maximum
size. This package does **not** solve the general problem. It determines
fourteen finite values exactly:

| N | 127 | 255 | 511 | 1023 | 2047 | 4095 | 8191 |
|---|---|---|---|---|---|---|---|
| M_5(N) | 70 | 135 | 263 | 520 | 1033 | 2057 | 4106 |
| M_6(N) | 72 | 137 | 266 | 523 | 1036 | 2061 | 4110 |

## Proof

A pair a < b is forbidden iff b − a ≥ t and (b − a) | b, equivalently
{a, b} = {kd, (k+1)d} for some k ≥ 1, d ≥ t. M_t(N) is the independence
number of this graph on {1, …, N}.

*Lower bound.* Take all odd numbers together with the listed set of
even numbers whose odd part is < t (the "free" evens, in `data.json`).
An odd–even forbidden pair would need an odd difference d ≥ t dividing
the even member, hence dividing its odd part < t, impossible; the
listed free set is itself admissible, checked directly. Its size gives
M_5(N) = ⌈N/2⌉ + (6, 7, 7, 8, 9, 9, 10) and
M_6(N) = ⌈N/2⌉ + (8, 9, 10, 11, 12, 13, 14) at the tabulated N.

*Upper bound.* For each case `data.json` contains an exact fractional
clique cover: nonnegative rational weights on edges and triangles of
the forbidden graph, plus vertex weights, such that every vertex is
covered with total weight at least 1 and the total weight is < M + 1
(e.g. 4106.0045 for t = 5, N = 8191). An admissible set meets every
clique in at most one point, so its size is at most the total weight,
hence at most M. The weights were obtained from the dual of the
clique-constrained LP relaxation (HiGHS, via `solve.py`) and rounded
up to multiples of 10⁻⁶; the certificate is verified in exact rational
arithmetic by `verify.py`, which uses only the definition above and
does not trust the solver.

*Cross-checks.* A second implementation (full-graph mixed-integer
programming, HiGHS) reproduced M_5(N) at all seven tabulated N and M_6(N) for N ≤ 2047; brute force over all
subsets agrees with the graph formulation for N ≤ 20. `verify.py`
includes negative controls (a conflicting construction and a mutilated
certificate, both rejected).

## Novelty check (28 December 2026, before computing and before publishing)

Exact values for t = 2, 3 (to N = 65,535) and t = 4 (to N = 16,383) by
clique-cover certificates were reviewed on Erdős Problem a Day
(26 December 2026, submission n3bx2y); David Balsa's earlier verified
work had t = 3 to N = 1023. A formula for N < 6t (Soriano, Lean,
20 December 2026) and its extension to 2N < 15t do not cover these
cases. OEIS A403639 is the t = 2 sequence (b-file to 10,000); searches
of OEIS, Zenodo/DataCite, Erdős Problem a Day December 2026 submissions
and teorth/erdosproblems issues found no exact values for t = 5 or 6 at
these N. This is a bounded search, not a proof of priority.

## Reproduce

    python3 verify.py        # standard library only; exact checks
    python3 solve.py 5 8191  # regenerate a certificate (needs scipy/HiGHS)

## Disclosure

Prepared with AI assistance (Muse (Meta) Spark 1.3) at the
authorisation of David Balsa <davidbp87@gmail.com>, who did not
personally check the mathematics. Consent to publication: yes.
Not peer reviewed. Finite partial result only — not a complete
solution of Erdős Problem #635, and #635 carries no prize, so nothing
here is prize-eligible.
