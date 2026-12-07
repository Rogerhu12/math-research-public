# Complete angular prices for both common Airy face kernels

Keep the R516 physical lock, the [two-sided scalar chart](2026-12-07-e68bc6c3-amplitude-two-sided-turning-chart.md), and the [whole-line Ai–Ai and Ai–Bi kernels](2026-12-07-e68bc6c3-amplitude-matched-airy-variation.md). In this note $j,k$ run over **all signed** harmonic indices with $|j|,|k|\ge J$, in the normalized angle $u=3z$. The physical frequencies in the kernels are $3|j|,3|k|$. The price includes the Hankel term when restricted to the even cosine sector.

| $J$ | Norm of the common Ai–Ai remainder | Norm after factoring the matching row from the mixed remainder |
| ---: | ---: | ---: |
| 64 | .121999 | .226342 |
| 128 | .068598 | .089761 |
| 200 | .042567 | .049482 |
| 512 | .012822 | .014120 |
| 1000 | .004806 | .005782 |
| 11700 | .000074089 | .000217623 |
| 262144 | .0000002591 | .000003446 |

The original co-propagating terms are removed exactly as in the preceding kernel. The residual is $E+D_{\rm raw}T$, where $D_{{\rm raw},k}=2|k|\cos(3|k|S)$. The entries in the two columns bound $\|E\|,\|T\|$ on $\ell^2$ after the R518 halfweights. In any computation of a complete block $D_{\rm raw}+H+E+D_{\rm raw}T$ the factor $I+T$ may be removed on the right, with perturbation of $D_{\rm raw}+H$ bounded by $(\|E\|+\|H\|\|T\|)/(1-\|T\|)$. On the infinite tail the exact unfactored mixed formula is also bounded, since $L(t)$ and the complete Wiener norm are bounded. Thus $T$ maps $\ell^2$ into the diagonal domain, and $I+T$ and its inverse preserve that domain. Other radial and repeated-wave terms in $H$ must still be bounded for a complete closure argument.

## Physical angular derivatives

