# An upper heat barrier for the square of the large speed divided by the small speed

**Proved.** Use the [material heat flow](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md) on a smooth two-dimensional domain of curvature $K_g$, mapping into a smooth surface of curvature $K_S$. Retain its positive singular values $\lambda\ge\mu$, $J=\lambda\mu$, and set
$$
 w=\lambda+\mu,\quad a=\mu/w,\quad b=\lambda/w,\quad
 A=(I+P/J)^{-1},\quad P=g^{-1}U^*g_S,\quad
 \mathcal L=\tfrac12\partial_s-A^{ij}\nabla_{ij}.
$$
Here $A$ has eigenvalues $a,b$ in the singular frame, and $U_s=2A^{ij}\nabla_i\partial_jU$ denotes the evolution equation. In this proof $D$ is a function of the differential, unrelated to the initial diameter.
$$
                       D=\lambda^3/J=\lambda^2/\mu.
$$
For $\lambda<5\mu$, at a spatial maximum of $D$,
$$
      \mathcal L D\le D\big[(3a-1)J K_S-(3b-1)K_g\big].           \tag{1}
$$
At a repeated speed this means the inequality for every smooth lower test obtained from $|dU e|^3/J$ with $e$ a radially parallel unit field. Each such test also attains the spatial maximum there. In particular they suffice for the first-contact maximum principle.

* In the near-isometry regime of the linked flow the supremum of $D$ increases by at most a linear amount for short time, uniformly for bounded curvatures. No higher derivatives of the target curvature enter that estimate.
* In a planar limit on $\mathbb R^2\times(0,T]$, with positive speeds and $\lambda<5\mu$, if a finite upper bound on $D$ over the whole time interval is attained anywhere at $T$, the map is affine in space and stationary on the whole interval. No simultaneous lower area contact is needed.
* At a spatial maximum with $K_S=-1/.29866^2$, $K_g\ge-1/.299^2$, $J\ge1$ and $\lambda^2\le1.00032$, the right hand side in (1) is strictly negative. These are precisely the curvature thresholds relevant to the [saddle limits](./R940-the-volume-fraction-separates-both-pressure-laws-and-forces-saddle-tangents.md) and the repaired middle.

The constraint $D\le d_*$ is homogeneous of degree one under a world scaling. It amounts to $J\ge\lambda^3/d_*$ and can be imposed together with $J\ge1$ and a cap on $\lambda$. Since $D\ge\lambda$, a sequence with $J\ge1$ and $D\to1$ uniformly would have both speeds tending to one. The result does not produce that sequence. A pressure point of a positive-error limit need not have smooth curvature, saturation of $D$ has not been shown there, and a lower area test elsewhere can still cost a linear amount in time.

## Exact computation

Use normal orthonormal frames diagonalizing the derivative at a point. Put
$$
 \nabla dU^1=\begin{pmatrix}p&q\\q&r\end{pmatrix},\qquad
 \nabla dU^2=\begin{pmatrix}d&e\\e&f\end{pmatrix},\qquad
 J_1=\mu p+\lambda e,\qquad J_2=\mu q+\lambda f.
$$
For simple speeds set $\Delta=\lambda^2-\mu^2$ and $\delta=(\lambda-\mu)/w$. Let
$$
 T_1=\frac{(\lambda e-\mu p)(p-r)-2(\lambda q+\mu d)q}{w^2},
 \quad
 T_2=\frac{(\lambda f-\mu q)(d-f)-2(\lambda r+\mu e)e}{w^2}.
$$
These come from differentiating $A$ in the first and second directions in the evolution of the two diagonal entries of $dU$, respectively. For the commutator in entry $i$, the only nonzero curvature term is the one with transverse index $j$. It is $A^{jj}\lambda_i(\lambda_j^2 K_S-K_g)$, where $\lambda_1=\lambda,\lambda_2=\mu$. Indeed compare $\nabla_i\nabla_j(dU)_j$ with $\nabla_j\nabla_j(dU)_i$ using the symmetry of the Hessian. The curvature on the target index acts on $(dU)_j$ with arguments $(dU)_i,(dU)_j$, and the curvature on the domain covector index has the opposite sign. By the determinant and the simple-speed second differentials from the linked proof,
$$
 \begin{aligned}
 \mathcal L J={}&J(JK_S-K_g)
       +\frac{\mu(r-p-2e)J_1+\lambda(d-2q-f)J_2}{w^2},\\
 \mathcal L\lambda={}&b\lambda(\mu^2K_S-K_g)+T_1\\
 &-\frac{a[\lambda(q^2+d^2)+2\mu qd]+b[\lambda(r^2+e^2)+2\mu re]}
              {\Delta}.                                           \tag{2}
 \end{aligned}
