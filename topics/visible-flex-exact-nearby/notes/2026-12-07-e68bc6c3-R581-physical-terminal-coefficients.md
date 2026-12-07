# Physical Fourier coefficients for the 355-mode meridian system

**Proved at the R497 reference field.** For the scalar principal coefficient
$D=B_{\theta\theta}/W^{3/2}$, every meridian time in
$[4.9485,4.9495]$ satisfies
$$
 .00010481070<\sum_{j=97}^{708}|\widehat D_j|<.00010512937 .
$$
Here $\phi=3\theta$ and the hat uses complex Fourier coefficients, normalized
by the circle length. The corresponding sum for
$-2[w^2(B_{\tau\tau}+B_{\theta\theta})+2kv]/W^{3/2}$ is
between .00022588593 and .00022819710. These frequencies occur in products
of physical modes $0,\ldots,354$.

The local checker uses the exact endpoint-jet field, the two integrated
moment corrections and all its physical angular derivatives. The R498
southern Q160 root differs from the dyadic starting time by less than
$4.37\,10^{-16}$. The initial log-radius padding $3\,10^{-15}$ covers
transport to this time. Integrate $u=(\log w)'$ with the R487 directed
sixth-degree metric coefficients on their own smooth pieces. The 495
closed steps to 4.975 give $1.043438457865750<w<1.043438457865765$ there.
The three common scalar/metric elements covering the displayed subinterval
use outward cubic models in their normalized local time.

At 4096 physical angles the Möbius pullback and its first two derivatives
use Q160 roots of unity. On the material strip .017 the Möbius argument lies
in the balanced strip .045 of R496. For a symbol bounded there by $M$ the
alias per retained coefficient is at most
$M(e^{-.017(4096-j)}+e^{-.017(4096+j)})/(1-e^{-.017\,4096})$,
hence below $9.692\,10^{-26}M$ for $0\le j\le708$.
For the compressed multiplication matrix the pointwise spatial remainder
acts on the exact grid isometry with norm at most its supremum.
Radix-two FFT roundoff on the four polynomial coefficients costs at most
$54\cdot 128\cdot 2^{-53}\cdot13$ times the sum of their grid suprema,
by the unitary butterfly bound followed by Cauchy–Schwarz on the retained
signed modes. The full compression error for $D$ is below $4.169\,10^{-11}$
on the displayed interval. Over the whole interval [4.925,4.975], 1156
closed children of 136 common parents give $9.04015\\,10^{-5}<\\sum_{97}^{708}|\\widehat D_j|<.0001067410$
at every time and a $D$ compression error below $6.611\\,10^{-10}$. Angular
derivatives in a weak row apply after this multiplier bound.

Reproduce with `r508_physical_material_integral/material_terminal_local_metric.mjs`
(meta, R498 narrow physical turning means receipt, clock output, 4.925,
4.975), then `material_terminal_slab.py AREA CLOCK --left 4.9485 --right
4.9495`. The coefficient and Fourier check in run 47915678981, job
146964764574, additionally examined 81 individual times and all eight
symbols through order 708. All 97 earlier enclosures overlap at those times.

**Numerical evidence for the bordered terminal matrix.** On the same input,
jobs 146964764976 and 146964765046 condensed the two physical trace
directions, all 355 angular coordinates and the two border parameters.
The least singular values on 1362 and 2605 quadratic radial elements are
$6.37302509\,10^{-5}$ and $.000225059681$. The field-only values are
$7.60870694\,10^{-6}$ and $2.55292629\,10^{-6}$. A continuous radial
gap still requires error control for the complete terminal matrix and the
actual boundary graphs. These designs use the R581 reference form and principal polar comparison.

**The frozen border on a complete time interval.** The same calculation
now includes the eighth multiplier $w^2\sqrt W\,\chi\tanh(H-H_0)
(-A/2\operatorname{ref})/v^2$. The hat interpolation was convolved in
the meridian variable with the original positive kernel of radius .002.
The largest participating absolute slope bounds $H'$. For derivatives
two through four, sum the participating absolute slope jumps and multiply
by upper bounds for the kernel, its first derivative and its second
derivative. If the resulting bounds are $h_1,\ldots,h_4$, one fourth
derivative bound for $\tanh(H-H_0)$ is
$24h_1^4+36h_1^2h_2+6h_2^2+8h_1h_3+h_4$. Four enclosed evaluations at
normalized times $-1,-1/2,1/2,1$ produce a cubic interpolant. Its uniform
error is bounded by this fourth-derivative bound times the physical
half-width to the fourth power divided by 24. Multiplication by the actual
smooth cutoff and the other enclosed Taylor factors follows interpolation.

From the exact southern cut $\log w=-4$, directed integration gives 9611
closed metric intervals on the complete annulus, ending at
11.969690529955187. On the three common cells covering [4.9485,4.9495],
the compressed border multiplier error, including omitted stored Fourier
coefficients, is below $5.809\,10^{-8}$. For reproduction the clock SHA256
is `279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a`.
Use the same slab command with `--kw --uniform-goal 1e-7 --bank rows.bin
--cone cones.ndjson`. The binary header is `MTERM001` plus two bytes
(channel and coefficient counts). Each row begins with little-endian
binary64 interval endpoints and eight operator errors. Each channel then
has four sequences, each with a little-endian uint16 length followed by
that many binary64 Fourier coefficients. Half-spectrum truncation is
charged twice to the corresponding operator error. The full-domain
sharded calculation uses the same schema.

