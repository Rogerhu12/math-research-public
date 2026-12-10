# True angular cap supports, curvature and offset comparisons

[R1618](../results/R1618-the-complete-cosine-polar-cap-movie-has-reach-greater-than-04081.md) uses the fixed R1600 material and metric. The exact sources are reconstructed by the [retained runner](../scripts/r1614/sources.py) with the [extended literal map](../scripts/r1614/physical_sources.json). Every source is subject to its full original Git identity check. Set `SCIENCE_INPUT` to the listed case and run `python sources.py NAME`. Use `--verify` for source-only identity checks or `NAME --emit PATH` for original standalone files. Native interval runs used python-flint 0.8.0 with Python 3.12. The first spatial-affine support pilot also used NumPy 2.2.6.

| Native source | Original Git blob | Bytes |
|---|---|---:|
| `affine_rim_pilot` | `b2f93297aca9b2ed47888c253a6459a713e61219` | 18868 |
| `affine_rim_every_time` | `db21aa023e657d8c7bdaff75c6775ee8285890bb` | 19682 |
| `external_offset_support` | `7615bd5ca99024513e0ed9102aec182d59f7a963` | 20691 |
| `two_parameter_reach` | `8eff2446bef909e9ba8f55d1b2706271fbf99b56` | 12967 |
| `tight_angular_forcing` | `79448a70260983f73f2f200d2eebf35d19632685` | 19642 |
| `outermost_phase_reach` | `85d188126b308683b7a3891a30f3a5ceed29edc8` | 13007 |

## True cosine-cap estimates

The first finite pilot used 17 amplitudes and 384 or 768 rim marks. It used the initial incorrect polynomial sign when converting R1610's inward data to an outward normal. Its zero-amplitude full-turn discrepancy was .0616683 radians and its tangent rescaling is not a physical proof. Both unchanged outputs are retained by identity below. Corrected interval results use the full outward sign, do not rescale turning, and require the physical full-turn enclosure to contain $2\pi$ on every time cell.

| Task and input | Run | Job | Returned physical quantity | Output SHA-256 |
|---|---:|---:|---|---|
| affine_rim_pilot 768 | 48594283452 | 149322422304 | Wrong outward sign detected by closure, no true cap estimate | `24f249ffd63a9ceea5accf979f26f95056a7799292d188e68db09012773df817` |
| affine_rim_pilot 384 | 48594283452 | 149322423091 | Wrong outward sign detected by closure, no true cap estimate | `04dcbbb77679d96a91910465794defeae8c0541ba39ce659963618e77ae58bec` |
| affine_rim_every_time 0 | 48595961653 | 149328550379 | 4608 certified boxes, $T<1.900861$ | `ef355d6932496141b9085dc4036d68beaa2f25585b4eadbbc824654c04e6bde6` |
| affine_rim_every_time 1 | 48595961653 | 149328550350 | 4608 certified boxes, $T<2.033227$ | `72ce94cae8ffcd5161afe70583b912b04b7637e7f30f1727e7d84d8c089f5d8e` |
| affine_rim_every_time 2 | 48595961653 | 149328550858 | 4608 certified boxes, $T<2.205821$ | `1b202245e05ef4a6f8b8fa7600d05368849d2dedb5ae7d3bf377bc086a68f2cf` |
| affine_rim_every_time 3 | 48595961653 | 149328550362 | 4608 certified boxes, $T<2.30388$ | `9bc01013c74cdc0f878f14a8e9b2970893183fa9f63c36791756536dfa95c8c7` |
| affine_rim_every_time 4 | 48595961653 | 149328550716 | 4608 certified boxes, $T<2.418797$ | `b5a184dcc34c0f0c1ababb25e6cff9decfe8f38bfc5e81fe338900be58377487` |
| affine_rim_every_time 5 | 48595961653 | 149328550110 | 4608 certified boxes, $T<2.448285$ | `c7a309a4833cdaeabf507ef4192f26406b68665708079c0d17e586c6ced14887` |
| affine_rim_every_time 6 | 48595961653 | 149328550610 | 4608 certified boxes, $T<2.450063$ | `7836afb6afe6ab38e9c5c17c9279c5a4676d6be8f1483b947cb8a2633c6ee0cb` |

