# R2517. Two physical later-clock wave tests on the canonical third R2246 initial surface

The R2246 Tile-3 archive specifies radial knot concentration $0.71$. At $t=0,5/256,0.31640625,0.703125$, the reconstructed positions and six Cartesian jets on three radii and four angles agree with the independent canonical `new_base` evaluator within $2.23\times10^{-16}$. Reusing the same coefficient array on the $0.38$ knot family instead changes second derivatives by up to $1.373\times10^{-3}$. All prices below use the actual $0.71$ carrier and its own initial metric.

On the circumferential band $0.2973913043\le x\le1.4626086957$, use both closed characteristic phases, recomputing the variable radial shortening and the physical Euclidean position derivatives at each resolution. The later-clock behavior depends strongly on the time interpolant. Whole-ring and plateau entries are sampled relative Gram errors in ppb.

| Time and branch | Frequencies, coarse / fine | Initial ring | Plateau, coarse / fine | Whole ring, coarse / fine | Maximum absolute curvature, coarse / fine |
|---|---:|---:|---:|---:|---:|
| $0.31640625$, full amplitude, factor 0.9 | 7071 / 7002 | 0.900449 | 0.076316 / 0.077428 | 0.692137 / 0.640569 | 3.179819 / 3.149253 |
| $0.31640625$, half amplitude, factor 1.55 | 8212 / 8131 | 0.900449 | 0.672907 / 0.676190 | 0.672907 / 0.676190 | 2.829055 / 2.808391 |
| $0.703125$, full amplitude, factor 0.9 | 49 / 48 | 17,085.277 | 106,542.5 / 122,229.3 | 711,327.2 / 803,138.7 | 3.808351 / 3.822533 |
| $0.703125$, half amplitude, factor 1.55 | 56 / 56 | 17,085.277 | 42,307.0 / 43,675.7 | 294,555.9 / 296,846.4 | 2.853886 / 2.864693 |

The half-amplitude solution at the first clock retains measured curvature below 2.83 and improves the entire measured ring on both grids. At the second clock, even before these waves are added, the fixed time interpolant has a large material mismatch. In the independent finite-wavelength test at curvature budget 3.024 and requested error 0.1 ppb, the fine-grid odd-plus-fifth prices are 0.02669015 ppb at the first clock and 125625.593 ppb at the second. These prices concern those fast terms. The physical full-ring measurements in the table include all terms and transitions.

**Reproduction.** Use `.github/workflows/larger-6b811939-spatial-four-fans-1661.yml` at the stated commits. The real position runs are [48941883609](https://github.com/Rogerhu12/math-research-public/actions/runs/48941883609), commit `29c3217250bc5b0ed44adf9132325a55e78bcae8`, and the separately evaluated phase windows are [48941890861](https://github.com/Rogerhu12/math-research-public/actions/runs/48941890861), commit `fe3779054663ea4d7a18cce8c5d7fd5226fe4c26`. The runners verify the stored knot parameter and the immutable third-source identifiers before evaluation.

| Artifact name | ID | Archive SHA-256 | Interior JSON SHA-256 |
|---|---:|---|---|
| canonical71-late-closed-2 | 16605075771 | `79e8a910d633744124d0bc29faefd034ef8ceaa7de365fed8e33682abe7077d5` | `63503321f423b794252144c1310e4e8ef08ff5d5a52317188fd80359d5ad487e` |
| canonical71-phase-window-2 | 16605320002 | `46bbd9506bc6d2ba00a3a346b365c0a3dd63dc489b7ed3cd048baf38a743101d` | `ca8ba8736f4215c42f79dfa091e2e3c2eedf16b6d081667f48e0d4b9a59a681b` |
| canonical71-late-closed-3 | 16605170965 | `297d3ff455740b639e6fbc191baf5935f2d1abe82cd421e399ff3a9e468eb02a` | `233f25acacef942754e6d42d90383fff6ab403565177fcfdb876b7e94a7409ea` |
| canonical71-phase-window-3 | 16605055332 | `d199fa61d2701f640e39b50ff564e1184cfa958f171bec961049f7b3589e96c0` | `c83ef3fef75595bfb8383fd2e9a28bf2edff2906adcb57f6bc7dbc9c8f653c4d` |
| canonical71-late-closed-6 | 16606074650 | `b29d9c401482e8380fc776aec62c37d714cc022aee766b4f8d98e06d73421f68` | `885f8f6a573d2990a2f81d12022ecfc4f84a0af6b0033d551bcdc62ab42a6cdb` |
| canonical71-phase-window-6 | 16606602003 | `560b66ee9758bf822b770dd03faba36d7685aeca868d3e5698f15f8a5453e2ca` | `afe8556de9bb2cda0b3a1628a6f241c08b4140a03c3e1c918be15901dd489a86` |
| canonical71-late-closed-7 | 16606532459 | `b958e6ca1272586562c3a85bca2f8f2eba7f53a7d96440a3844d3bc119d2bf68` | `dce5ee95953d0961c1ddb936384ba6b3414b8b427f39000215e9287714caa5e9` |
| canonical71-phase-window-7 | 16606696901 | `3797dcb8846475fc65c7114d7f2ad85d3d9b1d01802c6f5fae8ef22f93ccc6e3` | `735d651ee76372e4f3e36eea600116756c8075b8adb3777f845cbec0b640d055` |
