# One fixed regularization of the complete continuous-donor initial metric

Let \(S\) be the regular surface of the continuous-donor construction with reach at least \(\rho=0.817\). Write \(d\) for its signed distance, positive on the chosen outward side, and \(K\) for the actual compact embedded material disk \(P\le3.999\). The following formula defines a **specific** closing surface and its induced initial metric; the smoothing width is held fixed under geometric or PDE refinement.

For \(h>0\), let \(\phi_h\) be the product of three identical one-dimensional probability densities, each the sixfold convolution of the uniform density on \([-h/2,h/2]\). Define
\[
 \chi=1-\mathbf{1}_{\{\mathrm{dist}(x,K)<3\,10^{-5}\}}*\phi_{10^{-6}},
 \qquad
 d_*=(1-\chi)d+\chi(d*\phi_{10^{-12}}).
\]
Use the component of \(d_*=0\) containing \(K\), inside the tube \(|d|<0.0009\). This compact closed \(C^4\) surface contains a true unmodified open neighborhood of the entire material disk \(K\). Its reach is at least **0.814**. Its diameter is at most **8.11093017578125 plus \(8\,10^{-23}\)**. Its normals at corresponding points differ from those of \(S\) by less than \(2\,10^{-11}\). The one-sided local material tangent and both second derivatives of the analytic native disk therefore remain precisely their original values.

## Quantified protection of the donor

The verified native bound \(B=1.00010042\) gives \(d(P_s^2)/dP=-2PK\le2PB^2\). Thus \(P_s\le\sqrt{1+16B^2}<4.125\) throughout the disk. Any path in \(S\) from \(K\) to the complement of the genuine native disk crosses the material circle \(P=4\) and has length greater than \(0.001/4.125>0.0002424\). The reach chord bound \(d_S(x,y)\le2\rho\arcsin(|x-y|/(2\rho))\) for \(|x-y|<2\rho\) shows that the entire surface neighborhood of Euclidean radius 0.00024 around \(K\) lies on the analytic donor. The argument also excludes another surface component at that distance.

The support radius of \(\phi_h\) is at most \(3\sqrt3 h<5.2h\). A transition point of \(\chi\) is at distance less than \(3.52\,10^{-5}\) from \(K\). Its nearest point on \(S\) is at distance less than \(7.04\,10^{-5}\) from \(K\). The signed distance is smooth around each such point. The cutoff vanishes on the whole Euclidean neighborhood of radius \(2.48\,10^{-5}\) around \(K\). The sixfold one-dimensional spline is \(C^4\). The first derivative of a uniform interval density has total variation \(2/h\) as a signed measure. Differentiating two distinct convolution factors or two coordinate factors gives an \(L^1\) upper bound \(4/h^2\) on each Hessian entry. It follows that \(\|\nabla\chi\|_\infty<4\,10^6\) and \(\|D^2\chi\|_\infty\le1.2\,10^{13}\).

## Reach of the specified zero level

In \(|d|<0.001\) the gradient of \(d\) has unit length and local Lipschitz constant at most \(M=1/0.816\). All calculations below take place in the smaller tube indicated above. Its convolution stencils and the segments of length \(5.2\,10^{-12}\) within them stay in the larger tube. By symmetry of the kernel,
\[
 |d*\phi_{10^{-12}}-d|\le M(5.2\,10^{-12})^2/2<1.7\,10^{-23},
 \qquad
 |\nabla(d*\phi_{10^{-12}}-d)|<6.4\,10^{-12}.
\]
The cutoff product rule gives \(\|\nabla d_*-\nabla d\|<6.5\,10^{-12}\). The two Hessians of \(d\) and \(d*\phi\) enter \(D^2d_*\) with nonnegative coefficients summing to one, with the former used only on the smooth donor neighborhood. Hence
\[
 \|D^2d_*\|\le M+2(4\,10^6)(6.4\,10^{-12})
                  +(1.2\,10^{13})(1.7\,10^{-23})<1.226 .
\]
The normal derivative is positive and the signs on the two ends of each old normal fiber are opposite. The new zero level is a single-valued graph along those fibers. Its displacement is less than \(4\,10^{-23}\). Nearest projection recovers the corresponding old point, and normalization of the two gradients gives the stated \(2\,10^{-11}\) normal error. Components correspond.

For a chord of length \(v<0.0005\) of the new level, the entire straight segment lies inside the differentiability tube. Taylor’s formula at equal zero values gives the signed normal projection bound \(1.226v^2/[2(1-6.5\,10^{-12})]<v^2/(2\cdot0.814)\). For \(v\ge0.0005\), let \(b=4\,10^{-23}\), \(\eta=2\,10^{-11}\) be the displacement and normal errors. Comparing both endpoints with their old projections bounds the absolute normal component by
\[
 (v+2b)^2/(2\rho)+2b+\eta v .
\]
At \(v=0.0005\), the excess above \(v^2/(2\rho)\), divided by \(v^2\), is below \(4.1\,10^{-8}\), and it decreases as \(v\) grows. The available coefficient margin \(1/(2\cdot0.814)-1/(2\cdot0.817)\) exceeds 0.002. The two-point reach criterion covers all chords and both signs.

The construction uses the implicit surface of the [actual continuous native center family](R940-the-complete-analytic-nonreal-donor-has-a-smooth-closed-initial-cap-with-reach-above-one-tenth-of-its-own-diameter.md). Its area and intrinsic distances are quantities of this specified metric. Mesh coordinates for the unsmoothed level can be transferred with the above position and normal allowances. The numerical Hessian of a finite-site mixed-cell representative is not thereby an approximation bound for the smoothed true Hessian.
