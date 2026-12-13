# The mixed second variation of integrated mean curvature and the fifth ambient row

**Proved.** The [ambient displacement with six columns](./R940-a-six-column-ambient-correction-with-full-time-control-of-area-and-three-mirror-lengths.md) can enforce **total mean curvature in addition to area and three marked lengths** with the quantitative test below. The input consists of integrals at the original poses and bounds on the physical coordinate box, reach and diameter. In particular no spatial differentiation of the principal directions or of the curvature is needed. A second-variation formula also gives an error estimate for material interpolation independently of the special ambient ansatz.

## Variation in material positions

For a closed oriented $C^2$ immersion $X$ write $S=dN$ in the identification by $dX$, so the outward sphere has positive curvatures. Put $H=\operatorname{tr}(S)/2$, $K=\det S$, $M(X)=\int H\,dA$. For $C^2$ vector fields $V,W$ **along** the immersion let $w_V$ be the tangent vector dual to the one-form $N\cdot dV$ in the induced metric. In affine position coordinates one has
$$
\begin{aligned}
   DM_X[V]&=\int K N\cdot V\,dA,\\
   D^2M_X[V,W]&=\int \left\langle (\operatorname{cof} S)w_V,w_W\right\rangle\,dA .
\end{aligned}                                                       \tag{1}
$$
These are derivatives with respect to the embedding functions, so a nonlinear path has the additional $DM_X[\ddot X]$ in its second derivative. In particular the bilinear form in (1) uses **only first derivatives of both displacements**. A translation or infinitesimal dilation in either slot makes it zero.

For a proof, first take smooth data. Tangential first variations integrate to zero by invariance under reparametrization. For $V=fN$, $\dot N=-\nabla f$, $\dot{dA}=2Hf\,dA$ and $\dot S=-\nabla^2 f-f S^2$ in tangent endomorphism coordinates. Indeed differentiating the normal pairings gives the first identity, differentiating the induced metric gives $2f S$ with indices lowered, and differentiating $dN=dX\,S$ and taking the tangential part gives the last identity. Integrating the trace and using $2H^2-\operatorname{tr}(S^2)/2=K$ proves the first formula.

Under $W$ we have $\dot N=-w_W$. For a fixed constant vector $c$ the two-form $(c\cdot N)K\,dA$ is the pullback by $N$ of the standard sphere area form multiplied by the coordinate $c\cdot n$. Its derivative is the exterior derivative of the pulled-back contraction of that form with $\dot N$. This follows by differentiating the pullback in two coordinates, since a two-form on the sphere is closed. In an oriented orthonormal principal frame $e_1,e_2$ with eigenvalues $k_1,k_2$, the contracted one-form evaluated at $e_j$ is
$$
          (c\cdot N)\,N\cdot(-w_W\times k_j e_j).
$$
Now take the three Cartesian unit vectors in turn for $c$, multiply by the corresponding fixed material components of $V$, and integrate by parts. The result is the sum of $k_2(w_V)_1(w_W)_1$ and $k_1(w_V)_2(w_W)_2$ integrated in area. This proves (1), also at umbilics. Smooth approximation in $C^2$ suffices for the stated regularity: the formula for $M$ in charts is smooth in the first and second jet on the immersion set, and its first two position derivatives converge under this approximation together with the displayed integrals.

For example on the straight chord $X_t=X_0+tV$ of two positions suppose all chord poses have area at most $A_*$, absolute principal curvatures at most $1/R_*$ and $\|w_V\|\le q$ everywhere. Then
$$
 \left|M(X_t)-(1-t)M(X_0)-tM(X_1)\right|
                    \le\frac{t(1-t)A_*q^2}{2R_*}.
$$
This is the scalar second derivative interpolation bound. A useful choice of $q$ is the supremum of the norm of $dV$ after subtracting **any pointwise scalar multiple of $dX_t$**, since the normal component does not see that multiple.

## Computing the extra row

Use the notation and the same physical scale $s$ of the linked six-column proof. Add row five, with nonzero original $M$, to the normalized matrix $J$:
$$
      J_{5,i}=M^{-1}\int K N_i X_i\,dA,\qquad
      J_{5,i+3}=M^{-1}\int K N_i X_i^3/(3s^2)\,dA .
