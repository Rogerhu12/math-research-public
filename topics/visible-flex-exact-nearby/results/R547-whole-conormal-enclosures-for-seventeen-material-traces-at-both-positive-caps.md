# R547. Complete conormal enclosures for seventeen material traces at both positive caps

On each of the two [R540 media](R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md), let $\Lambda_e$ be the full raw Dirichlet-to-Neumann graph at the southern or northern turning circle. It includes the entire positive annulus, the true regular inner polar cap and its raw interface. Take physical material measure $d\theta/(2\pi)$. For each of the seventeen incident material heights $h_j$, $8\le j\le24$, this result encloses the complete distribution $\Lambda_e h_j$. The incidence is specified by the finite material wave design below. The orders $10,13$ use exactly the previously defined R543 heights.

Let $p^\circ_j$ denote the outward compact trial conormal. For every material test trace $g$ of Sobolev class $H^{1/3}$,
$$
 |\langle\Lambda_e h_j-p^\circ_j,g\rangle|
 \le R_{ej} G_e(g)+D_{ej}\|g\|_2 .
$$
One may take $G_e(g)^2=\mathcal E_e(P_g,P_g)-\langle B_f g,g\rangle$ for any extension $P_g$ vanishing at the old polar cut. An explicit Fourier bound valid for every $g$ appears below. The table rounds every upper bound outward.

| Material design order | South $R$ | South $D$ | North $R$ | North $D$ |
|---:|---:|---:|---:|---:|
| 8 | 0.008572 | 0.067090 | 0.013389 | 0.109726 |
| 9 | 0.010059 | 0.080415 | 0.014805 | 0.125772 |
| 10 | 0.011652 | 0.094645 | 0.016413 | 0.143169 |
| 11 | 0.013311 | 0.109593 | 0.018108 | 0.161518 |
| 12 | 0.015011 | 0.125110 | 0.019857 | 0.180669 |
| 13 | 0.016731 | 0.141083 | 0.021651 | 0.200573 |
| 14 | 0.018458 | 0.157423 | 0.023488 | 0.221213 |
| 15 | 0.020181 | 0.174057 | 0.025370 | 0.242585 |
| 16 | 0.021890 | 0.190924 | 0.027299 | 0.264686 |
| 17 | 0.023580 | 0.207981 | 0.029287 | 0.287536 |
| 18 | 0.025245 | 0.225198 | 0.031408 | 0.311409 |
| 19 | 0.026883 | 0.242553 | 0.034109 | 0.338380 |
| 20 | 0.028491 | 0.260030 | 0.039275 | 0.377832 |
| 21 | 0.030069 | 0.277622 | 0.051958 | 0.455151 |
| 22 | 0.031617 | 0.295330 | 0.084275 | 0.631243 |
| 23 | 0.033136 | 0.313158 | 0.163105 | 1.040903 |
| 24 | 0.034628 | 0.331113 | 0.339703 | 1.934044 |

The two complete real raw matrices on the actual $10,13$ heights satisfy the following enclosures. Each directed cross entry lies in the displayed cross interval. No symmetry of the raw DN map is assumed.

| Physical cap | $\langle\Lambda h_{10},h_{10}\rangle$ | Both $10,13$ cross entries | $\langle\Lambda h_{13},h_{13}\rangle$ |
|---|---:|---:|---:|
| South | $(.276185711,.276471321)$ | $(-.000216218,.000193737)$ | $(.276323667,.276912271)$ |
| North | $(.259756766,.260316888)$ | $(-.000206997,.000531677)$ | $(.251154436,.252128707)$ |

In the same outward convention the old prescribed material momenta have diagonal pairings $(.305922913,.303157330)$ in the south and $(.407031435,.388053674)$ in the north, each within $10^{-9}$. In particular the old diagonal exceeds the actual one by more than $.0294515,.0262450$ south and $.1467145,.1359249$ north. These strict differences concern the endpoint graphs. [R543](R543-a-certified-order-ten-material-wronskian-on-both-moderate-shell-candidates.md) still gives the interior Wronskian on its prescribed height-and-momentum data. A complete polar-to-polar Wronskian must propagate the changed momenta and account for both endpoint errors.

