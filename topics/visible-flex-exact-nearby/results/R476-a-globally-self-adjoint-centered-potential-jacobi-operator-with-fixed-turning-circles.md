# R476. A globally self-adjoint Jacobi operator for the centered radial potential, with fixed turning circles

**Proved, intermediate.** On a closed rotational material sphere the squared-distance potential gives a scalar Jacobi operator in divergence form over the entire surface. The normalization is exact at trial fields as well as at solutions. On an annulus containing the two turning circles a residual correction preserves formal self-adjointness and fixes the sign changes at the intrinsic curvature zeros. A true global zero with positive support reconstructs a closed star-shaped embedding. These statements provide the operator and its flux pairing for the mixed-sign sphere problem. A global zero and an effective inverse of the mixed operator are still required.

## The exact density and linearization

Let $g$ be a smooth metric on a surface, $K$ its Gaussian curvature, and $v$ a single-valued real potential. Use $g$ to form determinants, cofactors, divergences and contractions. Define
$$
 B=\nabla^2_g v-g,\qquad W=2v-|\nabla v|_g^2>0,\qquad
 F=\det_g B-KW,\qquad \mathcal N=W^{-3/2}F .
$$
Multiplication by the positive density factor leaves the zero set unchanged. In dimension two the divergence identity for cofactors of a Hessian gives
$$
 \operatorname{div}_g(\operatorname{cof}_g B)=-K\nabla v,\qquad
 \nabla W=-2B\nabla v .
$$
For the first equality use $\operatorname{cof}B=(\operatorname{tr}B)I-B$ and $\operatorname{div}\nabla^2v=\nabla\Delta v+\operatorname{Ric}(\nabla v)$. Put
$$
 A=W^{-3/2}\operatorname{cof}_g B,\qquad V=2KW^{-3/2}+3FW^{-5/2}.
$$
Then $\operatorname{div}A=V\nabla v$ by $B\operatorname{cof}B=(\det B)I$. Differentiating $\mathcal N$ and using $\delta W=2U-2\langle\nabla v,\nabla U\rangle$ gives exactly
$$
 D\mathcal N[v]\,U=\operatorname{div}_g(A\nabla U)-VU .
 \tag{1}
$$
In particular the $3F$ contribution to the drift and the zero-order term must both be kept at an approximate field. Equation (1) is formally self-adjoint for the material area measure. It applies through vertical tangent planes and at regular poles. Its determinant is $\det_g A=K/W^2+F/W^3$.

Along a true immersion $X$ with a fixed center $O$, $v=|X-O|^2/2$ and $W=\langle X-O,N\rangle^2$. A displacement $X\mapsto X+te$ of a true realization gives the Jacobi scalar $\langle X-O,e\rangle$ at fixed $O$. Rotations about $O$ leave $v$ unchanged. In twofold reflection symmetry the horizontal translation directions are excluded, while the axial translation direction requires a position normalization. Material rotations of a rotational metric differentiate to $v_\theta$, which is odd if the base is reflection-even. These known directions do not assert completeness of the kernel.

## Keeping the same radial type at approximate iterations

Write $e_s,e_\theta$ for the orthonormal meridian and angular frame on an annulus separated from the poles. Suppose $B_{\theta\theta}$ is bounded away from zero there. Let a smooth radial $\chi$ equal one on the negative component and neighborhoods of its two bounding zeros, and vanish outside this annulus. Set
$$
 \widetilde B=B-\chi\frac{F}{B_{\theta\theta}} e_s^\flat\otimes e_s^\flat,\qquad
 \widetilde A=A-\chi\frac{F}{W^{3/2}B_{\theta\theta}} e_\theta\otimes e_\theta,
 \qquad \widetilde L U=\operatorname{div}_g(\widetilde A\nabla U)-VU .
$$
The subtracted term is extended by zero away from the support. This is a two-dimensional cofactor identity: varying the meridian diagonal of $B$ changes only the angular diagonal of its cofactor. Hence
$$
 \det_g\widetilde A=\frac K{W^2}+(1-\chi)\frac F{W^3},\qquad
 (D\mathcal N-\widetilde L)U=
 \operatorname{div}_g\left(\chi\frac{F}{W^{3/2}B_{\theta\theta}}
                   e_\theta\langle e_\theta,\nabla U\rangle\right).
 \tag{2}
