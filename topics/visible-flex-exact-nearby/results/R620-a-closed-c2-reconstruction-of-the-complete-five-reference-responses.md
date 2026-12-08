# R620. The complete five reference responses admit a closed C2 scalar reconstruction

**Proved.** Start from the actual R607 scalar, metric and original two regular caps. Subtract the complete five-response polynomial, with its two scalar parameters, defined in the [annular C2 reconstruction](../notes/2026-12-08-e68bc6c3-R607-five-response-c2.md). On both caps take the genuine R478/R484 scalar Dirichlet solution at the new trace and metric. There is an explicit zero-height annular lift L that makes the resulting scalar C2 across both original cuts and at both poles.

Uniformly over the five-response Bernstein interval,
$$
 \|L\|_{H^1_{\rm mat}}<1.304335\,10^{-28},\qquad
 \|\mathcal F(v+L)-\mathcal F(v)\|_{H^1_{\rm mat}{}^*}
       <6.130373\,10^{-29}.                                      \tag{1}
$$
The difference of the complete reconstructed scalar from the R607 scalar has all eight real physical jet slots below $1.073\,10^{-6}$. Its two regular-cap differences alone are below $1.270946\,10^{-13}$ and $2.335446\,10^{-12}$. The lift retains both Dirichlet traces and both original affine gauges and vanishes on the negative band. It therefore preserves the tentative field's actual rotation.

This is an explicit closed scalar candidate with measured costs. The remaining Gauss source, the full finite/angular inverse, nonlinear convergence and open-grip implantation remain separate obligations. In particular the subtraction before the lift is not asserted to preserve the original prescribed rotation or solve the whole Newton equation.

## Complete endpoint data

The positive response has all 355 material harmonics, all 4119 original radial cells and the exact sum of the old five responses and five weak-Cartan increments. Its fixed dyadic first and second derivative targets and its two endpoint heights were retained in run48122331925, artifact16196825330. The new [two-cut consumer](../notes/r508_physical_material_integral/r607_five_response_polar_retraction.py) checks the full hashes of all three arrays before taking their two endpoint rows. No response or physical coefficient producer is repeated.

For a cosine coefficient a_j the Wiener norm uses $(26/25)^j|a_j|$, physical frequency $n=3j$. All input sums, including each binary64 radius, are exact rational calculations. The maximum over the five positive Bernstein columns bounds the whole control interval, separately for each norm entering the positive formulas. Means are kept.

| Uniform endpoint quantity | South | North |
|---|---:|---:|
| Height norm | $6.675045\,10^{-21}$ | $6.675039\,10^{-21}$ |
| First angular derivative | $1.829265\,10^{-26}$ | $5.707770\,10^{-28}$ |
| Second angular derivative | $5.498068\,10^{-26}$ | $1.721681\,10^{-27}$ |
| Chosen radial derivative | $1.831323\,10^{-26}$ | $5.709019\,10^{-28}$ |
| Chosen radial acceleration | $2.177179\,10^{-24}$ | $5.594540\,10^{-25}$ |

The parameter is the original $16\eta$ coordinate; hence the northern logarithmic scale change is below $1.235(1.001760\,10^{-19})/16<7.732329\,10^{-21}$. The southern scale is fixed. Kappa has no polar source.

## Genuine cap slope and acceleration

Use the complete [R484 chart](R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md), including its mean inversion. Its proof works at any fixed Wiener weight. The old input is below .002218 at weight1.04, leaving a strict margin to .00296745. Put Dminus=(.000698,.0001255), Dplus=(.000712,.000128), bounding the actual $w\rho|d_A|$. If a2 is the second angular derivative of the trace change, m its mean divided by4.35, and gamma the nonnegative scale bound, set
$$
 U=(1+3\gamma)a2/D_{\min}+3\gamma(.002218),\quad
 M=(1+3\gamma)m+3\gamma(.500802).
$$
The full first derivative in [R597](R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md), equations(9) and(12), gives the safe bound
$$
 \|\Delta P\|_{1.04}\le D_{\max}(.6U+1.1M)+3\gamma(.0021). \tag{2}
$$
For example its angular implicit inverse is below $1/.989153$, the mean inverse below $1/(1-.00080284)$, and the remaining center coefficient is .003000411. Substitution into the full output derivative is strictly below the two coefficients in(2), including the stated current-center ratios. The exact northern homothety is applied before the derivative; $e^{2\gamma}-1\le3\gamma$ here.

For the acceleration use $q=up+w^2(1+X)$ and the genuine cap identity $XC-M_{\rm phys}^2-KW=0$. Both caps, before and after the trace change, solve this identity exactly. Thus
$$
 C_{\rm new}\Delta X
 =(M_{\rm new}+M_{\rm old})\Delta M_{\rm phys}
  +K_{\rm new}\Delta W+W_{\rm old}\Delta K-X_{\rm old}\Delta C . \tag{3}
$$
There is no original nonzero annular residual in(3). The original R607 scalar and cap already agree through the second derivative at each cut.

