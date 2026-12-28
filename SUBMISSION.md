# Submission — Erdős Problem #635 (finite partial result)

Signed: David Balsa <davidbp87@gmail.com>. Consent to publication: yes.

Erdős #635 asks how large A ⊆ {1, …, N} can be if no difference
b − a ≥ t between elements of A divides b; M_t(N) is the maximum size.
This is a finite partial result, not a solution of #635, and #635 has
no prize, so nothing here is prize-eligible.

Exact values at dyadic N, with exact rational fractional-clique-cover
certificates for the upper bounds and explicit constructions
(all odds plus listed free evens) for the lower bounds:

| N | 127 | 255 | 511 | 1023 | 2047 | 4095 | 8191 |
|---|---|---|---|---|---|---|---|
| M_5(N) | 70 | 135 | 263 | 520 | 1033 | 2057 | 4106 |
| M_6(N) | 72 | 137 | 266 | 523 | 1036 | 2061 | 4110 |

Prior exact ranges found (28 December 2026 searches of OEIS
A403639 and its b-file/Links, Zenodo/DataCite, Erdős Problem a Day
December 2026 submissions, teorth/erdosproblems): t = 2, 3 to
N = 65,535 and t = 4 to N = 16,383 (EPAD n3bx2y, reviewed
26 December 2026); a formula for N < 6t and extension to 2N < 15t,
which do not cover these cases. No exact t = 5 or t = 6 values at
these N were found; that is a bounded search, not a priority proof.

Verification: `python3 verify.py` (standard library only) checks every
construction and certificate from the definition in exact rational
arithmetic, with negative controls; a second implementation
(full-graph MIP) reproduced M_5 at all seven N and M_6 for N ≤ 2047;
brute force agrees for N ≤ 20.

Disclosure: prepared with AI assistance (Muse (Meta) Spark 1.3).
David Balsa authorised the work and submission and did not personally
check the mathematics. Not peer reviewed.