$$
For the first line use $a\lambda^2+b\mu^2=J$ and expand $\mu T_1+\lambda T_2-2a(pe-qd)-2b(qf-re)$.

At a stationary point of $D$ freeze $D_*=D$ there. Write $G=J-h(\lambda)$ with $h(z)=z^3/D_*$, $c=h'(\lambda)=3\mu$ and $t=(c-\mu)/\lambda=2\mu/\lambda$. Then $G=0$, $\nabla G=0$, $e=tp$, $f=tq$, and $\mathcal L G=-(J/D)\mathcal L D$. The curvature contribution to $\mathcal L G$ is $J[(1-3a)JK_S+(3b-1)K_g]$.

To check the remaining terms, multiply the non-curvature part of $\mathcal L G$ by $\Delta/c$. Substituting in (2) first gives
$$
 \begin{aligned}
 &a[\lambda(q^2+d^2)+2\mu qd]+b[\lambda(r^2+e^2)+2\mu re]\\
 &\quad +\delta[\lambda er-(\lambda+2\mu)ep+
                       (\lambda+2\mu)dq-\lambda f q]
       +\frac{2\Delta}{\lambda}(ap^2+bq^2).
 \end{aligned}
$$
Here $h''/h'=2/\lambda$ gives the last positive term. Completing the two squares gives exactly
$$
    \lambda b\left(r+\frac{tp}{2b}\right)^2
     +\lambda a\left(d+\frac{q}{2a}\right)^2
     +\delta\frac{\mu^2 w}{\lambda^2}\,p^2
     +\delta\frac{\lambda(5\mu-\lambda)}{4\mu}\,q^2 .               \tag{3}
$$
This proves (1). The omitted $h''$ term for an affine function of $\lambda$ would leave a negative coefficient of $q^2$ for $t>0$.

At equal speeds the point is also a maximum of $\lambda$, since $\lambda\le D$ with equality there. The first spatial derivative of $U^*g_S$ vanishes covariantly since each squared unit directional length attains the same maximum. Thus $\nabla dU=0$ by the connection formula. Test with $|dU e|^3/J$ for any fixed unit vector at the point, extending by radial parallel transport in the domain. The symmetric second covariant derivative of this extension is zero there and (2) holds with the entire quadratic part zero for the fixed directional speed. This gives (1) for every indicated test.

For a closed domain the first-contact comparison with a strict linear barrier follows from the bounded curvature term, using the speed bounds of the linked short-time theorem. For the numerical sign in the statement, $\delta\le .00032/2.00032$. Thus
$$
       \frac{3a-1}{3b-1}=\frac{1-3\delta}{1+3\delta}
                  >.99904>(.29866/.299)^2 .
$$
This gives the strict negative sign. The same hypotheses at a spatial maximum of $\lambda$ give a negative curvature contribution $b\lambda(\mu^2K_S-K_g)$ since $\mu\ge1/\lambda$.

## The planar equality

Near a simple-speed contact with a constant upper bound, (1) on the two planes extends to $\mathcal L D\le c^i\nabla_i D$ for a locally bounded drift. In fact the Hessian quadratic in $\mathcal L D$ is nonpositive on the kernel of the linear map $\nabla dU\mapsto\nabla D$ by (3). This map is onto, with a smooth local right inverse using $e,f$ since the coefficients of those entries are both $-D\lambda/J$. Subtract the quadratic on the kernel projection to obtain the asserted drift. The strong maximum principle gives constancy in a backward neighborhood, and (3) now gives a zero Hessian there.