$$
Its right-hand side is $M^*/M-1$ for the desired total $M^*$. The first three entries sum to one by scaling. To evaluate this on a disk of dimensionless positions $x=X/s$, choose first derivatives $U,V$ with $q=V\times U$ in the chosen normal orientation. Write $a=U^2$, $b=U\cdot V$, $c=V^2$, $d=ac-b^2$, and $P,B,D$ for the three second derivatives in that frame, up to any added tangent vectors. With $p=q\cdot P$, $l=q\cdot B$, $k=q\cdot D$ one has the dimensionless densities
$$
       m=-\frac{cp-2bl+ak}{2d},\qquad
       \mathcal K=\frac{pk-l^2}{d^2},\qquad
       \mathcal K q_i x_i,\quad \mathcal K q_i x_i^3/3 .
$$
Here $m$ is the total-mean-curvature density, $\mathcal K$ the Gaussian curvature, and the last six terms are the variation densities. On using a divided angular derivative one includes its removed factor in the measure, exactly once for each integral. Multiply each integral by $s$ and the covering symmetry factor. This is a direct consequence of (1) and the two fundamental forms. In particular $d$ in the mean density is the squared area norm, not its square root.

## A full motion with five exact integrals

Form a continuous right inverse $P$ of the new five-row matrix when it has full rank, and compute $D,B,L_0,L_1$ with **all five** inputs as in the [four-row test](./R940-a-six-column-ambient-correction-with-full-time-control-of-area-and-three-mirror-lengths.md#inputs-and-four-rows). Below these letters refer to the bounds there, independent of the disk notation above. With original area $A$, original reach at least $R$, define
$$
  R_*=\frac{(1-\delta)^2}{(1+\delta)/R+2(L_0+L_1\eta)/s},
  \qquad
  Q=\frac{A(1+\delta)^2}{|M|R_*(1-\delta)^2}.
$$
One may use uniform upper bounds for $Q$ and lower bounds for $R_*$. A sufficient system is
$$
\begin{gathered}
       D+B\eta\le\delta\le .01,\qquad
       \max(3.1,Q/2)\delta^2\le\eta,\\
                     \max(6.3,Q)B\delta<1.                         \tag{2}
\end{gathered}
$$
It gives a continuous choice of actual ambient cubics for a continuous motion with the uniform bounds, keeping all five targets exact. The pointwise metric, marked, unmarked and diameter costs of the four-row theorem are unchanged, and the reach remains at least $R_*$. If $Q\le6.2$ the two numerical constants in the contraction test need no enlargement.

Indeed the whole convex hull of zero and the trial coefficient box $P(d_{\rm rhs}+e)$, $\|e\|_\infty\le\eta$, has slope changes at most $\delta$ and ambient Hessian norm at most $2(L_0+L_1\eta)/s$. Hence the chord proof gives the common $R_*$ on the hull. On each intervening immersion the original-to-current differential has minimum stretch $1-\delta$ or larger, and its area is at most $A(1+\delta)^2$. For a fixed coefficient increment with ambient derivative norm at most $a_0$ in the original box, the vector $w$ at any intervening immersion has norm at most $a_0/(1-\delta)$. Thus (1) bounds the mixed second derivative of the fifth ratio by $Q a_0 b_0$ for two such increments. Taylor integration from zero gives the fifth remainder bound $Q\delta^2/2$ and its Lipschitz bound $Q\delta B$ in $e$. The other four bounds are identical to the earlier theorem. This proves (2) by the same contracting iteration, and uniform convergence gives continuity in $C^2$. The fifth ratio can also be divided by a different fixed nonzero scale if $M$ vanishes, making the parallel change in the row, target discrepancy and $Q$.

The correction is conditional on the actual right inverse and inequalities. In particular the small [seventh-level four-row estimate](./R940-the-seventh-physical-field-reduces-all-three-true-mirror-errors-below-0-02921-ppm.md) alone does not bound the new fifth residual or give full rank for the augmented matrix.