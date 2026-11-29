# R150 finite. Actual 128-coordinate mixed inverse and the remaining 65-coordinate WVC Schur operator

Run [46257605746/1](https://github.com/Rogerhu12/math-research-public/actions/runs/46257605746) completed all four disjoint assignments using the [signed original low193 code](../scripts/fourfold_codazzi_finite_signed_low193_energy.py) at SHA256 `e0b555d9f83cce1e8075ba4930a453974a0c14dc32a9e35d19746ef8b1f40413`. The operator and physical data are exactly the [historical WVC hybrid and signed energy contract](../notes/2026-11-29-R150-finite-signed-low193-energy-contract.md): full-family principal speed, repaired centre lower coefficients, true moving root and TF.1 boundaries. It retains the independent low even mean. No MSS flow, U/V frame, old scalar defect, or old failed scientific target was recomputed.

## Complete run and outcomes

Each row contains exactly 356 true physical cells. The counts are positive certified lower bounds for the tested nonmean principal compression starting at $m$. A positive lower is inherited by all smaller principal matrices at larger cutoffs in the same cell.

| Physical cell range | $m=1$ | $m=5$ | $m=9$ | $m=17$ | $m=33,49,65,81,89,96$ each | Minimum $m=33$ lower, hexadecimal |
|---|---:|---:|---:|---:|---:|---|
| $[0,356)$ | 162 | 323 | 356 | 356 | 356 | `0x1.ecb35c58dbfa3p-5` |
| $[356,712)$ | 0 | 240 | 356 | 356 | 356 | `0x1.96fd705b34acfp-5` |
| $[712,1068)$ | 48 | 356 | 356 | 356 | 356 | `0x1.bee3db5426feap-7` |
| $[1068,1424)$ | 275 | 285 | 285 | 285 | 356 | `0x1.31127c528d9f2p-7` |
| Whole $[0,1424)$ | 485 | 1204 | 1353 | 1353 | 1424 | `0x1.31127c528d9f2p-7` |

For clarity on the unproved region, split each shard into consecutive groups of 40, ending with its last 36 cells. The per-group **unpaid** $m=1$ counts are, in chronological order, $(0,0,0,6,36,36,40,40,36)$, $(40,40,40,40,40,40,40,40,36)$, $(40,40,40,40,34,30,30,28,26)$ and $(10,0,0,0,0,0,0,35,36)$. For $m=5$ they are $(0,0,0,0,0,0,0,0,33)$, $(36,34,31,15,0,0,0,0,0)$, all zero in the third shard, then $(0,0,0,0,0,0,0,35,36)$. At $m=9,17$ exactly 35 cells in $[1348,1388)$ and every cell in $[1388,1424)$ were unpaid; all earlier cells passed. The terminal payload identifies worst cells and whole row-chain hashes, while the progress lines give group counts. The identities of individual failures inside a mixed group cannot be recovered from those counts alone.

The nine bordered full193 profiles, in lexicographic $(c,k)$ order from the contract, passed respectively $350,323,323,357,339,323,450,348,323$ cells out of 1424. In particular all nine were unpaid on the entire second shard. No complete full193 coercivity or inverse is claimed from this test. The $m=33$ global worst cell is 1083, with exact outward lower $g=$ `0x1.31127c528d9f2p-7`, greater than $.00931006498749$.

| Shard | Public matching job | SHA256 of the complete UTF-8 decoded job log | SHA256 of the exact scientific JSON on the final message line, no newline | Whole signed per-cell chain |
|---:|---|---|---|---|
| 0 | [141329710959](https://github.com/Rogerhu12/math-research-public/actions/runs/46257605746/job/141329710959) | `7a6a5f5650a38d087c1977ece4a25da8e523de8e0f8da29678af45ed09a1d114` | `514f654bf1728a504b09ae805dfbe1f4cdc9f81647763e05f1194b4ffd3afb90` | `3c414b3fa3c304bbbd10344efe7e2def0a1e142f20c757bb9a24cb2e373c8483` |
| 1 | [141329711059](https://github.com/Rogerhu12/math-research-public/actions/runs/46257605746/job/141329711059) | `8f2a766ae563185e069c1118b509ddc527f04ef47b284fd34a9d6054be3f578f` | `7de19ebeafbe4d5c8dc5637009b49ef58295f8be7cc07d00dd8e51f21da2c5d2` | `dba3905d6a588fcd4fb9065bcef36e6adb12f9d332ad04aafc41efd9d80da017` |
| 2 | [141329710847](https://github.com/Rogerhu12/math-research-public/actions/runs/46257605746/job/141329710847) | `8b5230ec251fd286b8d3fa1147b89f13c96fae8d8d883e01ad56733dc02dc91c` | `2a7c535bfb1a7bc67a29df2263ce3563d03e2b606de7febbbf5f3605e74e8279` | `1f88edca8ae5a3fdafacd6df59e7f5d97313475d25d4aac5f03c7bb0be97ac20` |
| 3 | [141329711064](https://github.com/Rogerhu12/math-research-public/actions/runs/46257605746/job/141329711064) | `c66bc63d3b36578a80bf3c7381565e85f4c4d51f1c5dca8481a5ab5c2d30748a` | `de1419eb989858df41b10101e91e1c5221c96f0c765f0e27f9430bfcb2cf103b` | `5c617ddaf13e5e062acf28dc120484597a1c7cf9bd73591b1b3ddb066ef8898c` |

The scientific checkout is `8901ab490f31958cca3a1f08c21eed676cde94ea`; the event checkout was `0c3b5fdd3d8d33fffc917c13da5ed183e1f8f3fa`. The original manifest whole SHA256 is `fb7f1470d9c7f3ad9463a2135d4864be4f97bac1e89966575423cf3f7496de9d`. The earlier event run 46256637094/1 failed at workflow parsing with zero jobs and no scientific evaluation.

## The eliminated physical block has an actual inverse and both free observations

Let $h$ consist of the raw pairs $33\le j\le96$ (128 coordinates) and $\ell$ of $1\le j\le32$ together with $v_0$ (65 coordinates). For every $f_h\in L^2_r$ the homogeneous separated BVP $w'=A_{hh}w+f_h$, $v_h(a)=0$, $u_h(R)+(13/80)v_h(R)=0$, has a unique $H^1$ solution $w=G_h f_h$. The complete original $H_{hh}\ge gI$ was just proved on every physical interval. The signed energy and the square 64-by-64 finite shooting argument from the contract give
$$
 \|G_h f_h\|_{L^2_r}<228.785\,\|f_h\|_{L^2_r}.
$$
Existence uses finite-dimensional injectivity, not a transfer of positivity to the complementary system. The original weighted observations satisfy
$$
 \|\Theta v_h(R)\|<.422\,\|f_h\|,\qquad
 \|u_h(a)\|<76886\,\|f_h\|.
$$
For the first inequality retain the exact exterior flux $(b(R)-13/40)\|v_h(R)\|^2$ and maximize $2(1.065)X\|f_h\|-gX^2$ over $X=\|w\|$. Since $13/40-b(R)>1/5$ and $\|\Theta\|=(1+16\cdot33^2)^{-5/12}$ on this block, the claimed constant follows. For the second take $d=89/10^7$, entirely inside the true collar. Integration of the fundamental theorem of calculus against the constant density $1/d$ gives
$$
 \|w(a)\|\le [d^{-1/2}+500\sqrt{d/3}]\,\|w\|+\sqrt{d/3}\,\|f_h\|.
$$
The complete original same-operator root generator upper is $62286/125<500$ (full-family principal and the uniform component bounds also contain the repaired $|\delta|=0$ lower terms). Apply the exact $2.13/g$ interior bound before outward rounding. Neither trace estimate prescribes the free observed variable. For nonhomogeneous end data let $P_h(g_a,g_R)$ denote the corresponding homogeneous-equation solution, obtained by the contract's exact lift and $G_h$.

## Exact remaining system, with the full centre feedback retained

In the original hybrid without the additional WJK feedback the complete 65-coordinate equation is
$$
 z'-A_{\ell\ell}z-A_{\ell h}G_h A_{h\ell}z
   =f_\ell+A_{\ell h}(G_h f_h+P_h g).
\tag{1}
$$
Here $z=x_\ell$, $w=G_h(f_h+A_{h\ell}z)+P_h g$, and $g$ denotes both physical high-block ends. The 32 equations $v_{1..32}(a)$, the 32 equations $u_{1..32}(R)+(13/80)v_{1..32}(R)$, and the independent $v_0(R)$ are the remaining low boundary data. Equation (1) is Fredholm of index zero on $H^1_r(\mathbb R^{65})$ with its 65 data slots. Indeed $\partial_r$ with these boundary rows is an isomorphism by elementary integration. Its body corrections factor through the compact embedding of the finite angular $H^1$ radial field into $L^2$, followed by bounded multipliers and the now actual $G_h$. This gives a real reduction of the homogeneous-kernel test, without claiming the reduced kernel is zero.

For the original full WJK term, write $\mathscr F_0=P_{97..160}\mathscr F\,I_{97..160}$. This compression retains the complete composite $\mathscr F$ **between** its input injection and final projection, including both true primitives, their adjoints and the cutoff factors; there is no projection inside the composite. Let $B_h,C_h$ be the raw crossings between the retained $33..96$ block and that active high port. The exact restriction to these 128 low coordinates follows from the degree32 centre and bandwidth64, as in [R137](R137-continuous-signed-centre-and-exact-endpoint-system.md) and its [original assembly](../scripts/fourfold_codazzi_collar_dual_feedback_math.py). The physical $S^{-1}$ on an input is applied before conversion to these raw coordinates, and $S$, both root and exterior observers are applied afterwards. For $b_0=G_h f_h+P_h g$ set $\lambda=\mathscr F_0B_h w$. Eliminating $w$ gives the exact two equations
$$
\begin{split}
 z'-A_{\ell\ell}z-A_{\ell h}G_h A_{h\ell}z-A_{\ell h}G_hC_h\lambda
   &=f_\ell+A_{\ell h} b_0,\\
 \lambda-\mathscr F_0 B_hG_h C_h\lambda-\mathscr F_0 B_hG_h A_{h\ell}z
   &=\mathscr F_0 B_h b_0 .
\end{split}\tag{2}
$$
Conversely, any solution of (2) and the 65 genuine low boundary equations gives $w=b_0+G_h(A_{h\ell}z+C_h\lambda)$ and hence the original equation and every original boundary row. The seven physical inputs and the two actual right sides remain independent. Neither the evaluation of a source norm nor cancellation of a high term replaces the second line of (2). The full physical derivative at nonzero $\delta$ and its unbounded tail use their separately proved actual-family results.
