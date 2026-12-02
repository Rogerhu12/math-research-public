# Four angular-mean discovery steps with curvature contact rows

**Finite numerical evidence.** Begin with 0da45f4c, the second accepted physical field from [the 707d free-mean solve](2026-12-02-2f975-structure-707d-two-free-angular-steps.md). Each position stays in the original six-chart co-rotating R435 family, with the original four material marks on the exact static collars. The active target is each candidate’s own angular mean. This is discovery; no fixed-metric convergence is asserted.

The 24 lowest independent physical angular channels move at all 257 radial controls (6,168 variables) while all higher channels of the 91-mode parent retain their literal coefficients. All three previous layouts are retained verbatim. A fourth independent $(731,123)$ radial/sector-angle layout adds its own exact-mean observations and geometry pricing. The two fit layouts are $(256,61),(293,75)$; the third is $(521,91)$. Each contains angular endpoints in addition to its uniformly spaced sector midpoints, and each contains chart extremities and the outer equator. The run accepts a position only if all four fresh relative Gram peaks fall and all four sampled curvature, support, radius, offset and size checks succeed.

For a simple curvature extremum at a fixed material site, take the normalized generalized eigenvector $w$ of $IIw=\kappa Iw$. The derivative is $w^T(\delta II-\kappa\delta I)w$. The normal derivative is obtained by differentiating its two exact orthogonality constraints. The largest site in each 32-row patch supplies one contact candidate per grid; the 48 largest above 2.52 give the actual rows after pruning. Project the Gauss–Newton direction against their linear inequalities in the positive definite normal-equation metric. The limit 2.700 is the algorithmic sampling guard on this branch. A zero-right-hand-side penalty on the **step’s** two mean variations reduces further drift of the meridian scale. Actual candidate means remain free.

| Step | Fraction | Fit 1 ppm | Fit 2 ppm | Third ppm | Fourth ppm | Maximum sampled absolute curvature |
|---|---:|---:|---:|---:|---:|---:|
| 0 | — | 34.26562973 | 34.35067274 | 34.73375566 | 34.71233333 | 2.6994611958 |
| 1 | 0.15 | 30.80911507 | 31.54882146 | 31.57402973 | 31.59585138 | 2.6981266624 |
| 2 | 0.1 | 29.12455842 | 29.96004448 | 29.77904660 | 29.90079138 | 2.6996515687 |
| 3 | 0.4 | 24.18694470 | 24.20317060 | 24.10735747 | 24.34271606 | 2.6993909133 |
| 4 | 0.65 | 20.57068318 | 23.62709076 | 23.69152800 | 23.61626188 | 2.6991368024 |

| Step | Coefficient SHA-256 | NPZ SHA-256 | Exact material triangle lower bound |
|---|---|---|---|
| 1 | `b13e0b471fe3c26f5cffaa5b1d007d7dcb9be74112d66817be07137bee00894d` | `2a4c2cb9a21dcb279779b930169f09a5e8d85547c2dc7e3ada762f2bab5f2d7d` | 97981780024667615792937/500000000000000000000000 |
| 2 | `86286b887a7e34a8039de2906e1453979df737a210b86eb7543e0b3a803f392c` | `6310324b472c0205b93a18acb0099758d22b9b5afd3d2b9002f04d9c60bed30d` | 195962289383696059396017/1000000000000000000000000 |
| 3 | `24de09d4f7c7cac328206419addbb7c4f29ff7a519b95aab73d022f4e6cf832d` | `678b1b91ce20f04f69aa9abf630a90ebafeca201a7a042899346646614eba717` | 97978438768190377376651/500000000000000000000000 |
| 4 | `d4e5d7182158a6e9e44ef060697e25711c5c0d522a58020765d1347e1fc8ae7c` | `3a45a6c48413c35c6bb0151a774733f598cc9a577b7b03fa3d5df962d5d92d8c` | 97972737578536696642429/500000000000000000000000 |

At d4e5d718 the fourth mesh gives $2\max|X|=3.6875946471491234$, radial support minimum 0.4271346608125167, and offset maximum 0.051315689235292006. The four-grid maximum curvature 2.6991368024125766 occurs on chart 5 at $x=0.05394681840395432,u=0$. The new meridian mean $\bar E/E_{53d}$ ranged from 0.5501168881 to 1.3649897474 on mesh four; the angular mean $\bar G/G_{53d}$ ranged from 0.9916664853 to 1.0031914612. These are pointwise coordinate ratios. They do not prove that the meridian distance or geometric shape has changed by the same factors.

Rerun the two earlier 707d steps first, then use the unmodified 707d parent as native input, its original 53d reference, and the actual free15/free-2.npz as the restart.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u scripts/2f975-structure-free-angular-curvature.py "$parent707d" "$reference53d" "$out" --restart "$free15/free-2.npz" --nm 24 --steps 4
```

Source SHA-256 `0e18618aecebf38729abb3fb9b88d3c801223d16d12b97fc19d4da768206ea19`; emitted JSONL SHA-256 `e3b60af2316e66f1817ccd742690539d182950d637a7bafbaa9629f1f6542baa`. After the execution mount was replaced, a cold rerun regenerated all four archives and the previously observed final coefficient identity. The sampled geometry does not certify a full normal tube, and these discovery stages do not establish one-ppm fixed-form convergence.