## Offset supports of the complete cap

The offset sign is relative to the normal with positive shape in the reflected physical height coordinate. Each source case uses 12 compact time intervals, 160 material quarter-angle segments and 24 horizontal-azimuth intervals per quadrant. The two coordinate-axis and diagonal directions are also evaluated separately. The upper signed heights, projected radii and intervals for these three supports are computed on the true cap offset, using only its reconstructed spatial edge as proved in R1618. The support numbers use the mean material boundary height as zero. They must be transformed through the actual rigid pose when testing another patch.

| Input interval index | Run | Job | Signed offsets | Output SHA-256 |
|---|---:|---:|---|---|
| 0 | 48597137467 | 149332797246 | $-.329,0,+.329$ | `c4a2f7a400c406033337050081b811a650c50c15b543411a2d2900cdac51619a` |
| 1 | 48597137467 | 149332797458 | $-.329,0,+.329$ | `75362f1c94516a8c2fff211dc3754df2769e3a6c678c81f372cc8d905a80842b` |
| 2 | 48597137467 | 149332796585 | $-.329,0,+.329$ | `f3cafc2266504f121b8dddc2bdac318fa7ed353d67ed28dc994ca92fbaf75573` |
| 3 | 48597137467 | 149332797397 | $-.329,0,+.329$ | `5d0a34b8e291fba2e314791d69087769fb6bca736fbb1d9b16d9523a88c5cc57` |
| 4 | 48597137467 | 149332797438 | $-.329,0,+.329$ | `e09a1edcd4021fba14e28b30db4aea5b3f347d111c3a0d3c208a48cd9fc56056` |
| 5 | 48597137467 | 149332797657 | $-.329,0,+.329$ | `6b05fa3de88c3340ef935aec2122e18ddcacefcf75eb0dc0ecd4b1a4612430e2` |
| 6 | 48597137467 | 149332797454 | $-.329,0,+.329$ | `93aaf755be25dc2e671699a4d1c5f683ae9d9a0c3e3e9345ae769acbbeccc79f` |

## Independently rotating both height modes

The `two_parameter_reach` source measures the entire disk of relative orientations of $a\cos2q+b_1\sin2q$ at the indicated radial amplitudes. It uses the actual full-disk normal enclosure from R1610 run 48582281121, job 149279005084, with its conservative scale factor in $[.96213,1.04387]$. The old raw output SHA-256 is `d3f16814af15a58f31148efaabfe58ae3fc7c28eeff784cb11b782d4103148fc`. Each of the eight new cases covers six radius intervals, 64 material angle intervals and 128 independent relative phases. Input index $j$ means $je/8\le\sqrt{a^2+b_1^2}\le(j+1)e/8$, $e=.332$. The angular-coefficient bounds of R1614 at squared gradient $s_0=.438086$ extend to $s_1=.477697$ as $a_1=.12(2s_1/s_0-1)$ and $b_1=.22\sqrt{s_1/s_0}$. This follows by rescaling a candidate covector in the quadratic and linear forcing expressions respectively; the zero covector bounds the constant term.

