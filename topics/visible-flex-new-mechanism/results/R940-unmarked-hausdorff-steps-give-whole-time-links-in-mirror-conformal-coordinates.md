# Whole links on the mirrored conformal sphere from unmarked Hausdorff steps

**Proved.** Suppose two material maps $X_i:\mathbb S^2\to\mathbb R^3$ are $C^2$ embeddings with reach at least $R$. Assume the standard three coordinate reflection symmetries, with the same signed axes in space and material, and
$$
 X_i^*g_{\rm Eucl}=R^2\lambda_i^2\sigma,\qquad
    0<m\le\lambda_i\le M
$$
for the round metric $\sigma$. A signed axis point maps to the corresponding positive or negative ray. Let $g$ be any common target with
$$
                 (1-E)g\le X_i^*g_{\rm Eucl}\le (1+E)g,\qquad
                  0\le E\le 1/2 .
$$
There is **no** assumption on positions or derivatives at corresponding labels. Use the unmarked Hausdorff step
$$
             e=d_H(X_0(\mathbb S^2),X_1(\mathbb S^2))/R
$$
in these axes. For sufficiently small $e$ there is a link of the two exact material maps, continuous in spatial $C^2$, with
$$
 \begin{split}
 \operatorname{reach}&\ge R(1-e/2),\\
 \text{relative Gram error}&\le E+(1+E)e+O_{m,M}(e^{4/3}).
 \end{split}                                                       \tag{1}
$$
In particular the **leading coefficient is independent of the conformal window**. The proof gives finite bounds without a modulus of continuity of curvature. All knots keep the original labels, so the two displacements there are unchanged. As in the [physical reference test](./R940-true-labels-from-positions-alone-with-effective-whole-time-error-on-a-physical-target.md), the estimates do not involve the number of links.

The test applies after the three-mirror [conformal normalization](./R940-one-common-conformal-class-on-the-entire-66-chord-motion-and-the-optimal-scalar-window.md) when controlling the error in those coordinates. It is not a license to move each of the material calibrations in a nonconformal numerical solve independently.

## An effective estimate for the labels

Rescale space by $1/R$, and $g$ by $1/R^2$. Assume $e\le1/4$. Let $T$ be the equivariant [normal transport](./R940-one-fixed-metric-from-unmarked-physical-targets-with-sharp-first-order-transfer-price.md), and $L=L(e)$ there. Put
$$
 h=8(M/m)\sinh L,\qquad U=e+8Mh.
$$
If $h\le .04$, then
$$
                         \sup_p |X_1(p)-X_0(p)|\le U.              \tag{2}
$$
Indeed $P=X_1^{-1}TX_0$ is an equivariant diffeomorphism of the round sphere fixing all signed axes. It preserves hemispheres since it commutes with the respective mirror and fixes the two poles. On a coordinate hemisphere use the closed unit stereographic disk based at its pole. Take the real axis along another coordinate axis. The disk map fixes $0,1$, commutes with conjugation and is orientation preserving (it preserves the upper half-disk and the order of the real interval). The singular values of its planar derivative are between $\exp(\pm L)$ times the ratio of the source and target conformal scales including the stereographic factors. This ratio is at most $2M/m$. Hence
$$
                        |\partial_{\bar z}P|\le 2(M/m)\sinh L
$$
by half the singular value difference. The Cauchy transform over the disk of $\partial_{\bar z}P$ gives a continuous function $V$ with this same barred derivative, respecting conjugation and of supremum norm at most $h/2$. Indeed the integral of $1/(\pi|z-\zeta|)$ over the disk is at most 2 by integrating its circular superlevel sets, and the local singularity is integrable uniformly. Thus $H=P-V+V(0)$ is holomorphic with $H(0)=0$ and $\|H-P\|_\infty\le h$.

Since $P$ winds once on the boundary, $J=H(z)/z$ has no zeros, including at zero, and $1-h\le |J|\le1+h$ on the boundary. Also $J(1)>0$ and $J$ is real on the real interval. Take the analytic logarithm real at zero. The Schwarz integral for its real part gives
$$
       |\log J(z)|\le\frac{1+|z|}{1-|z|}(-\log(1-h)).
$$
Every sphere point has a choice of signed pole for which $|z|\le\sqrt{(1-1/\sqrt3)/(1+1/\sqrt3)}<.52$. On that subdisk
$$
             |P(z)-z|\le h+.52((1-h)^{-4}-1)\le4h .
