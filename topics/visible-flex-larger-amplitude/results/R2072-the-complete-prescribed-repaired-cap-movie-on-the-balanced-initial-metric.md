# R2072. The complete prescribed repaired cap movie on one balanced metric

**Correction on the exact input.** The original table used the second stored copy at index 32. R2052 selects the first. Twenty Fourier trace coefficients differ there, with largest difference below $5.691\\cdot 10^{-13}$. This affects exactly the two adjacent interpolation slabs 30–32 and 32–34. The bounds below are for the original table. [R2080](R2080-exact-selection-of-the-repeated-repaired-midpoint-and-the-two-adjacent-cap-slabs.md) rechecks both affected slabs for the first copy and proves the exact R2052 version.

**Proved.** On the R1808 fixed balanced metric on the northern material disk $x\ge16/5$, the full physical boundary-height trajectory in the R2060 coefficient table, with the seven changes of R2040 and their specified interpolation, has an exact isometric embedded cap for every $0\le t\le1$. It is a graph over a strictly convex planar domain at every time, and after one consistent normalization $t\mapsto F_t$ is continuous in the spatial $C^2$ topology. The marked initial and final caps are the actual R1808 endpoints. Inversion gives the southern family. The result verifies the entire disk through the regular material pole; its actual boundary conormal still has to couple to the exact mixed-curvature outer shoulder. Global reach of a corresponding closed surface and its full common metric remain open.

**The fixed input.** Keep the physical $b=.004$ and the balanced $d_*$ of R1808. Let $t_i$ be the stored 65-clock values. For $t_{24}\le t\le t_{40}$ the unmodified boundary height is the weighted endpoint height of R1878. Add the angular Fourier trace of the nine exact hexadecimal controls used in R2060 and R2068. On $[t_{2j},t_{2j+2}]$ take the specified flat step between the two corresponding controls. The odd-knot fit of R2052 adds only modes that vanish on the material rim. Outside $[t_{24},t_{40}]$ the trace is the original one. All trace changes vanish in rows 24 and 40. Thus this is one fixed prescribed movie on the same disk and the same full time range.

**Entire interior verification.** Extend the even controls into the disk by the degree-3, 10-mode polynomial of R2068 and use the same flat step between them. Each job checks all angles on one time slab and one of the four radial regions of R2068, including the polar tail in the last region. All five positivity inequalities use the actual covariant height Hessian and metric. The verifier records an unresolved radial index on any failure; every one of the 32 final reports has an empty unresolved list and its passed flag set to true. The following counts are accepted-leaf counts reported by the verifier. In its adaptive algorithm some accepted cells can be visited before it retries a radial parent box with a finer split. The positivity proof uses the final covers and is independent of this count.
    
| Stored time indices | Accepted leaves | Strict normalized Darboux margin | Strict squared slope gap |
| --- | ---: | ---: | ---: |
| 24–26 | 758241 | $>2.64\cdot10^{-8}$ | $>.04324$ |
| 26–28 | 848214 | $>8.32\cdot10^{-9}$ | $>.04161$ |
| 28–30 | 783546 | $>8.09\cdot10^{-9}$ | $>.02770$ |
| 30–32 | 254141 | $>7.50\cdot10^{-8}$ | $>.02537$ |
| 32–34 | 969111 | $>7.21\cdot10^{-9}$ | $>.03506$ |
| 34–36 | 1431423 | $>3.41\cdot10^{-8}$ | $>.04321$ |
| 36–38 | 1526958 | $>1.28\cdot10^{-9}$ | $>.04251$ |
| 38–40 | 1695911 | $>5.23\cdot10^{-10}$ | $>.04149$ |

Over all eight time slabs the covariant Hessian of the downward barrier is positive definite, and the curvature and spacelike margins are strictly positive. All rows use a single physical initial metric. R2068 proves existence and uniqueness on exactly these hypotheses, including its finite-regularity passage at the material pole. R2060 supplies the strict projected turning on every slab. By uniqueness the solutions from adjacent slabs agree at the shared clock. The boundary-height function is smooth in time there: the two neighboring corrections have the same value and vanish to all positive differential orders relative to their common constant correction. A single local Dirichlet implicit solution operator applies on both sides. It gives smooth time dependence into a fixed spatial $C^{2,\alpha}$ space for the height. Integrating the flat metric's normalized parallel coframe gives strong $C^2$ continuity of the actual spatial embeddings.

At $t_{24},t_{40}$ the complete corrected trace equals the unmodified R1878 trace. There is no need to match the *interior polynomial barriers* at these transitions; the exact disk height is determined by its boundary and strict convexity. Continue by R1878 on both remaining time intervals. Choose the same development gauge used there at the pole and along its first Cartesian material direction. Uniqueness recovers the original marked endpoint immersions. The approximate R2052 Cartesian candidates have different slopes and curvatures. Their measured shoulder capacities cannot be assigned to this exact family until its conormal and the corresponding tractions have been controlled.