## Material data and signed verification

The cap medium is $v_b+q_m$ with $m=3,7$ and the fixed metric $g_b$ throughout each positive cap. The negative-only controls in R540 vanish here. The physical base has state SHA256
~~~text
27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203
~~~
At each exact root, take the adjoining cubic Hermite extension of the two recorded material Cauchy rows. The [input generator](../notes/r508_physical_material_integral/finite_cap_wave_inputs.py) uses the original $1536$ design points, $268$ retained angular orders and original design shift, and needs only the first Runge–Kutta step. The [input comparison](../notes/r508_physical_material_integral/finite_cap_port_comparison.py) checks the first two rows against both old northern prefix hashes. For the two southern waves the [streamed hash check](../notes/r508_physical_material_integral/finite_cap_wave_prefix.py) reproduced the original complete R543 file hashes and extracted the new prefix hashes. The original-hash and prefix pairs are in the [short observations](../notes/r508_physical_material_integral/finite_cap_complete_observations.json). For all seventeen inputs the comparator reads the complete cubic at the physical root, including possible roundoff differences between the chosen wave data and the independently generated low incident trace in the cap file.

Write $\sigma=-1,+1$ for the two caps with $t=\sigma(\tau-\tau_e)$ increasing toward the pole. The compact trial extends the retained height on angular orders $0,\ldots,64$. Its flux numerator $L_j$ has orders through $144$, and $p^\circ_j=-L_j(0)/(w^2W_b^{3/2})$. The frozen physical flux is the same when transferring to either actual cap. The [paired residual bounds](../notes/2026-12-07-e68bc6c3-R543-positive-cap-paired-residuals.md) use [R542 coercivity](R542-complete-positive-cap-coercivity-at-both-physical-double-locks.md) and the [complete R544 raw interface](R544-the-complete-raw-polar-graphs-at-both-moderate-double-locks.md). They include all radial and angular intermediate modes of both forward and adjoint responses. They give a strong distributional observable with arbitrary output tests, using a weaker norm on the error than a pointwise or $L^2$ output error.

Run 47753928083 constructed both cap trials at checkout 6eb3b3f1b4d515849c297d610892e5b99b2358fc. The [continuous verifier](../notes/r508_physical_material_integral/verified_finite_cap_trial.py) covered all $910$ southern and $4241$ northern joint closed cells at $2048$ angular quadrature points, enclosing the entire angular tail and every interval between radial nodes. All 34 columns include the transferred $q_m$ coefficients. The table uses the actual computed residual integrals and adds the energy and $L^2$ fees for the complete physical height minus its stored compact-trial input. This last energy fee reaches $.057125$ in the northern order $24$ column. Its full conormal enclosure is substantially wider than those of orders $10$ and $13$.

For the signed entries start with the compact bilinear energy pair and add $\bar R_i\bar R_j/(1-\delta_e)$, where $\bar R$ denotes the original compact zero-test residual. The energy cost of replacing a compact trace by its full trace is at most $G(e_i)G(h_j^L)+G(h_i^L)G(e_j)+G(e_i)G(e_j)$, plus the three analogous $L^2$ terms multiplied by $1.72$. Here $e_i=h_i-h_i^L$ and $G(h_i^L)^2\le\mathcal E_e(U_i,U_i)+1.72\|h_i^L\|_2^2$ uses the compact trial itself. The [rational assembler](../notes/r508_physical_material_integral/finite_cap_paired_summary.py) uses upward square roots and both signed endpoints. The observations also include the full material $L^2$ distances from the proposed flux center to the old momenta. The third coefficient reported by the assembler is the coefficient of $\|g\|_2$ when comparing to the old momentum instead.

## An explicit material $H^{-1/3}$ norm for the whole output

For the same $G_e$ one may use a linear extension satisfying, with true Fourier frequencies $n$ in physical $\theta$,
$$
 \begin{aligned}
 G_S(g)^2&\le\sum_n(276+68|n|^{2/3})|\widehat g_n|^2,\\
 G_N(g)^2&\le\sum_n(92+38|n|^{2/3})|\widehat g_n|^2 .
 \end{aligned}