| Radius index | Run | Job | Full-phase trace upper bound | Output SHA-256 |
|---|---:|---:|---|---|
| 0 | 48598170836 | 149336568896 | $2.033844$ | `52dbab111c685f6a57936e63ade2d04b75a6ffe96d78d6c5fc586e39e2837397` |
| 1 | 48598170836 | 149336568988 | $2.118627$ | `840a87092a158d4b53bbb36f47bda1faf1a282696c910871038fd1f759d3e098` |
| 2 | 48598170836 | 149336569030 | $2.218508$ | `dc19402d1be0ee4d7c2372e229d5e8fcb9b39976b70a354a3dea893e7106137c` |
| 3 | 48598170836 | 149336568854 | $2.335365$ | `dfd42e00ba100f0c16dddc9cbde3bc49f8e56c6bf41920663f7d53966515c581` |
| 4 | 48598170836 | 149336568879 | $2.479312$ | `f4bc58245b6ffcef851eaa6efd7a3860fdb3b8215a3c2e23d6ffc6d990a07cef` |
| 5 | 48598170836 | 149336568950 | $2.654094$ | `05ef2225fe7f530405865ee25da6c733a8eda17680813269a566200fc6e3847e` |
| 6 | 48598170836 | 149336568838 | $2.866703$ | `2e55ad87af418f8a9689b9cc1165252b6f4d8cdb1dd86d08379dd817717d6b3b` |
| 7 | 48598170836 | 149336569140 | $3.126874$ (initial target missed) | `4475871899d461730ddca1f7086e94dc9cd7cc956c1592667d11684865b13b57` |

The first seven entire radial layers clear the target with these constants. The last layer completes its original full calculation with an insufficient trace upper bound. No case excludes the underlying true solutions. Separate forcing refinements preserve this original outcome and do not replace any of its eight returns.

## Tighter true forcing and the outstanding outermost layer

The tighter run verifies the two physical coefficients .045 and .085 on the original complete material disk at squared gradient .438086. Both Cartesian compact bands and the entire ray are tested without repeating the intrinsic-curvature proof. The separately charged outermost-radius source uses those bounds after their stated rescaling to the larger two-parameter gradient range.

| Input | Run | Job | Bound or scope | Output SHA-256 |
|---|---:|---:|---|---|
| tight_angular_forcing cart_7_8 | 48598861281 | 149339087670 | Both coefficient bounds on this entire domain | `406d705999f47d642dd2c3124257de2826cc29d171b74cd3d86048ac8bd3dd24` |
| tight_angular_forcing cart_9_10 | 48598861281 | 149339088108 | Both coefficient bounds on this entire domain | `5581bc7d582bd76d40b4e604ba366b6938e18fae973f33ac7a04fe728dca8376` |
| tight_angular_forcing polar_4_5 | 48598861281 | 149339088121 | Both coefficient bounds on this entire domain | `9109a7b1895d699b6c8b87752e3707e9ef62a145823408d0012df6bb4731947b` |
| tight_angular_forcing cart_6_7 | 48598861281 | 149339088131 | Both coefficient bounds on this entire domain | `e9584f81cdd1032ff4ef5922cee24cf4c04a6d5d7aaab8c15902d39e78ad5ef9` |
| tight_angular_forcing ray | 48598861281 | 149339088252 | Both coefficient bounds on this entire domain | `f30fe9597e3bd8ff163be1588371cca727dd1c69a119fc6b5364cb0a738f4138` |
| tight_angular_forcing cart_8_9 | 48598861281 | 149339088259 | Both coefficient bounds on this entire domain | `073114c8bc41e02bc6a7693a79d8a4971aefeef958ac6bf780640c03f6f6da21` |
| tight_angular_forcing polar_5_6 | 48598861281 | 149339088432 | Both coefficient bounds on this entire domain | `2719ce9b66c2ccb30ef12140b6eca24f3c51fa32a5268cb063a56de9a867934c` |
| outermost_phase_reach 7 | 48598918273 | 149339294775 | 49,152 full outer-layer boxes, $T<2.558472$ | `252c07da2cb34d3a30503239dd188afb869d3a69c1ce79410c752ef960301840` |

All seven actual forcing components passed, so the last estimate is unconditional on this fixed cap. It covers the full constant-amplitude rotation to the nonplanar reflected terminal. The separate longer R1614 original compact-polynomial calculation on $8\le x\le10$ remains accountable to its own original job 149304356143; the complete cap intrinsic comparison already includes its independently certified Cartesian coverage.