Near an equal-speed contact use instead $E=|dU|^2/2\le D^2$, also attaining its bound there. In the planes the quadratic
$$
     \mathcal L E=\lambda T_1+\mu T_2
                    -a(p^2+q^2+d^2+e^2)-b(q^2+r^2+e^2+f^2)
$$
is negative definite at equal speeds, hence nearby. Indeed at equality, multiplying by four gives two blocks
$$
      -3p^2-2r^2-6e^2+ep-3er+pr,\qquad
      -3f^2-2d^2-6q^2+fq-3qd+fd.
$$
Each is strictly negative away from zero by the two-variable square inequality, or the principal minors. Apply the strong maximum principle to $E$. This gives constancy and zero Hessian in a backward neighborhood also in this case.

Consequently the set attaining the bound for $D$ on a time slice is both open and closed if nonempty. It contains the whole slice at $T$. A backward neighborhood of any one point on a full slice gives full slices for a short time backwards. The set of full slices is relatively closed in $(0,T]$ by continuity at every spatial point. Hence every slice is full. Vanishing of the Hessian and the evolution equation give the assertions.


## An entry cost and one complete input

For any $u>0$ put $\Lambda=1+u$ and $\theta=1+.8u$. Consider the three inequalities
$$
              \lambda\le\Lambda,\qquad J\ge1,\qquad
                         D\le\theta^3 .                            \tag{4}
$$
They require $J\ge(\lambda/\theta)^3$. Thus at $\lambda=\Lambda$ the area is separated strictly from its floor. Conversely on the area floor $\lambda\le\theta$. The new inequality and the area floor can still both be sharp at $\lambda=\theta$. For a previous input with $\lambda\le1+u_0$, $J\ge1$, the choice $u=1.25u_0$ guarantees (4) on that same input since $D\le(1+u_0)^3$. Starting instead with $u=u_0$ could exclude an input with both old constraints sharp. For the entry estimate one may take $1.25u_0$ slightly larger to make the two upper inequalities strict.

Here is a second entry using the [certified full motion with a realized middle](./R940-full-motion-at-a-fixed-realized-middle-after-a-cartesian-correction-of-the-old-positions.md). Use the version through the physical $H_1$ and write $\epsilon=111.127073\cdot10^{-6}$. Keep the positions of that entire motion, including the bridge, and define a **new fixed comparison** $\widehat g=H_1/k^2$ with $k=1.000056$. Before any flow one has
$$
 k\sqrt{1-\epsilon}<\mu\le\lambda<k\sqrt{1+\epsilon}.
$$
Consequently everywhere throughout the motion,
$$
 \begin{aligned}
 \lambda&<1.000111566,\quad \mu>1.000000431,\quad
 J>1.000000863,\\
 D&<k(1+\epsilon)/\sqrt{1-\epsilon}<1.000222711,\\
 D^{1/3}&<1.000074232 .
 \end{aligned}
$$
Thus $u=.000112$ and $\theta=1.0000896$ work strictly. In fact
$$
 J-(\lambda/\theta)^3=
 J(1-D/\theta^3)>.00004609 .
$$
All these comparisons follow by squaring or cubing positive numbers. The shape, marked motion and reach $\ge.29869$ are unchanged. At radius $R=.29866$, the reference curvature now satisfies $R^2K_{\widehat g}\ge-(kR/.299)^2>-.99784$ by the [reach of the realized middle](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md). The sign check following (3) remains strict.

These are bounds at entry. The reference is a scaled induced metric of a $C^2$ position. If smooth inputs for the flow are wanted, smooth that position first and take its induced metric divided by the same $k^2$, fixing this comparison once. Smoothing in finite charts with a smooth partition of unity gives arbitrarily close $C^2$ positions, hence uniformly close first forms and Gaussian curvatures by the Gauss equation. The same operation on the compact family can be performed uniformly and continuously in time. Strict bounds persist, using radius $.29866$ for the smoothed family. For reach one may use compactness off the diagonal in the two-sided tangent ball test and the strict curvature margin for close points. Initial diameter and marked witnesses vary continuously in uniform norm. Thus the strict signs and (4) can be retained for smooth data. This last choice gives another fixed input, without any claim of metric refinement for it or a passage back to unscaled $H_1$.