$$
In the threefold subspace these frequencies are multiples of three. The constant mode is included.

To see this, use the first $T=.02$ of each positive cap. Write $F_t(x)$ for the forward material flow of the drift $c=\sigma M/b$ from the turning circle, and $J_t=\partial_x F_t$. With $H=\sigma(uB_{ss}/B_{\theta\theta}+Fv_\tau/(B_{\theta\theta}W))$ the exact transport identities are
$$
 AJ_t=\frac{Q_e(x)e^{\int_0^tH}}{wW},\qquad
 \frac{D}{J_t}=\frac{e^{-\int_0^tH}}{wW Q_e(x)} .
$$
They follow directly from $QJ_t=Q_e\exp\int H$ and $Q=wb/\sqrt W$. The [root density enclosures](../notes/2026-12-07-e68bc6c3-R515-physical-turning-density-derivatives-receipt.json) contain $c_{\rm lock}=0$. The R542 changes of $b,W$ give $.7053<Q_e<2.2191$ south and $.7416<Q_e<1.1147$ north. The [turning radii](../notes/2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json) imply $1<w_S<1.01$ and $1.54<w_N<1.61$. Use $|H|<21.01$, $|u|\le1$, $W>.63156$, $w\ge w_e e^{-T}$ to bound $(AJ_t,D/J_t)$ by $(5.48,3.50)$ south and $(1.79,2.17)$ north. Also $-VJ_t<.001$ on both collars since $k\ge0$, $|F|<2.013\,10^{-8}$ and $J_t=Q_e e^{\int H}/Q$. The [true positive-side root germ](../notes/2026-12-07-e68bc6c3-R525-langer-germs-receipt.json) bounds $k/t$ by $20.66,2.322$ through $.0005$. From $.0005$ to $.02$, $k=w^2K\le2.477w_e^2e^{.04}$. Thus $k\le K_1t$ throughout with $K_1=5300,14000$ respectively.

Set $P_g(t,F_t(x))=\sum_n\widehat g_n e^{inx}(1-t/\ell_n)_+$, with $\ell_n=\min(T,\lambda |n|^{-2/3})$, $\ell_0=T$, and $\lambda=.12,.071$ on the respective caps. The material transport derivative of this function differentiates only the radial factor. Changing variables to $x$ before applying Parseval bounds its excess energy by the sum of $|\widehat g_n|^2$ times
$$
 \frac{\sup AJ_t}{\ell_n}+
 \frac{K_1\sup (D/J_t)}{12} n^2\ell_n^2 +.001\,\ell_n/3+1.72 .
$$
The first two Fourier bounds follow by $\ell_n^{-1}\le T^{-1}+|n|^{2/3}/\lambda$. Density extends the estimate from finite sums to all $H^{1/3}$ traces.


## Propagation on the compact flux centers

The four order-ten and order-thirteen waves with the polar-corrected material momenta now have a complete central determinant in $[.006724247,.012094873]$ on either R540 medium. Adding the signed raw cap tests on the opposite trial heights gives an intermediate determinant in $[.006456320,.012392375]$. The full matching matrix also contains the two cap errors paired with the opposite body errors and the propagated product of the cap errors. [Complete signed polar tests](../notes/2026-12-07-e68bc6c3-R547-opposite-wave-pairs.md) · [Continuous central propagation](../notes/2026-12-07-e68bc6c3-R547-corrected-central-wave.md)


## Strong conormal errors and the complete critical map

For these same four incident waves the material $L^2$ error of the full conormal is below $.00260821,.00362170$ south and $.00188200,.00207145$ north, in order 10,13. A separate two-root estimate gives $\|T_{12}\|_{L^2\to L^2}<108227$, with the mean and every intermediate frequency included. The resulting simple product estimate is wider than the determinant margin. [Strong conormals](../notes/2026-12-07-e68bc6c3-R547-strong-polar-conormals.md) · [Two-root critical transfer](../notes/2026-12-07-e68bc6c3-R547-critical-l2-propagation.md)
