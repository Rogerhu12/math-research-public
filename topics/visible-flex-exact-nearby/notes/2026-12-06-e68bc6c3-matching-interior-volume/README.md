# A fixed interior disk for the complete threshold comparison

Select the actual R422 metric with $t=7/16$, $s=1/4$. Its frequency is $5.65$ and delay $.03734375$ (the original exact expression is $.0196+.0377(7/16)+.005/4$). The two normalized moment defects are measured against the same R407 donor and complete input throughout. The choice is based on finite Gauss selection near a numerical two-row crossing. Existence of a genuine simultaneous two-row zero requires separate proof.

The [amplitude enclosure](amplitude.json) evaluates the existing fixed-point R427 meridian energy at the two displayed amplitudes using 6000 fourth-order Taylor intervals from the physical root to $.72$. The first upper endpoint lies strictly below one and the second lower endpoint strictly above one. R422 monotonicity gives a single regular cap between them. Run the existing meridian-jet source with arguments $.4375,.4375,.25,.25,3.2235272012,3.2235272034,6000$ to reproduce those endpoints.

The [one-disk observer](run.py) binds six upstream small R431 kernels by Git blob identity. It evaluates the true positive meridian jets at the above fixed parameters and certified amplitude interval everywhere, including the metric table used by both roots and the annulus. Only the table freshly generated with this formula is accepted by the annulus verifier. The comparison uses the original corrected 192-mode datum, two physically selected signed characteristics of $P\pm(.00013-.00067 y)$, a separate degree-208 annular field and the spherical polar comparison of R431. The first and last comparison circles are the first selected root rows above $.04$ and $.08$, subject to explicit physical bounds and inclusion in the selected annular grid. The annulus test visits all generating intervals and both differential signs, including the polar overlap. The circle comparison accepts strictly positive finite crossing surpluses on both signs.

The radial energy enclosure on its own proves the stated fixed metric and amplitude. The pressure band requires the separate observer to finish every root, signed annular interval, polar comparison, and both circle crossings. No earlier disk supplies these outputs. No bulk trial is stored.


## Full threshold error from the joined rim

The [integer observer](volumes.mjs) takes a JSON array containing the 289 binary64 coefficients of the exact selected pressure $P(\theta)=\sum_{j=0}^{288}p_j\cos(2j\theta)$, including its mean. Its impulse input is the printed physical SHAPE row, which is admissible only when both characteristics, the complete annulus and the genuine sphere are joined to that same row. All errors below are simultaneous in the scalar threshold $x$. The canceled cubic drift and physical radius give
$$
2(V_g-V_*)=\langle a_*(C_g-C_*)(x-Q_*)_+^2\rangle .
$$
For $Q_c$ from the [complete target comparison](../2026-12-06-e68bc6c3-matching-threshold/target.md), set $f=(x-Q_c)_+^2$. The positive-part change in the last display costs at most $2.331(.432)(.00000001824)$ before division by two, since $a_*<1.15$, $\langle C_g\rangle<1.31$, $\langle C_*\rangle<.716$ and both curvatures are positive. Once the root comparison is paid, replacing $a_*C_g[\widehat Q_{192}]$ by $P$ costs at most $.00013\langle f\rangle$.

For the actual-input change, R471's weighted-flux proof with general angular test gives
$$
 |\langle a_*(C_g[Q_*]-C_g[\widehat Q_{192}])f\rangle|
 \le\Delta\big(58.778\|f\|_\infty+1.831\|f\|_1+.459128\|f''\|_1\big),
 \qquad \Delta=.00000010920409.
$$
Indeed the two flux estimates in R471 use $|f|\le\|f\|_\infty$; the sum of their constants is below $58.305698+.471931$. Integrating (5) of R414 costs at most $\Delta(\sup|b|+|b(0)|+\int|b'|)\|f\|_1/2$ for the endpoint and zeroth-order terms. The monotonicity of $b$ gives the coefficient $<.5+1/.752<1.831$. The second-order term costs $\Delta(\int a^{-2})\|f''\|_1/2$, with the integral below $.918255$. The cutoff, cropped torus means and weak limiting rim are those of R427/R471. The function $f$ has continuous first derivative, $\|f''\|_\infty<.620$, and $0\le f\le x^2$ on all 432 grid thresholds. Linear interpolation, or convolution followed by a limit, allows this test in (5).

For $w_0=1,w_j=2$ otherwise, center the first seventeen moments of $P-a_*C_*$ by $m_j=p_j/w_j-a_c m_j^*$ where $m_j^*$ is the midpoint of the original outward donor interval and $a_c=1.149811934814815$. The half-width is bounded by $a_c e_j^*+10^{-14}$ using the R422 root interval. The residual after the low donor projection has norm charged by
$$
  \left(\tfrac12\sum_{j>16}p_j^2\right)^{1/2}+1.15(.247).
$$
In this expression the donor term also includes its low coefficient uncertainty as in R481. The finite coefficient errors on the projection of the test are paid separately. More explicitly, if $D_{16}=\sum w_jm_j\cos(2j\theta)$ and $p$ is the low trigonometric projection of the test values on the discrete grid, decompose the integral into $\langle D_{16} f\rangle$, $\langle(P-a_*C_*-D_{16})p\rangle$ and $\langle(P-a_*C_*-D_{16})(f-p)\rangle$. The bound on the last factor's first norm also needs the tiny rounding error of the seventeen centered coefficients. The source rounds the high norm outwards and uses the slack $1.15-a_c> .00018$ against this error. The original $.247$ tail proof has a strict reserve, and the low binary coefficient conversion errors sum to less than $33\cdot10^{-14}$.

All node, trapezoid, discrete orthogonality and interpolation bounds use the exact R481 proof. The low physical difference polynomial's three derivative norms are checked in the source against $.863,.880,12.545$. The signed center uses the physical pressure units, already including $a_*$, and is divided by two. All arithmetic on levels, nodes, moments and errors uses integers at scale $10^{24}$. The returned boxes have outward scale $10^{-12}$. Between levels the signed interpolation error is below $.000000048$, since each genuine curvature is positive and $|(V_g-V_*)''|\le a_*\max(\langle C_g\rangle,\langle C_*\rangle)<1.507$. Hence its linear interpolation error is at most $1.507/(8\cdot2000^2)$. The output field allThresholdSupUpper encloses $\sup_{0\le x\le M}|V_g(x)-V_*(x)|$ after multiplication by $10^{-12}$. A positive error bound does not assert equality or an inverse estimate for the strong circular norm.
