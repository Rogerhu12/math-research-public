# Twelve positive polar transitions with a variable physical Hermite radius

The new radial IVP starts at $X_b=-4/5$ with $r=1$, $r_X=Q$. The outer radius of the whole active core, through $T=3/4$, is normalized to one. Width and plateau are two independent physical inputs. Each run varied the pole fraction and the initial physical log slope to match both unscaled heights and both first derivatives across the true cap. The original analytic smooth step and the actual Hermite germ supply the transition. The last two columns report a sampled whole-reference principal curvature and the largest of the three sampled physical Gram errors for the two-mode first-order surface at amplitude $.003$, at each slope scale $.65,1.20$.

| Width | Plateau | Evaluations | Pole fraction | $Q$ | Max absolute join derivative error | Two reference curvatures | Two physical Gram maxima |
|---:|---:|---:|---:|---:|---:|---|---|
| 0.006 | 0.015 | 6 | 0.696343302 | 1.48461155 | 4.50750548e-14 | 0.646499932, 1.19353834 | 0.000686666942, 0.000691362326 |
| 0.006 | 0.075 | 15 | 0.458577217 | 1.66968883 | 1.43656198e-11 | 0.613446924, 1.13251740 | 0.000792953650, 0.000794893316 |
| 0.006 | 0.2 | 26 | 0.557495162 | 1.31688762 | 0.363746972 | 0.579273335, 1.06942770 | 0.000590639606, 0.000593782495 |
| 0.025 | 0.015 | 6 | 0.694929821 | 1.48577216 | 1.56985536e-12 | 0.646369251, 1.19329708 | 0.000687324618, 0.000691999531 |
| 0.025 | 0.075 | 9 | 0.558618793 | 1.58712443 | 2.14488427e-11 | 0.623605077, 1.15127091 | 0.000745143826, 0.000748085049 |
| 0.025 | 0.2 | 24 | 0.553547381 | 1.35771367 | 0.303413066 | 0.581320719, 1.07320748 | 0.000613659105, 0.000616725755 |
| 0.06 | 0.015 | 6 | 0.685427605 | 1.49341171 | 2.51576537e-12 | 0.645362475, 1.19143842 | 0.000691654784, 0.000696193581 |
| 0.06 | 0.075 | 8 | 0.602084455 | 1.55179615 | 1.49413815e-12 | 0.628364703, 1.16005791 | 0.000724867002, 0.000728315666 |
| 0.06 | 0.2 | 34 | 0.540040397 | 1.42333558 | 0.215897453 | 0.583173465, 1.07662794 | 0.000650853580, 0.000653723353 |
| 0.1 | 0.015 | 6 | 0.667112553 | 1.50769327 | 2.85216295e-12 | 0.643108484, 1.18727720 | 0.000699762051, 0.000704045389 |
| 0.1 | 0.075 | 8 | 0.611055563 | 1.54463237 | 3.28594929e-11 | 0.629504929, 1.16216295 | 0.000720772490, 0.000724331422 |
| 0.1 | 0.2 | 24 | 0.518769032 | 1.48615491 | 0.143715899 | 0.583220471, 1.07671472 | 0.000686684777, 0.000689289706 |

Eight of the twelve control pairs reached a maximum derivative error below $3.3\times10^{-11}$. Each of the four plateau $.20$ words retained a derivative mismatch. The computed linear height fields have the chosen physical normalization independent of slope scale. All 24 physical references and all eight original finite position audits per reference were returned. The sampled nonlinear metric errors of these first-order surfaces do not establish the isometry asserted by the separate analytic proof.

The literal [producer](../scripts/r1511-explicit-outer/hermite_nojump_finite_pole.py) is Git blob `d41d162e092bfffec25ca431bdf084740e3a56cc` (5639 B). Dependency producers already stored with the explicit outer transfer, alternating physical tail, Hermite right bridge and primary phase provide the actual inputs. The source commit was `c870ad3769bde0af011cf369ab6ee97081c49a4b`; trigger `6a4ac36989fa327f0ca35ed0640622dbc33ae054`, native run [48515896324](https://github.com/Rogerhu12/math-research-public/actions/runs/48515896324), job `149045755253`. The real pull/read on 2026-12-10 at 09:34:30.126899178 UTC read `8bf85e02bddc283936b2d8b883accba9b764f3ec`; the three README comparisons were equal. Complete scalars and sampled physical profiles are preserved in [artifact 16388083800](https://github.com/Rogerhu12/math-research-public/actions/runs/48515896324/artifacts/16388083800), 1919770 B, SHA-256 `c011572205c4aef46cba72a956652d81ffdd1ffd88d9ebc83e0bde4fd9324928`.
