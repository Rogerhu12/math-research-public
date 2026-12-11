# Frozen-field reevaluation and direct physical Gram optimization

The native [four-word run](https://github.com/Rogerhu12/math-research-public/actions/runs/48703972752) used scientific trigger `ad8864c37311a777c1c720d4918d001ccc91d58b`, workflow `6b9626c2bbf7a3394a20efac10f5c66701e0e12f`, and source `953dcc442a70d5bc36231bb987a039e7d4ff8f58` at `scripts/r1752/direct-world-physical-source.json`. Restore R1748 `open_angular.py` from `da778aab6f922fbb4c4096037f3ad8cecc34f77c` and exact capsule `c9940f657c538f475c6e6a65d0c7d3a63323b5ec`; the other exact source identities are in its own dependency ledger. Python 3.12, NumPy 2.2.6 and SciPy 1.15.3 were pinned. All original jobs succeeded, comparing three unchanged READMEs at `c3064cb7ada19baa7bff22a5abc3a22ef6e2691e`.

The four original archives from run 48702755570 were consumed natively. Their IDs, original SHA-256 and byte counts are in R1748, and the new literal workflow verifies every archive digest before reading its two originally named files. Each meridional control and each cap-coefficient array is restored as stored. The cap fitting function is replaced by this exact restoration. The new work reevaluates the earlier field with its correct physical waist speed and then directly optimizes the world metric at four interior phases. The known opposite endpoint is reevaluated without any optimization.

| Word | Job | Corrected exact endpoint waist / pole maximum Gram | Artifact / bytes | SHA-256 |
|---|---:|---|---|---|
| 0 | 149710320114 | 5.411116e-7 / 4.293843e-8 | 16482413096 / 2240897 | `d92a9a5a748309d97a80566908af815e2b4f0a403f34dafc347fbaaa8f20d499` |
| 1 | 149710320591 | 5.431357e-7 / 4.327613e-8 | 16483221169 / 2244843 | `2057d9866f40f2afea4da9b73be87a36f94d4a3e381e95da9bf24d1cc69bb3b7` |
| 2 | 149710320385 | 1.177395e-9 / 1.282778e-8 | 16482501814 / 5057079 | `041e1250cf0db2cababf47f38deb5f7e77e29b7c62914570023b0633064306c5` |
| 3 | 149710320463 | 1.179668e-9 / 1.284893e-8 | 16483032787 / 5077305 | `acebf23715717bba9fdc7ad194a76a188fb34aa49ec448bd01e0753c495796cd` |

| Word | Phase | Direct RMS, before / after | Independent waist / pole maximum Gram | Join position / normal | Independent waist / pole maximum curvature | Directional Jacobian relative error |
|---|---:|---|---|---|---|---:|
| 0 | 0.1 | 0.00644062 / 0.00323066 | 0.0285686 / 0.0169503 | 0.00796499 / 0.0117358 | 3.04416 / 2.98813 | 5.22535e-8 |
| 0 | 0.27 | 0.0150246 / 0.00694033 | 0.0436299 / 0.0344939 | 0.0194460 / 0.0297440 | 3.12669 / 3.08877 | 1.25700e-7 |
| 0 | 0.46 | 0.0200909 / 0.00865595 | 0.0461706 / 0.0406926 | 0.0255588 / 0.0391891 | 3.21626 / 3.16013 | 1.15301e-7 |
| 0 | 0.5 | 0.0202681 / 0.00870193 | 0.0471692 / 0.0407791 | 0.0257052 / 0.0394201 | 3.23107 / 3.16980 | 1.13863e-7 |
| 1 | 0.1 | 0.00903047 / 0.00510976 | 0.0421296 / 0.0246398 | 0.0110608 / 0.0179757 | 3.08655 / 3.04760 | 8.02518e-8 |
| 1 | 0.27 | 0.0213347 / 0.00988798 | 0.0645798 / 0.0393821 | 0.0249102 / 0.0442920 | 3.22747 / 3.11499 | 1.44179e-7 |
| 1 | 0.46 | 0.0296722 / 0.0134991 | 0.0648152 / 0.0463553 | 0.0314412 / 0.0618627 | 3.88947 / 3.20714 | 1.13469e-7 |
| 1 | 0.5 | 0.0297794 / 0.0133338 | 0.0698623 / 0.0469481 | 0.0315577 / 0.0627739 | 3.84808 / 3.16138 | 1.18223e-7 |
| 2 | 0.1 | 0.00648874 / 0.00316444 | 0.0251776 / 0.0171903 | 0.00785324 / 0.0119902 | 3.04857 / 3.05171 | 2.50438e-8 |
| 2 | 0.27 | 0.0152665 / 0.00687527 | 0.0416177 / 0.0342298 | 0.0195376 / 0.0298564 | 3.16643 / 3.14776 | 5.59677e-8 |
| 2 | 0.46 | 0.0205394 / 0.00851420 | 0.0483280 / 0.0407693 | 0.0244305 / 0.0389732 | 3.10891 / 3.16121 | 7.37785e-8 |
| 2 | 0.5 | 0.0207246 / 0.00853105 | 0.0464960 / 0.0384575 | 0.0245955 / 0.0393559 | 3.14928 / 3.14830 | 7.75067e-8 |
| 3 | 0.1 | 0.00917228 / 0.00501984 | 0.0432450 / 0.0287394 | 0.0112871 / 0.0179350 | 3.10435 / 3.05962 | 2.95240e-8 |
| 3 | 0.27 | 0.0218399 / 0.00983077 | 0.0605850 / 0.0403109 | 0.0250805 / 0.0448343 | 3.70216 / 3.15564 | 5.90069e-8 |
| 3 | 0.46 | 0.0294817 / 0.0122519 | 0.0566980 / 0.0454059 | 0.0305940 / 0.0594506 | 4.77583 / 3.16046 | 6.11014e-8 |
| 3 | 0.5 | 0.0299778 / 0.0128303 | 0.0656988 / 0.0439786 | 0.0307497 / 0.0599219 | 4.89298 / 3.16093 | 6.38284e-8 |

The fitting metric used the physical $xx$ tangent length intrinsically from the meridian integration and directly fitted both remaining Gram components. It penalized curvature exceeding $1/.334$ and used an independent two-sided matching rigid motion, including its derivative. Final world checks used the complete independent development with the actual fixed $L$. The exact nonlinear feasibility and all-time reach of a closed movie remain unpaid.
