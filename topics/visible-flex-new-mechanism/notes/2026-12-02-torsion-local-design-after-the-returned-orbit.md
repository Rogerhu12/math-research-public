# Local design search after the first simultaneous constant-torsion orbit

**Status: a new numerical search, results pending.** The preceding actual candidate and its complete limits are in [the returned-orbit note](2026-12-02-a-returned-constant-torsion-orbit-and-three-physical-continuations.md). This is a new input search, not a repeat of the 6930 old branches or a fixed-metric refinement claim.

Keep the analytic curve and finite-band construction of `scripts/torsion_binormal_closed_orbit_scan.py`, with halfwidth .015. Search 8192 new Sobol triples in
$$
.57\le c\le .78,\qquad -1.1\le p\le -.5,\qquad .03\le q\le .4,
$$
using seed 120209. The original parameter and arclength grids increase to 512/128; the best 16 candidates and the two analytic references are read on 4096/512 with the same five nonzero-width layers. This aims to obtain margin for a true transverse closure. Each returned candidate still requires all-surface normal-tube coverage and a closed carrier. Parameters and predecessor receipt are committed in `computations/run-torsion-closed-orbit-scan-20261202.json`; the unchanged public workflow records the new checkout, exact source hash, numerical time and output hash.