Run 47927124421 completed all 24 parts. The clock covers the full closed
annulus. Its 9611 metric intervals produce 9613 parents after the scalar
moment switches and 9659 accepted time cells. The eight errors in stored
multiplication-operator norm, maximized over all cells, are bounded by
$(2.946\,10^{-7},1.493\,10^{-8},3.086\,10^{-7},9.416\,10^{-7},
2.319\,10^{-8},2.719\,10^{-6},1.903\,10^{-7},.164107)$.
The last cost is largest near the cutoff. Each archive carries the signed
centers, its individual accepted row costs and their SHA256 digest.

For a radial polynomial test and trial of degree $p$, split the element at
all their bank endpoints and at the quadratic control coefficient clock.
On each intersection the degree of the form integrand is at most $2p+5$,
including the two metric factors. A Gauss rule of order $p+3$ integrates
that polynomial in exact arithmetic. The design consumer forms Legendre
moments through $2p$ and applies them to all endpoint and internal basis
functions. Its floating-point terminal outputs are numerical diagnostics.
For the frozen border it uses the earlier enclosed modes $0\ldots96$
and the new bank above 96. In the dual material norm the upper-frequency
remainder of a cell with multiplier error $e$ has squared cost at most
$|I|e^2/(1+9\cdot97^2)$. The lower-frequency component uses the individual
quadratic coefficient radii on the original clock.

### Local refinement of the frozen column

Write σ=.002, let κ_σ be the mass-one density proportional to (1−(s/σ)^2)^8 on its support, and set S(x)=(κ_σ*x_+)(x). A nodal linear spline convolved with this density equals the original spline plus the sum of its slope jumps times S(−|t−t_i|). The added function vanishes when |t−t_i|≥σ. Inside its support put u=(1−|t−t_i|/σ)/2. Substitution in the integral of the positive part gives

\[
 S(-|t-t_i|)=437580\,\sigma u^{10}\sum_{j=0}^8
 \frac{(-1)^j{8\choose j}u^j}{(9+j)(10+j)}.
\]

The source splits only rejected old eighth-column cells at the spline knots, their two σ-translates and the smooth cutoff endpoints. It evaluates this polynomial with cubic time models and directed remainders, retaining each unchanged accepted old row. At a rounded support endpoint the discarded or extended polynomial on a length below 1e-14 contributes below 1e-104 per unit jump. At real time the fourth derivative of tanh is (16T−24T^3)(1−T^2), T=tanh x, and has absolute value at most 16. The ordinary scalar Taylor remainder thus contributes (16/24)|ΔH|^4. Multiplication by the original radial cutoff and by the actual positive field factor yields four time coefficients for the Fourier calculation.

Use the normalized 4096-point angular scalar product. The discrete Fourier transform preserves that norm before restriction to physical modes 97 through 354. Consequently each time row with angular pointwise error e costs at most e in the angular normalized L² norm, in addition to the transform error and the analytic alias bound already included in the reported row radius. If ℓ_i are the time lengths, the high part of the residual has material H¹ dual norm bounded by
\[
 (1+9\cdot97^2)^{-1/2}\sqrt{\sum_i \ell_i e_i^2}.
\]
The original signed quadratic stream still supplies modes 0 through 96. This construction changes only the frozen column. Its binary tape starts with `KWB09701` and stores the endpoints and Euclidean remainder followed by four Fourier arrays. All terminal computations with these centers still require separate spatial and radial error control.

The complete common-refinement integration ran on 9,659 intervals (run 47930552133, job 147017500193). In the order (radial degree, core spacing, outer spacing), the three numerical bordered minima were 2.346853410e-5 at (4,.002,.018), 3.445689923e-5 at (6,.002,.018), and 2.265739734e-5 at (6,.00125,.012). The corresponding field-only minima were 2.930177290e-6, 2.930177213e-6, and 2.930177519e-6. The latter two bordered matrices differed in spectral norm by .04852488. Their actions on the final right and left minimum vectors differed by .00010470850 in both directions. These measurements leave the positive lower bound for the continuous bordered operator open.

The hybrid frozen-column error through 96 was .000054854421 and the error above 96 was .000223688710 in material H1 dual norm. The algorithm above also admits a separate run on 0 through 96, storing the actual new centers and the joint angular error with header `KWB00001` and charging the mean with unit weight. It requests an absolute angular error of 3e-8 per accepted cell. Both tapes record the attained radii even if the refinement limit is reached.

The 24 directed high tapes cover the entire closed annulus in 12,461 rows (high angular error below 2.997e-7 on each). The first attempt at its southernmost shard exhausted a reciprocal enclosure at a cutoff and produced an empty summary even though its shell pipeline returned zero. That shard is taken from run 47937527657, which subdivides the rigorous range fallback of the positive cutoff. The other 23 high tapes are from 47935367082. The 24 independent low tapes in 47937527657 cover the same annulus in 13,587 rows, with angular error at most 2.981e-8. Their summed squared dual errors give 1.700700e-8 below mode 97 and 4.258145e-10 above. Angular orthogonality gives **1.701233e-8** for the complete 355-mode frozen column as a material weak load. The accompanying short receipt lists each binary tape by SHA-256. The wrapper now propagates a failing scientific process through its tee pipeline.


[Frozen-column checksums and directed squared-error totals](2026-12-07-e68bc6c3-R581-frozen-terminal-border-receipt.json)
