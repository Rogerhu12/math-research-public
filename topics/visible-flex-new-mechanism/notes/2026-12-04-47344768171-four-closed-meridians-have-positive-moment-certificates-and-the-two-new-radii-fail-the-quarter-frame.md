# Four meridians have certified positive closing weights and the two selected radii fail the quarter-frame test

Run 47344768171, job 145081470370, completed at trigger `04bc04b4896c2016396b2316d0b645af1c1a8922`. It restored the two coefficient files from run 47343132361. Both physical meridian pairs retain their lengths, prescribed headings and finite native shoulder endpoints. The figures below distinguish the exact weight solutions from the subsequent numerical radius and frame measurements.

## Endpoint certificates

For each meridian the four unknown positive weights set the two end-region arclengths and both Cartesian displacements. A seven-point positive Newton–Cotes formula integrates each cubic basis times its polynomial heading exactly. Enclosing the sine and cosine about this weighted mean then costs at most one eighth of the square of the cell's angular span. The interval preconditioned four-by-four system proves a relative error below one for every positive component.

| Pair and meridian | Relative component radius | Lower bound on the smallest closing weight |
| --- | ---: | ---: |
| 1, 1 | 0.01247133 | 6.24774045 |
| 1, 2 | 0.01292345 | 1.13843852 |
| 2, 1 | 0.00767806 | 14.27377215 |
| 2, 2 | 0.00597264 | 0.96342255 |

Each certificate closed on the first two subdivisions. This proves existence of positive exact corrections for the saved, finite boundary data. The frame measurements use the saved floating-point coefficients.

## Physical radius and quarter frames

Use $U(s)=\min(s,P_j+v_j(R-s))$ and $-P''=U\min(n_0,n_1)w$. The same nonnegative piecewise linear $w$ acts on both meridians. The two radial moments fix the target values of $P$ and its first derivative. Each pair received two linear programs, one for the two meridional shape bounds and one also including the first normal-column condition. The former had zero working excess for each pair. The latter had working slack 6.72840069 and 6.75881237. The choice between these two field seeds used their measured physical frame scores.

| Pair | Held layout | Largest two transverse curvatures | Chord excess | Two-column excess | Spin excess | Four-column excess |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 1 | 421 | 4.1153808, 4.0147458 | -0.0855711 | 1.5761738 | 1.2786899 | 1.8381318 |
| 1 | 635 | 4.1153801, 4.0147444 | -0.0855725 | 1.5761663 | 1.2786905 | 1.8381246 |
| 2 | 421 | 4.0400000, 4.0400005 | -0.0855803 | 1.5701165 | 1.1322847 | 1.8309478 |
| 2 | 635 | 4.0400000, 4.0400005 | -0.0855803 | 1.5701167 | 1.1322847 | 1.8309480 |

The finer layouts place the four-column peaks at $s=1.5618560760$ and $1.5477209536$, respectively. The associated positive-curvature budgets were 4.005 and 4.04. The two shapes had previously exceeded ten thousand under the first candidate radius. Both new radius selections still fail the finite four-column test by more than 1.83. These findings apply to these radius fields. They leave the existence question for other radii or different meridians open.

Both layouts read exactly the same stored $w$ for their primary measurements. The larger absolute residual of the two integral moments was 4.02286e-6, 2.49654e-6, 2.01443e-7, 3.22164e-7, in table order. The two-pivot quadrature-specific corrections were recorded separately.

The runner solved three further linearized programs per pair, with trust radii 0.92, 0.322 and 0.1127 and five amplitudes per program. All thirty evaluated steps were rejected. At each pose the five actual objective values agreed between the three trust radii to about $10^{-15}$. The archived direction files have distinct byte hashes. We count six executed solves, thirty evaluations and zero accepted changes, with no evidence of a second materially different response at either pose. This ends these radius-only attempts on the two saved shapes.

## Reproduction

The two input object SHA-256 digests are `5a7c8f9fcfcdad9506eed5ce4f5596dbdcbe672666fbcf501fc74741a7c2ca2b` and `b706344e7f7056a46eae4670f5a8433d36d4059879021a8da87a814272fc71ac`. The core, entry, configuration and workflow Git blobs are `1d30f2b1f82c234d1703285398391cb9b8e4fc32`, `471444122ca1ae05ceaa296098d5e626e8c491b6`, `780c0b8723334a0d036bd2d069aff16e293be1b1` and `2b7899480ab7a6a7207680052ddfbc143fea6d26`.

| Held field | Bytes | SHA-256 |
| --- | ---: | --- |
| `both-real-meridians-and-one-physical-radius-on-held-stations-0-0.npz` | 152350 | `1376daabcb6986214de5b91ba16bd1cbfae48f6a277dee3767dfe69edb2bacd6` |
| `both-real-meridians-and-one-physical-radius-on-held-stations-0-1.npz` | 191388 | `8639a325cdabcb84db577b289afc23a63c86b6a6deca25422dfe69005b35d844` |
| `both-real-meridians-and-one-physical-radius-on-held-stations-1-0.npz` | 152307 | `2062d70448ebf6165d242d9c3997422531f3df2273556b70bbd61d7b9b418893` |
| `both-real-meridians-and-one-physical-radius-on-held-stations-1-1.npz` | 191096 | `c85c16443f3c23018c1be3ff3036f36c35ba910ebc6f559011244ed0bc8f9f36` |

The archive is artifact 15847109563, 705652 bytes, SHA-256 `d6b36fc774ffbcf5c25e739bf8b9e3d2bb374798f71438147663102fe0c298e2`. The 16891-byte summary has SHA-256 `ab6329e7138b436d62ff9421dafe2ccbbd0015c37dd8f2d28f58e369b189643c`. The outer wall time was 6.542707526 s, including imports and the 5.799342415 s inner computation. Previous arc selection, previous speed fits and the old radius optimizations were not rerun.
