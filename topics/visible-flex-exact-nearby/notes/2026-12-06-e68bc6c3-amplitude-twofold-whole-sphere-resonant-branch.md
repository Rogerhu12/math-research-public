# A twofold whole-sphere numerical candidate with a finite image displacement

This is a floating checkpoint for the visible-flex-exact-nearby problem. It is an unmarked candidate on a twice-truncated polar domain. No closed nonlinear isometric surface or fixed open grip follows from this computation.

The lower positive metric is the R460 donor, with $E(1)=3.4$, $f=.01892$, $f'(1)=.10406$, and the same period-selected height derivative approximated by $1.5669113906699488$. Only this intrinsic radial metric is used. The lower surface is computed as part of the whole boundary problem.

## Radial metric and amplitude

Use $d s^2+w^2d\theta^2$, $d\tau=ds/w$, $u=w_s$, $k=-u_\tau$, $\rho=\sqrt{1-u^2}$. The starting seven negative intervals have radii $w_j=1+1.6j/7$ for $j=0,\ldots,7$ and rates
$$
\kappa_j=.45\,\gamma\exp(2.6(j/6-1/2)),\qquad 0\le j\le6.
$$
In an interval beginning at $w_i$, $Z=(1-u^2)^{-1}$ obeys $Z(w)=Z_i+(\kappa_i Z_i)^2(1-(w_i/w)^2)$. The upper strictly positive model takes $u$ down to $-.626$. Its conformal $k$ profile is $(.025(1-x)+.04x+5\sin^{12}(\pi x))\exp(L(x))$, with the twelve fixed log controls in the source. The northern polar tail has $w=W x$ and $x_\tau=-x\sqrt{1-1.176248 x^2+.568124x^4}$. A homogeneous scale of either reference area does not change the display variables $Q=w\,II(V,V)$, $P=w\,II(U,V)$ and $S=w\,II(U,U)$.

The sharp model changes curvature at the joins. The second model in the source replaces the join region with a fixed $C^1$ cubic Hermite $u(\tau)$, using its analytic integral to determine $w$. Here $k$ and the target second fundamental form can be continuous across every join. The lower positive metric continues to its original $r=1$. The terminal polynomial cap retains its analytic pole. The two models have different $\gamma$ and separate numerical results.

Put $Q=\rho(1+\epsilon a)$, $P=\epsilon\rho b$ and $c=k/\rho^2$. Write $a$ in cosines of $2j\theta$ and $b$ in sines of $2j\theta$. The complete scaled equations are
$$
a_\tau=b_\theta+u\left[\frac{\epsilon b^2-ca}{1+\epsilon a}-ca\right],\qquad
b_\tau=\partial_\theta\frac{\epsilon b^2-ca}{1+\epsilon a}-u(1+c)b.
$$
$S=(P^2+k)/Q$ imposes Gauss pointwise. On each ring the mean of $a$ is determined by developing the angular frame from $\theta=0$ to $\pi/2$ and imposing $V(0)\cdot V(\pi/2)=0$. The two material reflection planes meet at right angles. For $a=b=0$ the derivative of this row in $a_0$ is $-\epsilon\rho^2\pi/2$. Newton imposes the positive-endpoint period branch. The full unprojected Codazzi observer tests the recovered mean as well as all angular harmonics.

At the south and north cuts the regular linearized end conditions are $b_j=+a_j$ and $b_j=-a_j$, respectively. In the pole limit the $j=1$ mode can be nonzero. In a smooth Cartesian frame the limiting principal curvatures divided by the radial reference curvature are $\sqrt{1+\Lambda^2}\pm\Lambda$, $\Lambda=\epsilon a_1$. Regular higher harmonics begin at order $w^{2j-2}$. Matching an exact cap beyond either finite cut is an additional requirement. The amplitude is fixed by $a_1=1$ at the seven-negative-section exit. A block elimination solves all retained radial equations, both polar conditions and this normalization with $\gamma$ free.

## Sharp reference calculation

The following observations are all at $\epsilon=.69$. Azimuth $\pi/2$ rotates the entire developed image. Distances are calculated between sets after reflecting the wedge into the full twofold surface. The listed $D_{\rm ball}$ is the fitted axis-centred enclosing-ball diameter of the sampled cloud. All entries are finite-mesh diagnostics.

| harmonics | $\gamma$ | sampled image gap divided by $D_{\rm ball}$ | maximum unprojected Codazzi norm | $\int\sup_\theta|\mathrm{Codazzi}|\,d\tau$ | maximum $|X_\theta-wV|$ |
|---|---|---|---|---|---|
| 5 | .794930 | .05540 | .47467 | .16160 | .956 |
| 8 | .796117 | .05574 | .27960 | .05684 | .343 |
| 12 | .796198 | .05568 | .05758 | .01399 | .105 |
| 16 | .796200 | .05567 | .01291 | .00369 | .05285 |

The finite-system residual is below $1.4\cdot10^{-10}$ for the first three rows and $8.3\cdot10^{-10}$ for the fourth. The largest unprojected residual comes from the $P$ equation in the negative region, near $w=2.4$. Integrating the connection defect and weighting it by the remaining meridian length gives upper estimates $1.43,.528,.134,.036$ for its contribution to the spatial derivative defect. The independent radial and angular quadratures supply additional errors. The sampled Gauss defect is at binary64 roundoff because $S$ is reconstructed algebraically.

At 16 harmonics the sampled gap is $.49529$ and $D_{\rm ball}=8.89743$. The same computational surface has positive centered support and sampled absolute curvature below $1.65$. The cropped cap is therefore promising for the diameter, curvature and size constraints considered together. A positive support-function difference alone is much smaller than the local point-to-entire-image gap. To certify visibility, the entire image must avoid the witness ball.

## Fixed continuous-curvature alternative

A 16-harmonic solve on the smoothed intrinsic metric with three substeps per fixed Hermite segment gives $\gamma=.7948093814$, retained residual $2.5\cdot10^{-13}$, sampled image gap $.494020$, $D_{\rm ball}=8.951407$, centred support $>2.497$ and sampled shape $<1.550$. The independent development mismatch is $.02951$ and the integrated full Codazzi norm is $.00371$. At the left and right finite cut the measured normalized second harmonic $a_1$ is approximately $.11362$ and $.01286$, respectively. The southern positive metric in these smoothed-model rows uses inner Runge–Kutta substeps of at most $.002$ in $\log r$. Using one long evaluation per coarse collocation row produced a spurious near-pole curvature spike in an earlier diagnostic.

The image calculation transports $X,U,V,N$ along each meridian independently. It starts with the quadratic nonumbilic southern polar graph, records cross checks against $X_\theta=wV$, and uses a nearest-neighbour search on the full set after applying both material half-turn and reflection symmetries. The code prints the residuals and spatial diagnostics explicitly. The smoothed model still needs complete polar matching, certified control of unretained frequencies and radial interpolation, and a proof of a genuine nonlinear branch. The proposed cap also lacks the problem's fixed open grip. A terminal nonumbilic coefficient as small as $.69(.01286)$ is a finite number and does not meet a fourfold umbilic graft hypothesis.

Source: [whole finite model, angular remainder and space development](./2026-12-06-e68bc6c3-amplitude-twofold-whole-sphere-resonant-branch.mjs).