At each turn write $\phi$ for normalized curvature angle, so that $\phi_\theta=3Q/q_0$ for physical material radians $\theta$. Write $h(\phi)$ for the R516 map into $u$. Let $A$ be the material expression on the right of the formula for $g_0^2\mathcal V$ in the two-sided chart. With $\varkappa=-k/t$ at the turn,
$$
 U_e(h(\phi))=D (h')^{-4/3} A,\qquad
 D=(2/3)^{2/3}(\sqrt{\varkappa}/q_0)^{-4/3}.
$$
The full potential term entering $A$ is $p/M=3w^3F/(QW^{3/2})$ there. Differentiation with $r=h''/h'$ gives
$$
 U_e'=D(h')^{-7/3}(A_\phi-4rA/3),\qquad
 U_e''=D(h')^{-10/3}\left[A_{\phi\phi}-11r A_\phi/3+
 (40r^2/9-4h'''/(3h'))A\right].
$$
The expressions used in the checker are $A_\phi=A_\theta q_0/(3Q)$ and
$A_{\phi\phi}=(A_{\theta\theta}-A_\theta Q_\theta/Q)(q_0/(3Q))^2$. The actual bounds for the two full derivatives in $u$ are

| Turn | $\|U_e'\|_\infty$ | $\|U_e''\|_\infty$ |
| --- | ---: | ---: |
| South | $64.081581$ | $25678.019$ |
| North | $31.115420$ | $18220.378$ |

The [interval observer](r508_physical_material_integral/turn_wave_angular_derivatives.py) evaluates 16384 closed angular cells at each exact turning time. It uses the digest-checked physical N96 Taylor data, directed root jets and R516 curvature-angle bounds through three derivatives. Angular differentiation of the finite warped spectrum is the tridiagonal physical differentiation from R515, followed by an entire-cell derivative bound. Ring division and multiplication use rectangular material/angle Taylor coefficients, retaining sufficient guard orders for two differentiations along the drift. At the turn $k=0$ the exact raw expression for $F$ is $B_{ss}B_{\theta\theta}-B_{s\theta}^2$. Its angular derivatives are evaluated from this expression before its constant Taylor coefficient is replaced by the R497 residual enclosure. This procedure does not differentiate a bound on $\sup |F|$. The physical ranges of $U_e$ are from the earlier, independent, sharper [face-value certificate](2026-12-07-e68bc6c3-amplitude-turn-wave-coefficient-receipt.json). [Complete derivative receipt](2026-12-07-e68bc6c3-amplitude-turn-wave-angular-derivatives-receipt.json)

## All angular differences

Write $s=||j|-|k||$ and $d=|j-k|$. After scaling, the Ai–Ai absolute entry is bounded by $(2\pi\,\mathrm{Ai}(0)/3)(3/8)^{1/3}$ times the corresponding Fourier coefficient magnitude of $U_e$ times
$$
 s^{-1/3}\left[1-\left(4|j k|/(|j|+|k|)^2\right)^{1/6}\right].
$$
Its value at $s=0$ is zero. For fixed $d$ and equal signs the largest admissible value is
$$
 f_J(d)=d^{-1/3}\left[1-\left(4J(J+d)/(2J+d)^2\right)^{1/6}\right].
$$
For opposite signs $d\ge2J$ the bound is $f_J(d-2J)$. Indeed the sum of the two absolute frequencies is now fixed at $d$. The positive binomial expansion of $1-(1-s^2/d^2)^{1/6}$ shows that its product by $s^{-1/3}$ increases in $0\le s<d$. Thus both cases are retained. A uniform bound valid in the remaining infinite tail is $J^{-1/3}/6$. To see this, use $1-(1+x)^{-1/6}\le\log(1+x)/6$, $x=s^2/(4J(J+s))\le s/(4J)$ and $\log(1+v)\le 2^{2/3}v^{1/3}$. The latter follows by integrating $t^{2/3}/(1+t)\le2^{2/3}/3$ against $t^{-2/3}dt$.

For each angular difference the shift has unit $\ell^2$ norm, so it is enough to sum these entry bounds. A sum over $d\ne0$ is bounded by Cauchy–Schwarz using the $L^2$ norms of $U_e$ minus its midrange, of $U_e'$, or of $U_e''$. The [rational price computation](2026-12-07-e68bc6c3-amplitude-all-angular-airy-prices.py) takes the best of the separate derivative estimates and a three-range estimate using the first norm through $8$, the first derivative through $460$, and the second derivative beyond. It sums the squared weights over both signs up to $256J$ in groups of relative width at most $1/48$, splitting exactly at $2J$. In each positive interval for $s$, the inverse cube root is bounded at its lower endpoint and the bracket at its upper endpoint. For a cell touching zero use $s^{5/3}/(24J^2)$. The remaining series is bounded by the integral of $d^{-2}$ or $d^{-4}$. In particular the second-derivative estimate is $O(J^{-11/6})$ with an effective bound at every listed threshold.

For the positive integral in the mixed formula set $t=|k|/|j|$ and write $L(t)=t^{1/6}\int_0^1(1+(t^2-1)v^3)^{-2/3}dv$. On $t\le1$, $L(t)\le\Gamma(1/3)^2/[3\Gamma(2/3)]$. On $1\le t\le2$ it is at most $2^{1/6}$. On $t\ge2$ extend the integral to infinity to bound it by the same beta value times $t^{1/6}(t^2-1)^{-1/3}$, whose latter factor is at most one. The full Wiener sum of the two true $U_e$ is $<148.157703$. Indeed the finite core estimate of the mixed-kernel note and $\sum_{|d|>B}|\widehat U_e(d)|\le\|U'_e\|_2\sqrt{2/B}$ hold simultaneously, and the checker takes the best integer $4\le B\le24$. Together these give the second column including its $O(J^{-4/3})$ positive-integral term. Gamma enclosures use alternating odd and even Taylor bounds on $[0,8]$ and the positive tail bound $e^{-8}/4$ for $\Gamma(1/3)$. [Complete all-frequency price receipt](2026-12-07-e68bc6c3-amplitude-all-angular-airy-prices-receipt.json)
