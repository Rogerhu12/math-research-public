# Two physical steps under a 200 ppm paired-metric ceiling

The C493 discovery family has a moving initial surface. Each observation compares the induced form at the current phase with the induced form at phase zero at the same material point. The old complete form 53d supplies the units for this comparison. The three grids contain 280,924 material-time points across all six charts.

| Actual field | Maximum branch debt | Sum of positive squared debts divided by 280,924 | Maximum paired error on the three grids | Material witness | Maximum absolute principal curvature |
|---|---:|---:|---:|---:|---:|
| 571da9cb, input | 0.7378532425053325 | 0.005741833726785509 | 0.0001569426 | | |
| 7c477b71, first half step | 0.7260334176982566 | 0.005669384175054210 | 0.00017852993536803815 | 0.19600186455682422 | 2.573752673510258 |
| 38e784c2, second half step | 0.7196223324326794 | 0.005649899184481900 | 0.00019058764811395816 | 0.19600141011333383 | 2.581009439814913 |

At each trial the program reconstructs the positive Gaussian curvature mask of its actual initial surface and chooses the sign from its actual initial second form. On the active set, let $d_i=\max(0,-\lambda_{\min}(\sigma_i I_i^{-1/2}II_iI_i^{-1/2}))$. The new objective is $M=\sum_i d_i^2/N$, with $N$ including all grid points. It differentiates the signed Rayleigh quotient through the moving normal, first form and second form. The adjoint sums all five Cartesian derivative covectors at every time. On the starting field there were 17,018 positive terms, no repeated active eigenvalues and 94 points within 0.5% of the maximum. A seeded directional difference with both live masks rebuilt gave 4.6510693733903263e-7 against the assembled derivative 4.6510693435720434e-7. Both perturbations left the active initial masks unchanged.

The maximum on the sampled points is $p$. For every debt within 0.5% of $p$, the model enforces $d_i+Dd_i[w]\le p+0.01(p/M)DM[w]$ for the physical direction $w$. Both signs of every paired-metric contact and the earlier physical walls remain in the model. The two LPs contained 786 and 844 rows. They priced all 1,572 and 1,688 signed Green columns with numerical primal-dual gaps of magnitude below 5e-15. The only soft objective row in this variant is the complete squared-debt mean. Independent nonlinear evaluation checks the material witness, curvature, moving normal pairs, retained principal directions, paired error and new masks. From the original zero it reconstructed 137 retained principal directions. There were 277 then 419 retained directions after updating the two parents.

Both unit steps exceeded the metric ceiling. Their three-grid peaks were 0.00020023295353505048 and 0.00020804883242755122. Both accepted scales were 0.5. The final three paired errors were 0.00015113380094548346, 0.00019058764811395816 and 0.00018682778654365722. The final minimum margin over retained principal directions was 0.00457146813274292 and the maximum numerical normal-pose excess was 1.7763568394002505e-15. A positive branch debt of 0.7196223324326794 remains. These are sampled steps in common-metric discovery. A whole-surface error, a zero branch debt, and convergence with any fixed metric remain open.

## Reproduction

Use the C493 complete family factory, the original 128-span positions archive (SHA-256 257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f), and its form archive (275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5). Set BLAS, OMP and MKL to one thread, VISIBLE_COMPLETE_RECOMPUTE_BASE=1, and point VISIBLE_COMPLETE_LINEAR_CACHE at temporary space. Starting with the previous near-metric field 571da9cb07e5903f5f8e5bace614a4751c934ad1a5c40880a597d3a36ef52144 (archive f16f642e1f7148823766dd4a57d25504d84e63fedf6406da11bff4ab2ae87766), invoke:

```sh
python -u 3f95_r262_corotating_registered.py --parent "$exterior" --reference "$reference" \
  --family-factory "$factory" --family-inputs "$exterior" "$reference" --basis-rotation-rate 1 \
  --compact-edge --normal-pose --material-witness triangle --material-floor .1848 \
  --material-headroom .00003 --diameter-search 3.694 --curvature-search 2.704 \
  --discover-common-metric --discover-own-coorientation --release-initial-curvature \
  --feasibility-restoration --near-metric-discovery .0002 --positive-branch-mean \
  --previous-retained-field "$previous/field-0.npz" --warm "$previous/field-1.npz" \
  --spans 12 --modes 3 --time-degree 2 --radial 7 --angles 67 --phases 3 --steps 2 --out "$out"
```

The resulting coefficient digests are 7c477b71da416aa8c2a3ed3374179a336503636c1aea1f3a9259e3e00f6c3ff8 and 38e784c2fdb281655cb1fa23c4c6dbb32327bfb1b39a542f1df167d49dd0f7dd. The actual archives hash to a71b67087258ea6fd28cc6ada63955508e23718b5875fc29f726a8b4ac29db00 and af70bb890745218be7d664b8309fe8c301fa4e4dfe19b72a5551cf22620793ea. The two unit directions hash to 53619091b0733fa2f9f4e440a264925b3e5c653d97f404ba44b2496183f1a220 and fe1eabc93162cd935c17ee011220e1b635ca6fd21a9a3fcc27685b1422665078. The local completed log SHA-256 is 3dc6d057c56983b5f23af98ff8cc04689b79d77ea6e455108ce02f181e2cf0b9. The separate derivative log SHA-256 is ff3845f2fd453e9e0f54a8f10b318405d01503804aa46642cdff1e9ddf7e00d1.
