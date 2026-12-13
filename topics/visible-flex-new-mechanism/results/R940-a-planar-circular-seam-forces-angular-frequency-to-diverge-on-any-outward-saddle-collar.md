# A flat circular seam forces divergent angular frequency on an outward saddle collar

A round material boundary can serve as a rotation joint if the piece on one side has a continuous intrinsic circle action, its physical boundary matches a rigid round collar, and its physical interior breaks that rotational symmetry. With a finite-order birth of curvature from a flat circular seam, smooth solutions have a strict formal restriction. There is also a bound requiring only two spatial derivatives, stated directly in the physical horizontal plane. The diagnosed circular seam has a **planar flat** first jet around the circle. The new geodesic on the [three-pole material handle](R940-the-two-original-poles-and-a-complete-third-hemisphere-are-joined-on-one-exactly-isometric-thick-handle.md) has a toroidal collar and is a separate construction.

## A signed boundary formula for a genuine graph

Let a flat seam be a smooth strictly convex plane Jordan curve. Write \(\Gamma_s\) for its exterior plane parallels, \(\eta\) for the outward unit plane normal, \(\tau\) for the positively oriented unit tangent and \(\kappa_s>0\) for the curvature. Suppose that the physical surface immediately outside the seam is the graph of \(H\), with \(H=DH=0\) on the seam. Compactness and the common horizontal tangent plane give such a graph on a uniform collar whenever the departing side projects outward. The graph is \(C^2\) up to its boundary. Denote its projected annulus by \(\Omega_s\). Then
\[
 \frac{d}{ds}\int_{\Gamma_s}H_\tau^2\,d\ell
 =\int_{\Gamma_s}\kappa_s H_\eta^2\,d\ell
       -2\int_{\Omega_s}\det D^2H\,dx .
\]
Indeed the signed area formula for the boundary gradient, or direct integration of the Hessian determinant, gives the boundary integrand
\(\kappa_s(H_\eta^2+H_\tau^2)-2H_\tau\partial_\ell H_\eta\). The inner boundary contributes zero. On the plane parallels \(d(d\ell)/ds=\kappa_s d\ell\) and \(\partial_s H_\tau=\partial_\ell H_\eta-\kappa_sH_\tau\), giving the identity. Mollification in the graph chart or the \(C^1\) Stokes formula for the gradient gives the same result at \(C^2\) regularity.

Specialize to a circle of radius \(b\), using the **actual polar radius** \(r=b+s\). Define
\[
 A(r)=\int_0^{2\pi}H_\theta^2\,d\theta,\quad
 E(r)=\int_b^r\int_0^{2\pi}H_\rho^2\,d\theta\,d\rho,\quad
 Q(r)=-\int_{b<|x|<r}\det D^2H\,dx .
\]
The preceding formula is exactly
\[
 A'(r)=r\int H_r^2\,d\theta+A(r)/r+2rQ(r).
\]
If \(Q(\rho)\ge0\) for all \(b<\rho\le r\), then
\[
 A(r)\ge bE(r),\qquad \int H(r,\theta)^2\,d\theta\le(r-b)E(r).
\]
In particular, wherever the denominator is positive, the observed mean squared physical angular frequency satisfies
\[
 \frac{\sum_n n^2|\widehat H_n(r)|^2}{\sum_n|\widehat H_n(r)|^2}
 \ \ge\ \frac b{r-b}.
\]
Nonpositive Gaussian curvature gives the required sign for every smaller radius. If it is strictly negative somewhere in every exterior collar, \(A(r)>0\) for every \(r>b\). Thus no single bounded angular frequency cutoff can realize such a departure on a positive-width outward neighborhood. These angles are those of the physical projected graph; a material Fourier cutoff must first be transferred to that chart to apply the conclusion.

If \(-K\ge c(r-b)^p\) with \(p\ge0\), use \(\det D^2H=(1+|DH|^2)^2K\) in the physical plane. The same identity now gives \(Q(r)\ge c_1(r-b)^{p+1}\) and \(A(r)\ge c_2(r-b)^{p+2}\). Angular interpolation yields
\[
 \|\partial_\theta^jH(r,\cdot)\|_2^2
 \ \ge\ (b/(r-b))^{j-1} A(r)
 \ \ge\ c_3(r-b)^{p+3-j},\qquad j\ge1.
\]
At \(j\ge p+3\) this contradicts continuity to the zero angular trace of the flat seam. This last statement asks for the indicated angular differentiability up to the seam, independent of higher radial regularity.

## Formal restriction with a smooth rotational metric

In intrinsic coordinates let \(g=dt^2+J(t)^2d\theta^2\), \(J(0)=b>0\), \(J'(0)=j=\pm1\). Choose the height \(H\) over the plane of the circular seam. For the first nonzero one-sided transverse jet \(H=t^m f(\theta)+O(t^{m+1})\), \(m\ge2\), use the height form of the Gauss equation,
\[
 (\nabla^2H)_{tt}(\nabla^2H)_{\theta\theta}-(\nabla^2H)_{t\theta}^2
  =KJ^2(1-H_t^2-H_\theta^2/J^2).
\]
The angular diagonal is \(H_{\theta\theta}+JJ'H_t\); its connection term contributes one order earlier than the angular derivative. Consequently
\[
 K(t)=\frac{j}{b}m^2(m-1)t^{2m-3}f(\theta)^2+O(t^{2m-2}).
\]
A nonzero radial first curvature jet therefore has degree \(2m-3\), its sign is \(j\) on the positive side, and \(f\) is a nonzero constant on the complete circle. If the first potentially nonradial later coefficient is \(t^{m+n}q(\theta)\), the new coefficient in \(K\) at order \(2m+n-3\) is
\[
 (j/b)m(m+n)(2m+n-2)f\,q(\theta)
\]
plus terms already radial. The displayed factor is nonzero. Every successive transverse Taylor coefficient is radial. When \(K\) has finite order a height flat to all orders is excluded directly by the same determinant. A one-sided analytic continuation is therefore radially symmetric. In that case \(g-dH^2\) is a flat plane projection metric, and rotation of the material angle is represented by rotation of the plane about the circular boundary center: the Euclidean developing map with the prescribed circular boundary data is unique up to a fixed planar isometry. A merely smooth nonradial perturbation flat to all transverse orders remains a separate question in the permitted sign case.

The boundary identity and the angular estimates were checked independently. They give a necessary test for a new round slider or filling collar. They do not give the remaining closed-surface construction.