$$
The differential of $X_1$ on the unit chart has norm at most $2M$. Together with $|T(x)-x|\le e$ this proves (2), including the zero step by taking $h=0$.

## The tangential part has smaller order

For $e>0$ set
$$
 A=2\sqrt e+e+U,\qquad
 B(r)=2U/r+2M^2r(A+2Mr),\qquad
 d=\sqrt{1+E}\sqrt{ A^2+B(r)^2/m^2},\qquad 0<r\le1.
$$
Then
$$
                       \|dX_1-dX_0\|_{g,\mathrm{op}}\le d.         \tag{3}
$$
First the outward normals at the two images of any given label differ by at most $A$. At $X_0(p)$ the distance gradients of the two surfaces differ by at most $2\sqrt e$ by the opposite-ball estimate for the transport. The nearest foot on the second surface is at distance at most $e+U$ from $X_1(p)$, and the normal on one surface of unit reach is 1-Lipschitz on chords. This proves the normal bound.

Use a stereographic disk now centered at the chosen material point $p$, scaled so the spherical length factor is one at the center and at most one everywhere. Let $\Pi$ be the fixed orthogonal projection onto the tangent plane at $X_0(p)$ and put $f=\Pi(X_1-X_0)$. The conformal immersion identity says that the coordinate Laplacian of each embedding is normal and has length at most $2M^2$ since each principal curvature has magnitude at most one. Throughout the radius-$r$ disk the corresponding normals vary from their central values by at most $Mr$. Hence
$$
                    \|\Delta f\|_\infty\le 2M^2(A+2Mr).
$$
The derivative at the center has norm at most $B(r)$. In fact the Poisson part contributes at most $2U/r$ by the boundary formula for the central derivative. The derivative of the disk Green kernel there has norm $(1/s-s/r^2)/(2\pi)$ at radial variable $s$, with integral $2r/3\le r$. On a $g$-unit vector this bounds the tangential component by $\sqrt{1+E} B(r)/m$. The perpendicular component is bounded by $\sqrt{1+E} A$ because $dX_0$ has zero normal component and $dX_1$ is tangent at the second point. The two components are orthogonal. This proves (3).

The use of the **projected Laplacian** is important. At $r=e^{1/3}$ one has $B(r)=O_{m,M}(e^{2/3})$, whereas the unprojected estimate at its natural scale gives only $O_{m,M}(\sqrt e)$. Thus
$$
                 \frac{d^2}{4}=(1+E)e+O_{m,M}(e^{4/3}).
$$

## Joining the material maps

Take $U,d$ in the finite [material projection bounds](./R940-an-entire-thick-time-link-with-quadratic-losses-using-only-jumps-of-positions-and-differentials.md), equations (1) and (2) there, as upper bounds for $u$ and the differential jump. Use $\alpha^2=1-E$, $\beta^2=1+E$. Require $U,d/\alpha\le.05$ and positivity as there. All costs in that estimate are monotone in these upper bounds on this range. The construction gives the full interpolation for every step passing these explicit tests. For the reach use the **actual** step $e$ in the [signed-distance proof](./R940-interpolating-the-real-images-by-signed-distance-costs-at-most-half-the-position-gap-in-reach.md). Indeed its proof from the gradient estimate onwards only uses the signed distance difference bound, which holds with $e$ by the transport theorem. The projected images are exactly the same zero sets. For $r=e^{1/3}$ the projection distance bound in the material link is $O_{m,M}(e^{3/2})$ and the removed normal component of the interpolated differential is $O_{m,M}(e)$. The only first-order loss is $d^2/4$. Taking final regularization slack at most $e^2$ proves (1). For $e=0$ use the identical maps from (2).

Consequently on a fixed bounded conformal window one may replace a prescribed time grid by a Hausdorff-connected set of qualifying unmarked surfaces in fixed signed axes. Each surface must admit the conformal markings above, with the **same** target bounds. Between any two elements use a finite chain of Hausdorff steps below the prescribed small threshold, which exists because chain components are relatively open and closed. The markings of each image are unique by (2). Apply the theorem to each link. A finite list of observations in the set can be visited in any order, with all its material and unmarked tests retained. The estimates give whole time Gram error $E+o(1)$ as the largest step goes to zero even for fixed positive $E$. The existence of such sets with the large signed waist change at successively smaller errors remains to be shown.
