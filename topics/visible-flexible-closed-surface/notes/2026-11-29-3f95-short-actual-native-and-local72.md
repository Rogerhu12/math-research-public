# Two numerical refinements of the physical R358 return on one frozen metric

The complete fixed target is `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275`. Its reference archive is `ea9ab70077db87f0fec4ad2b83ca194adde3abf8fd40f7ef3a0f34f7ca86c1bd`. The actual $96$-span parent is `8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76`, with coefficient hash `e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b`. Each comparison in this note evaluates these same radial metric functions and the same physical PVA. The independently frozen workflow targets `37adc59c…` and `c73093f0…` have their own records.

The first correction uses the remaining genuine $960$-harmonic R358 annulus at $\sigma=.7292+s$. Horizontal and vertical projections of the difference between that map and the actual fitted parent are multiplied by four physical windows and $\cos(ku)$ for $k=0,3,6$. The windows have zero second jet at their last point, all at or before $s=.315$. The left second jet agrees because the two positions use the identical inlet. The six position-derived jets agree with independent native evaluations at test points to at most $4.89\cdot10^{-15}$. The numerical material clock is the physical $s$ of the parent, with no phase shift or axis translation. The donor's own metric differs from the frozen target in the interior. This test always measures its effect on the chosen torus.

One nonzero combination passed the five selection grids and a sixth independent grid. The largest sampled position change was $2.05672154568\cdot10^{-5}$. The actual field archive is `4c8b85a34fce84243ac1be7a9e72d99cc8b66803f9c65e270be9458baba636cf`, its additional coefficients hash to `c6738a33bbd9ca284131396c2bc06cc17e3d45e9d322bb98435bd61e29d0809c`, and its result hashes to `91d835b1f884b904a9696dbafd7e6617e547c74dd0866297d9c39ccb45cd990e`.

The second correction keeps that entire physical field as its base. On $0\le t\le1/4$ there are $24$ radial spans and cylindrical group indices $0,\ldots,12$ and $32,\ldots,72$, with physical material frequencies $3k$. The correction has zero position, velocity and acceleration at both ends of its support. The $12$ selected steps gave a nonzero full-factor correction. Its selected physical archive is `915d2999fab325ba0e1835b227adc7cd3489a0fc6f02dcb6427725fd45fb89a0`, coefficients `7f50c9e714703474b7cf79707217464d0cebf96340ea6ffde551af1815a3b105`, receipt `9207195e6b8a2a14b3cf6dbe119373565bad80ba04ab20f6de8db322bf54f872`.

| Fixed material observer | Original 96 | Native correction | Local harmonics |
|---|---:|---:|---:|
| Parent training | .001065360061 | .001065275431 | .001038742561 |
| Child training | .001043736454 | .001043656042 | .001042543175 |
| Original common | .001038037559 | .001037933562 | .001024653170 |
| Independent full circle | .001074941794 | .001074875490 | .001039823140 |
| Matched dense latitudes | .001048279601 | .001047024534 | .001041290893 |
| Sixth grid | .001061583905 | .001061543594 | .001041718807 |

Every final numerical geometry violation is zero on those grids. The maximum sampled absolute principal curvature is below $8.312779$ and the smallest sampled toroidal support exceeds $.14896652$. A separate $802$-by-$512$ radial and angular survey still found $.0009597790857$ on $t\ge1/4$, outside this correction. The latter discrepancy can change only through an update extending past the quarter annulus, an end shape change, or a different target.

The inequality proved continuously for the actual $24$- to $48$-span parent and child appears in `2026-11-29-3f95-short-actual-fitted-torus-correlated-gram.md`. The two refinements recorded here have six-grid numerical bounds. Their complete continuous Gram and reach require the additional nonzero physical terms in the field being bounded. The target $10^{-6}$ remains open.

The original source entry points are `scripts/3f95_short_toroidal_native_atoms.py` and `scripts/3f95_short_toroidal_local_harmonics.py`. The local selection used `--kind pairs --radial 24 --high 72 --steps 12 --top 4`. Both read the actual R358 payload `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90` and require the parent archives matching the physical records above.
