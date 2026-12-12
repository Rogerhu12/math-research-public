# R2156. An explicit right inverse for the angular metric on complete physical parallels

**Proved.** On a closed material annulus, the angular Gram entry of an immersed movie can be set exactly equal to any prescribed positive entry by one scalar multiplication and one orientation-preserving reparametrization on each entire parallel. The differential of this operation gives a bounded explicit right inverse and a projection for any genuine Cartesian shape direction. The resulting exact quadratic error formula allows one to test the two other Gram entries on the physical surface. This construction applies to the whole R2151 shoulder, including both R2291 contacts and their complete longitudes. It also applies across its shoulder–cap seam on any closed annulus away from the pole. It makes no assertion that the other two entries have decreased.

## Exact parallels and transverse data

Write $F(x,q)$ in material coordinates, with $q\in\mathbb R/2\pi\mathbb Z$. Put $v=|F_q|$, $v_*=\sqrt{g_{*qq}}$, $L=\int_0^{2\pi}v$, $L_*=\int_0^{2\pi}v_*$, $\lambda=L_*/L$. For each $x$ let $\psi(x,0)=0$ and define it by
$$
 \int_0^{\psi(x,q)}v(x,u)\,du=\lambda(x)^{-1}\int_0^q v_*(x,u)\,du .
$$
Strict positivity and the common total on the two sides make $\psi$ an increasing degree-one circle diffeomorphism. For any chosen smooth center $C(x)$ set
$$
 Y=C+\lambda(F(x,\psi)-C).
$$
Differentiation gives $|Y_q|=v_*$, at the end of every revolution as well as in its interior. If $F$ already has the requested speed, then $Y=F$. Smooth dependence follows by the implicit function theorem and differentiation under the integral. A spatial $C^2$ movie with continuous $F_{xxq}$ and the corresponding angular derivatives on the annulus suffices for the stated spatial $C^2$ operation. R2151 has this regularity piecewise in the meridian, with the three transverse Cartesian traces agreed as functions of longitude at each joint. The positive longitudinal speed has a uniform lower bound on each closed nonpolar annulus, throughout the compact time interval. A spatial cutoff on a larger annulus extends $Y-F$ as a closed-surface $C^2$ displacement equal to this construction on the chosen smaller annulus. If the waist is included, apply the rule equivariantly across its reflection. Taking $C$ as the angular mean respects the meridian and waist reflections. Time continuity and $Y_0=F_0$ follow directly for $g_*=F_0^*e$. [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md)

There is also an explicit transverse correction along any finite collection of disjoint interior parallels. On each, let $T=Y_q/v_*$ and take $D$ to be the normalized projection of $F_x(x,\psi)$ onto $T^\perp$, which is nonzero by immersion. Assign
$$
 B={g_{*xq}\over v_*}T+
 \sqrt{g_{*xx}-{g_{*xq}^2\over v_*^2}}\,D.
$$
Then $|B|^2=g_{*xx}$ and $B\cdot Y_q=g_{*xq}$. On disjoint collars of the parallels $x_i$, add $(x-x_i)\chi_i(x)(B-Y_x)(x_i,q)$, where $\chi_i=1$ near $x_i$. This preserves $Y,Y_q$ and replaces $Y_x$ by $B$ on that complete circle. It gives all three Gram entries exactly there for the entire movie, with zero initial correction. Angular smoothness of the traces supplies the required two derivatives of the added field. Bounds on the resulting curvature, strain outside these circles and global embedding require a separate check.

## Quantitative linearized projection and a physical error test

Put $G=|F_q|^2$, take a trial Cartesian field $W$, let $H$ be a desired scalar first variation of $G$, and use angular averages $\langle\cdot\rangle$. Define
$$
 k={H-2F_q\cdot W_q\over2v},\qquad
 a={\langle k\rangle\over\langle v\rangle},\qquad
 b(q)={1\over v(q)}\int_0^q(k-av)\,du,\qquad
 Z=W+a(F-C)+bF_q .
$$
The integrand has zero mean and the field is single-valued. Since $(bv)_q=k-av$, direct differentiation yields $2F_q\cdot Z_q=H$. For $H=0$ this sends any material displacement into the kernel of the angular linearization and fixes every field already in the kernel. For $H=g_{*qq}-G$, the exact remaining angular discrepancy after adding the finite displacement $Z$ is $|Z_q|^2$. Thus its angular relative error is at most $10^{-11}$ whenever $|Z_q|/v_*\le\sqrt{10^{-11}}$. This tests actual physical jets and does not use a Darboux residual.

Here are bounds for implementing the projection and its transverse derivative. On a parallel write $m=\min v$, $M=\max v$ and use supremum norms in $q$. The primitive of a zero-mean function, based at $0$, is bounded by $\pi$ times its supremum norm, by integrating from the closer end of the period. Therefore
$$
 |a|\le\|k\|/m,\qquad
 \|b\|\le {\pi\over m}(\|k\|+M|a|),\qquad
 \|b_q\|\le(\|k\|+M|a|+\|v_q\|\|b\|)/m.
$$
Differentiating the averages and the same based primitive gives
$$
 |a_x|\le(\|k_x\|+|a|\|v_x\|)/m,\qquad
 \|b_x\|\le{\pi\over m}(\|k_x\|+M|a_x|+|a|\|v_x\|)
                       +{\|v_x\|\|b\|\over m}.
$$
All coefficients are computable on the specified surface. For a radial scalar $f$, the homogeneous projection obeys $\Pi(fW)=f\Pi(W)$. Consequently only $f,f'$ enter the two remaining linearized Gram equations. The full finite update in those two entries is obtained by adding $2F_x\cdot Z_x+|Z_x|^2$ and $F_x\cdot Z_q+F_q\cdot Z_x+Z_x\cdot Z_q$ respectively. This reduces the system for the actual two spatial fields while retaining all angular modes. No error rate for those fields follows from the angular calculation alone.