On $|\operatorname{Im}(3\theta)|\le.019$ use the complete original cap boxes
$|X|<3.01, |M_{\rm phys}|<1.19, |W|<8.8, |K|<10.1$ and circular pivots greater than2 south and1.2 north. These are conservative enlargements of the [original cut bounds](../notes/2026-12-08-e68bc6c3-R606-polar-cauchy-matching-of-the-explicit-meridian.md). They also follow from R478/R484's full weighted support and shape formulas: the normal support has magnitude below2.13, the mixed shape coefficient is bounded by the full small b history, and the diagonal shape entries by $1.02\rho/w$. The small new changes stay in these boxes.

The consumer retains all changes of C, M, W, K in(3). To differentiate the new slope on this narrower strip use $3/(\log1.04-.019)<150$. The full slope defects b, including the selected annular slopes, and acceleration defects a are bounded by
$$
 (b_S,b_N)<(1.253778\,10^{-24},5.057099\,10^{-23}),\qquad
 (a_S,a_N)<(2.486680\,10^{-22},1.571705\,10^{-20}).       \tag{4}
$$
The a bounds hold on the .019 strip; b has the full1.04 Wiener norm.

## Exact C2 lift and its costs

At either cut use inward material distance t and
$$
 A(x)=x(1-x)^3(1+3x),\qquad B(x)=x^2(1-x)^3/2,\qquad
 L=\delta b A(t/\delta)+\delta^2 a B(t/\delta).
$$
Use the appropriate inward sign for b and the increasing-time second-derivative gap for a. The lengths are $\delta_S=2^{-42}$ and $\delta_N=2^{-35}$. These are fixed across the whole control interval. Both polynomials vanish through order two at the inner endpoint. At the cut they impose exactly the genuine slope and acceleration without changing the height. Their angular derivatives match as well. The two supports lie inside the original positive retraction collars and avoid both gauge observers and the whole negative band.

The maximum norms of A, A', A'' are below (.197555,1.000001,3.941407); those of B are below (.017283,.067805,1.000001). Their first two L2 norms are below (.122505,.478092) and (.010404,.039842). These are the previously certified exact-polynomial bounds. For angular derivatives use the remaining1.04 width for b and the remaining .019 width for a. The metric satisfies $w(t)\ge w_{\min}(1-2\delta)$ and $|u|<1.003$.

On physical angular strip .005 the largest of the eight lift slots is below $6.478719\,10^{-8}$ south and $7.229218\,10^{-8}$ north. It is the radial Hessian slot. Integrating the two radial polynomials and adding the disjoint support energy squares gives (1)'s H1 bound. The original complete raw polar primitives cancel the integrated boundary flux variations exactly during this zero-height lift, as in [R601](R601-a-quadratic-complete-cauchy-retraction-without-angular-strip-loss.md). On these short positive supports the full gradient and value operator norm stays below .47. Multiplying the H1 cost by .47 proves the second bound in(1), including both free cut tests.

## Pole regularity and the full closed scalar norm

The [uniform whole-polar recovery](../notes/2026-12-08-e68bc6c3-R607-whole-positive-strong-recovery.md) bounds the full scalar-height differential, including the mean and the Cartesian pole, by
$$
 C_p\sum_{n\in3\mathbb Z}(1+|n|)^2|\widehat h_n|,\qquad C_p=1.904\,10^7.
$$
Its chart hypotheses hold along these tiny trace segments. At the old cap the eight real slots are below3.3 and its boundary weighted height norm is below5. The latter follows from the mean bound and $(1+n)^2/[n(n-u)]<2.68$ for n>=3, together with the actual normalized trace bound.

For the north apply $v_{\gamma,V}=e^{2\gamma}v_{0,e^{-2\gamma}V}$. With r the new trace norm at weight1.01, a safe common-base-metric bound is
$$
 (1+3\gamma)C_p\{(1+3\gamma)r+15\gamma\}+9.9\gamma.       \tag{5}
$$
The southern gamma is zero. The two r values are below $6.675133\,10^{-21}$ and $6.675041\,10^{-21}$. Formula(5) gives the two cap bounds in the assertion. R484 provides the complete regular caps, so no finite polar truncation is used.

The annular response had eight-slot bound below $10^{-6}$ on physical strip .005. Adding the new lift gives a real bound below $1.073\,10^{-6}$ on the annulus; (5) covers both entire polar disks. Matching height, slope and acceleration gives a single C2 scalar on the closed material surface. The complete chart and the fixed lift lengths also give C2 continuity with respect to the five-response control. This regularity statement supplies no new vanishing Gauss equation.

Run48132500124/job147712126938 completed the new calculation. Its artifact16199876999 has ZIP SHA-256 `3d3178de6ec1baa0c1bea510c1b0418d2fb5861d7cf5f6f350a80bb9da32bd35`; the full summary SHA-256 is `7784e7619fd6d88a48cdbf93648b3633d5077c8295883c0de33dab88185b765c`. The [compact receipt](../notes/2026-12-08-e68bc6c3-R620-complete-five-polar-retraction-receipt.json) records all exact input identities and the successful actual rule pull.
