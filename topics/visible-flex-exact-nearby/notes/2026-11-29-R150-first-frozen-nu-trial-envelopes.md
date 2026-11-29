# R150. First whole ordinary-angle envelopes of the already fixed NP septic

This is a first execution entry for new physical-component supremum and product bounds of the *already fixed* strict-parameter trial. No new numerical bound is asserted at publication. The original NP true-solution error remains a separate input; the trial is never renamed the true parameter solution.

## Immutable original object and new target

The original NP run is `45893562391/1`. Its frozen trial consists of four complete binary64 endpoint-derivative arrays, each of shape `[740,193]`; every binary64 entry is an exact dyadic chosen coefficient. The untouched PA restoration code verifies all four complete byte/SHA receipts and the original deterministic recipe. It evaluates zero old residual, old signed pairing or old norm targets and selects no new proposal. The original 7721 rows, forty original compressed parts, five native candidate shards and their index are read in full; the selected implicit parameter is never replaced by a numerical root.

The parent full manifest is `2026-11-27-strict-nu-phase-complete-inputs.json`, SHA256 `bb9b080191f018f9b615d89a78bcd7e00e5e728c5df02a90c505dc7376542100`. Fourteen current original objects and forty-six historical objects are admitted at their original commit, byte count, blob and SHA. Only the NP carrier subset is consumed. The historical commit is already public repository history; no alternate archive or substituted carrier is used.

The mesh is the ordered union of the multiples of `1/4096` in `[0,9/50]` and the bump endpoint `1/20`. There are 740 nodes and 739 complete adjacent intervals. Both `[0,1/20]` and `[1/20,9/50]` are kept, with their own integral totals. The seven new interval bounds are ordinary raw `u`, complete `v`, their angular derivatives, their Euclidean pair norms and the independent mean. All are in the original moving angle phi, with orthonormal sine/cosine modes `sqrt(2) sin(4j phi)` and `sqrt(2) cos(4j phi)`. No change to the separate physical angle theta or its Sobolev norm is implicit.

## Exact polynomial bound

Let an interval be `[a,b]`, `h=b-a`, and `p` the actual vector-valued degree-seven Hermite polynomial determined by the four radial jets at each end. Write its eight Bernstein control vectors as `B_0,...,B_7`. For `0<=i<=3`,

\[
 B_i=\sum_{j=0}^i {i\choose j}\frac{h^j(7-j)!}{7!}p^{(j)}(a),\qquad
 B_{7-i}=\sum_{j=0}^i {i\choose j}\frac{(-h)^j(7-j)!}{7!}p^{(j)}(b).
\]

These are exact rational identities. Endpoint dyadic denominators and the rational mesh are combined in integers before any upper rounding. The nonnegative Bernstein basis sums to one, so each convex vector norm throughout the entire interval is bounded by the maximum over the eight controls. Applying the original Fourier derivative weights `4j` gives the angular derivative envelopes. The scalar mean is included in `v` and has zero angular derivative.

The rational `14142135623730951/10^16` is checked to have square greater than two. Each nonnegative upper is rounded upward to denominator `2^76`; pair norms use integer square roots rounded upward. From the resulting full-interval pair bounds `B,D`, the consumer also bounds `B^2`, `BD`, `B^2D`, `D^2` and `B^3` with the same directed integer convention. Their radial integrals use the exact interval length. Hence all twelve columns, their suprema, both subinterval integrals and the complete integral are rigorous for this one actual frozen septic. No point sampling or midpoint-only coefficient estimate is used.

The eight monomials through degree seven were checked against both endpoint formulas before launch. No original scientific target was run locally. These identities check the new constructor; the whole actual values are only accepted after CI's full input and array admission.

## Execution and complete output

The first push entry is `.github/workflows/visible-exact-r150-nonlinear-nu-trial-envelopes.yml`; Python `3.12.14`, NumPy `2.3.5` and python-flint `0.9.0` match the original carrier runtime. The scalar consumer SHA256 is `70f8569bc38eb9ef02a203aa9f29f17dc73b22a39965d79d7086c01f6bb7b406`; owner SHA256 is `897d7d347dc9e4c9a449b79e946df5c0bff734d0f703eb5e48a848f0460e5938`.

All 739 full interval rows, their complete SHA, the summary and its SHA, full original array receipts and the complete execution-log SHA are printed to the Actions log. Neither results nor carriers are committed, uploaded as artifacts or placed in Releases. The event source and root/topic rule blobs are checked after the initial pull, every 1800 seconds and at completion; changed rules or changed frozen inputs stop the owner after printing the rule differences. A background watcher covers carrier restoration. Already emitted complete interval rows must be preserved if any later failure occurs; automatic repeat attempts are excluded.

The intended downstream use is a genuine finite-parameter estimate on the exact negative solution while the outer core is fixed. It still has to combine these trial bounds with the true equation's residual and parameter response, and then solve the actual waist, exterior and full matching conditions. A positive point derivative alone does not supply a finite parameter root or a closed family.