$$
Thus the corrected operator is formally self-adjoint for the same area. It has exactly the intrinsic simple turning circles wherever $\chi=1$. If the rest of the cap is strictly positive on the support of $1-\chi$ and $F$ is sufficiently small there relative to $KW$, its ellipticity persists there as well. The error coefficient and its derivatives in (2) are products of the residual or derivatives of the residual and smooth bounded factors. At a true solution the two operators coincide. Using this correction in an approximate inverse still requires bounds on both the inverse and the residual correction in the chosen norms.

With conformal meridian parameter $\tau$, $g=w^2(d\tau^2+d\theta^2)$. In a negative component where $\chi=1$ the two angular characteristic speeds are
$$
 \frac{-B_{s\theta}\ \pm\sqrt{-KW}}{B_{\theta\theta}} .
 \tag{3}
$$
This follows by factoring the quadratic principal symbol with meridian coefficient $\widetilde A_{ss}=W^{-3/2}B_{\theta\theta}$ and cross coefficient $\widetilde A_{s\theta}=-W^{-3/2}B_{s\theta}$. At a true immersion with consistent sign of the support, (3) is $(-P\pm\sqrt{-k})/Q$ up to interchange of labels, where $k=w^2K$, $P=w\,\mathrm{II}_{s\theta}$ and $Q=w\,\mathrm{II}_{\theta\theta}$.

For two solutions $U_1,U_2$ of the same homogeneous equation the current
$$
 J=U_1\widetilde A\nabla U_2-U_2\widetilde A\nabla U_1
$$
has zero divergence. Its integral through each homologous latitude is the same. On a regular polar cap the integral vanishes by Stokes. Thus both genuine polar endpoint relations are isotropic for one common flux pairing. On elliptic collars where the regular boundary problems are solvable, their full Dirichlet graphs are Lagrangian with conormal momentum as the other boundary variable. The version using complex conjugation fixes the signed flux convention for incoming and outgoing oscillations. This pairing alone does not prove a Fourier integral normal form, reflection phase, effective bound for a remainder, or full-sphere inverse.

## Global reconstruction from a single true scalar zero

The fixed-metric reconstruction on a disk is [R1107, Sections 2–3](../../visible-flex-larger-amplitude/results/R1107-a-radial-elliptic-disk-solves-the-entire-rounded-cup-and-its-marked-spatial-return-is-one-boundary-function.md). For the global statement let the material manifold be $S^2$, let $F=0$, and choose the positive scalar support $s=\sqrt W$. Put $b=B/s$ as a physical second form. Then $\det_gb=K$, and $\nabla_i s=-b_{ij}\nabla^jv$. Commuting the third covariant derivatives of $v$ and using the two-dimensional Gauss identity gives $\nabla_i b_{jk}-\nabla_j b_{ik}=0$. These are Gauss and Codazzi also where $K$ vanishes; the computation divides only by $s$. On the simply connected closed sphere integrate the flat tangent-normal connection and the resulting closed position form to obtain $X$ and $N$ with first form $g$ and second form $b$. The vector field $(\nabla^iv)X_i+sN$ has derivative $X_i$ in direction $i$, so one constant translation sets $X-O=(\nabla^iv)X_i+sN$ everywhere. Thus $|X-O|^2=2v$ and the support is strictly positive.

The radial projection $(X-O)/|X-O|$ has nonzero Jacobian everywhere since $s>0$. It is a local diffeomorphism from compact $S^2$ onto $S^2$, hence a covering. The target is simply connected, so the projection is a diffeomorphism. This proves spatial closure and embeddedness on the same true scalar solution. Reach, a sufficiently large motion, a fixed grip, and markings still need their quantitative checks. A table of meridian frames with a nonzero closure discrepancy does not give a single-valued global potential satisfying these hypotheses.
