# Original enclosures of the four selected spheres and their full-waist developments

The [directed run](https://github.com/Rogerhu12/math-research-public/actions/runs/48700042827) used scientific trigger `24f3e37723f65394e727c129a8bfbd23dd45136c`, workflow `1e34fb8304c69629f27f4c53a79ec189191f8f56`, and the new source capsule `955068b2feaae8c500e1cb375d900f0c0fdadb8d` at `scripts/r1736/selected-endpoint-certificate.json`. Each original job reconstructed `scripts/r1600/directed_geometry.py` from commit `a1c4f270894a104e87c19379f30bddcac8bb375f` and verified its blob `599883ee447ad5cc1875674d2ee712b32bc98396`. Python 3.12 and python-flint 0.8.0 ran at 128-bit Arb precision. Every job succeeded. The true initial diameter, support, curvature, material chord, all four hexadecimal input floats and the infinite-ray bound are retained in its scalar artifact.

| Word | Range | Job | Accepted boxes | Artifact / bytes | SHA-256 |
|---|---|---:|---:|---|---|
| 0 | infinity | 149697039208 | 128 | 16480694088 / 456 | `f0d6e64bafc73292974e27d47f982a272be4b76cb6d773ab58271b4b5145160f` |
| 0 | outer | 149697038955 | 6144 | 16480469780 / 416 | `bbead9038f564c36b72f7021642489b9cd46f47230571c36b36cfa332fff86f1` |
| 0 | waist | 149697039116 | 9701 | 16480469778 / 420 | `b104da5443b93f1b01d6c98e360f9fee99885364e9bf6607993861b82c9a40eb` |
| 1 | infinity | 149697039064 | 128 | 16480147341 / 456 | `d4934d98f11cd3e57126813339c1862db10909c89a67f0e2fe71bf4f48d91992` |
| 1 | outer | 149697039248 | 6144 | 16480599426 / 418 | `a5b681509c90d4d423c3e1808a5856e0de55201bc4f8226ea3ab1f401921c5ac` |
| 1 | waist | 149697038643 | 9718 | 16480629208 / 420 | `343593ee71c54c0aa0315768f76d1032aaae3eeae1618ea4c730a24672a6bb4c` |
| 2 | infinity | 149697039103 | 128 | 16480374758 / 464 | `71d54eb988b1e0a0c627ca608fa4688ce8953690a95e2cdee622c31c70395a9b` |
| 2 | outer | 149697039176 | 6144 | 16480419635 / 425 | `8b893399ca2e7dc47cfe7cc35b0564a902e9fab2cd47e75e6d78c905e3380fed` |
| 2 | waist | 149697039138 | 9695 | 16481001187 / 427 | `f9b3fc37f00130fc8463f5222def1b5beb4bf40339ac89eccc96745b9f9e47b0` |
| 3 | infinity | 149697039161 | 128 | 16481300893 / 461 | `ebb7f56bb7997d05601c02192b0ab9eda6038d47528f058312e4b98a802970f6` |
| 3 | outer | 149697039260 | 6144 | 16479934091 / 424 | `c9a8b956b57b74f4e6ef38051ec12ad2701a5507d94d682f403b2df2a5919cf2` |
| 3 | waist | 149697039173 | 9675 | 16480344848 / 426 | `2e7bb623001ee161d5edcd2605e7c341dafeb789206cf2ba638f197a28f9992e` |

The [relative-boundary run](https://github.com/Rogerhu12/math-research-public/actions/runs/48700236583) used scientific trigger `63c6649cacb5afec7bdc2f73a0b2bd0c8267a663`, workflow `d06cbac0c26ef79048b38d3bb18966ff9f2bd8be`, and `scripts/r1736/complete-waist-physical-source.json` (blob `a6f790d8d6da4980345b046b44d17db0211046c5`). Its existing dependency is R1732 source `7e3518536224cf51690224e802509ef02025b58e` pinned at `115ac6f4ef1f20d87b6ede4ca25032aa9f80eeec`, plus the exact R1680, R1720 and R1724 parent versions recorded there. NumPy 2.2.6 and SciPy 1.15.3 were pinned. Four original jobs each evaluated $t=.10,.27,.46,.50$. Words zero and two use R1732 physical word two. Words one and three use physical word three. The two smooth meridian extensions of the required waist mean have widths $.46$ and $1.05$. The angular $n$ row is constrained by the full computed Codazzi response. At the half turn only even coefficients represent the actual midpoint. Its odd tangent with prescribed nonzero turning speed is independently solved and tested.

| Word | Job | Largest true waist row error | Half Gauss | Half waist/polar Gram | Half join gap | Slope Gauss | Artifact / bytes | SHA-256 |
|---|---:|---:|---:|---|---:|---:|---|---|
| 0 | 149697689159 | 5.3831e-15 | 0.6681355 | 0.0592573 / 0.231468 | 0.04324126 | 0.1863601 | 16481485830 / 4767219 | `774b99d92396b1078bb6f5883d609e5232b19132a9d85fe6fa000ba4b7f4d5ca` |
| 1 | 149697688672 | 1.1194e-14 | 0.6695577 | 0.0592136 / 0.232312 | 0.04331542 | 0.1863313 | 16480836381 / 4788259 | `1d3cd5165119007f535c16328d231d47aa7584b729714739db7d4c12ce20e9df` |
| 2 | 149697689205 | 9.2130e-15 | 0.6681358 | 0.0592577 / 0.231468 | 0.04324126 | 0.1863610 | 16481695969 / 4743800 | `c5e2f6b5900568562b763bca55d0d5bbe4156ab4ffe601e393244c6182036b53` |
| 3 | 149697689464 | 1.4768e-14 | 0.6695580 | 0.0592140 / 0.232312 | 0.04331542 | 0.1863321 | 16481326125 / 4807102 | `9185e24f7bab17d32d813a5dfe5b1b59643c7c9c3efd192963742c194f7229f2` |

The boundary ranks were 17 at the three pre-midpoint phases and 9 after imposing the physical midpoint parity. The independent supplied opposite endpoint on the two real metrics checks the same world development and global curvature solve. All full phase histories, boundary spectra, tangent residuals, Gram components, offsets, coefficient vectors and spatial fields remain in the original artifacts. No mesh residual here excludes another solution outside the given finite spaces.
