# The curvature distribution of the equal-area rolling spheres and a two-parameter change of their images

For each of [the three fully registered equal-area rolling spheres](R940-every-one-of-three-thick-rolling-spheres-preserves-its-full-initial-area-form-with-the-original-five-material-witnesses-throughout-the-motion.md), write \(Z_t\) for the true geometry before applying its common length scale and \(F_t=\lambda(t)Z_t\) for the geometry after the dilation. The initial image is \(Z_0\). Each piece of \(Z_t\) except the shortened vertical cylinder is a rigid copy of its initial image. The cylinder loses area \(D_t=2\pi a(.96)t\) and has Gaussian curvature zero throughout.

For every continuous real function \(f\) on the curvature range, the same geometric family satisfies
\[
 \int_{F_t} f(K_t)\,dA_t
 =\lambda(t)^2\left[\int_{Z_0}f(K_0/\lambda(t)^2)\,dA_0-D_t f(0)\right].
\]
Indeed Gaussian curvature scales inversely with the squared scale, and the rigid pieces retain both curvature and area. In particular, for \(C_0=\int_{Z_0}K_0^2dA_0>0\),
\[
 \max K_t=\lambda(t)^{-2}\max K_0,qquad
 \int_{F_t}K_t^2dA_t
  =\lambda(t)^{-2}C_0=\left(1-\frac{D_t}{A_0}\right)C_0.
\]
The reference has positive Gaussian curvature on an open subset of its outer roll. The curvature-square functional at the terminal time therefore drops by 2.7679–2.7814 percent for case 24 and by 2.7103–2.7232 percent for cases 40 and 44. These enclosures come directly from the previously verified real area intervals, with outward-rounded percentage endpoints.

The two actual images at any positive time and time zero cannot be isometric for any choice of material labels. This also forbids a sequence of arbitrary new labels on these exact fixed images with their multiplicative metric tolerance tending to zero, even if the common comparison metric also varies. Indeed composing the two identifications gives bi-Lipschitz maps from one compact length space to the other with constants tending to one. Subsequence limits of the maps and inverses yield a distance isometry. The intrinsic area is the two-dimensional Hausdorff measure and hence preserved. On a \(C^2\) embedded surface the coefficient of \(r^4\) in the area of the intrinsic disk about a point is \(-\pi K/12\). In tangent-plane graph coordinates the actual graph has gradient \(H x+o(|x|)\) for its second derivative \(H\) at the center. Its metric and area density differ from those of the osculating quadratic graph by \(o(r^2)\) on a Euclidean disk of radius \(2r\). Disk inclusions with radius difference \(o(r^3)\) and area-density comparison give an area difference \(o(r^4)\); the smooth quadratic graph has the stated coefficient. The isometry would preserve the different curvature distributions above, a contradiction. This argument by compactness supplies no numerical lower bound of one part per million. It rules out arbitrarily fine fixed-image improvement. The earlier genuine spatial deformations do change the images.

## Joint area and curvature-square equations on new closed images

Use the outward unit normal on the same initial family before dilation. Write \(S=dN\), \(H=\mathrm{tr}\,S\), and \(K=\det S\). Choose a signed normal distance \(|d|<1\), a unit spatial vector \(n\), an axial stretch \(A=I+(\mu-1)n n^T\) with \(\mu>0\), and a uniform spatial scale \(l>0\). The new unlabelled surface is the image of
\[
                 lA(Z_t+dN_t).
\]
Both new operations act on the entire true shell and handle. Define
\[
 J_d=(1+d\kappa_1)(1+d\kappa_2),\qquad
 q=\sqrt{\mu^2(1-(N\cdot n)^2)+(N\cdot n)^2}.
\]
The original unit tube makes \(J_d>0\); the parallel surface has area density \(J_d\) and curvature \(K/J_d\). The affine stretch multiplies area by \(q=|\operatorname{cof}(A)N|\). Its normal map is \(N\mapsto A^{-T}N/|A^{-T}N|\); its spherical Jacobian is \(\mu^2/q^3\), so the new curvature before uniform scaling is \(\mu^2 K/(J_dq^4)\). Consequently the two new spatial integrals before the last scale are
\[
       Z=\int qJ_d\,dA,\qquad V=\mu^4\int\frac{K^2}{q^7J_d}\,dA .
\]
Taking \(l^2=A_0/Z\) gives exact initial area. The remaining equation for the actual curvature-square functional is \(ZV=A_0 C_0\). It concerns the true new surface, including the pole and the entire lower shell. A directed sign change in one shape variable and a known continuous branch would give an actual root; a quadrature root is a numerical candidate.

The parallel surface has reach at least \(1-|d|\), since all of its signed normal leaves of smaller magnitude lie strictly within the original normal tube. The ordered normal chord bound under this affine stretch and scaling gives
\[
 \operatorname{reach}\big(lA(Z_t+dN_t)\big)
    \ge l(1-|d|)\frac{\min(1,\mu)^2}{\max(1,\mu)} .
\]
The five positions for the endpoint displacement witnesses must be evaluated as \(lA(Z_i+dN_i)\). The old displacement thresholds and diameter belong to the original image at \(t=0\), where \(d=0,\mu=l=1\).

An original \(C^2\) parametrization gives only a \(C^1\) normal correspondence. The parallel *image* is a regular \(C^2\) surface: locally represent it as a graph over its tangent plane. Its graph normal equals the original normal composed with the \(C^1\) inverse of this projection. Hence the graph gradient is \(C^1\). One can choose a genuine family of \(C^2\) material maps without imposing this lower-regularity normal parametrization. In the compact interior of the original tube approximate the signed-distance gradient uniformly by a smooth spatial field having positive normal component everywhere. In disjoint neighborhoods of the five smooth witness rays keep the true gradient itself. Its flow carries each original point to its unique intersection with the signed-distance level \(d\), since the signed distance is strictly increasing with derivative bounded below. The level graph and the implicit hitting time give \(C^2\) dependence on spatial material coordinates; the smooth field can be chosen continuously in time by the same compact construction. On each witness ray the new point is exactly \(Z_i+dN_i\). This supplies the regularity and five material labels needed for any continuous admissible choice of the three physical parameters. Neither of the two integral identities gives equality of the full metric by itself.