**Sources and reproduction.** The fixed construction and boundary certificate are given in [R2060](R2060-projected-turning-and-conormal-recovery-on-the-repaired-polar-rim.md), the integral comparison and finite-regularity proof in [R2068](R2068-an-exact-complete-balanced-cap-at-the-central-repaired-heights.md), and the unmodified outside windows in [R1878](R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md). The coefficient source and hash are in R2068. The additional seven time slabs use [run 48890655302](https://github.com/Rogerhu12/math-research-public/actions/runs/48890655302) at [41ac015ebe837a47532eb3e8182a2dfee8318055](https://github.com/Rogerhu12/math-research-public/blob/41ac015ebe837a47532eb3e8182a2dfee8318055/.github/workflows/larger-6b811939-osc-frozen-metric.yml); the central four regional hashes were reported in R2068. The additional output ZIP SHA-256 digests below are ordered by time and radial region.

- 24–26, region 0 `932a60bacaba1469bc606bcd2e368a32cec129a5bb54108321c8ad4e3a1e0fde`
- 24–26, region 1 `ef06d32316212eacb6c0fb5a10b82694b2dcf40393d0f00ec614e50f690596fa`
- 24–26, region 2 `8dbe7c2f1e981af02dfa80ccf24cda13283a0f7310d16b483e0100ab2879221b`
- 24–26, region 3 `d85915f3fed83d543d2a6d45e8ee592bec6c88961f244f96ee0c694b30ce637a`
- 26–28, region 0 `b3d5f47d27e54a6785d705b4fd9b1ab6bd6d34efe9073e6245fabdecac2214c1`
- 26–28, region 1 `65e9ff750768ac356c50048bdb17d65d1112b28f3cff3eac56042fe2819351ef`
- 26–28, region 2 `c47873ced911b8ac59915aa514eceb3f3a7b5d89082b7335bd583f15f46a2422`
- 26–28, region 3 `fb5aa609e3279e5704e917e1e59a992d12464b2deddb47ebe32824d25df7a9a2`
- 28–30, region 0 `b7a5a9e3d6c7a21a6e1185405e90935a92ba5ca098706413e5bf93b6aea18937`
- 28–30, region 1 `ed7f9fd123cd46b073eb3eb5ba21d63dc45a4bee84cad9cfbe8afcdc28510def`
- 28–30, region 2 `b0018807335abcd6718d4188521795ed9367a7f66be6735e7c645e8176d69ccb`
- 28–30, region 3 `9febe2800e42f77a28669595d7df767066cb9c0dfd7807b409ead31ec0b512ca`
- 32–34, region 0 `fb91b335c9a39c4f11ef2471eceb648e447ced063552054fefa7681c5c9cdd90`
- 32–34, region 1 `5a47faab128001e1e286a94a46ccaada13368932008b3ade8b12e6645376f1f7`
- 32–34, region 2 `696616f822cb1530938cf67e3a0ad4d9d51de3fec2d0ffb5b5ff7c820a013c02`
- 32–34, region 3 `19f7d9a376b45e30e2f46744d16c076db830909569f4dc6fb6c466659870f9f0`
- 34–36, region 0 `8dbfb7bd1e10b4a2c27f7e7b5f03f5a2adf589277087bb17398fe582e658984a`
- 34–36, region 1 `dbbf95b89d4a35f00000c62d431f8db844893dfaa510d475cfd71e187076fbee`
- 34–36, region 2 `9cd33b70f04efae671d083c47aa83acf207457e49d9bb4a37446f15f0f852fea`
- 34–36, region 3 `ce8c7a515411d2b0c5445949720ab0033ac34146195404600ed4b8cd2df9be77`
- 36–38, region 0 `1d654b86a5523114ba710afbdef6a293b9814b312972289c06953c57c69f8a39`
- 36–38, region 1 `b66890d52d0b5e8dfca671f0f1aee80ce99cf6838ce505954f69c70b40865bd8`
- 36–38, region 2 `a9a89bdf4dffd39e05df8a828880cb35497538110029eec6d18fb1fc33d36d49`
- 36–38, region 3 `3358ae36d6d10df5f04a452d17a72d07596ba23d491f287b7057729fd8b1789a`
- 38–40, region 0 `d419991f190fe71a35b1aa706f61ee6dea33c0d634642ef32e1a5ba9fe719333`
- 38–40, region 1 `7bd1914f2f3342ccd68ce3f0dd7a02d3a54a883f6587ba7219bf61806b7c723a`
- 38–40, region 2 `c67cd5d7a91240ee1a4d80ab46e8105347f877daf6a9d5b693830b3db9ba2371`
- 38–40, region 3 `8194462dc04bff1e1c373c6ed4568726d63591c602aeb16922103548d45f26cb`
