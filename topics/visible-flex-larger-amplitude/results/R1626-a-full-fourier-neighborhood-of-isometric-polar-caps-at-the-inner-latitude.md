# R1626. A full Fourier neighborhood of isometric polar caps at the inner latitude

**Status: proved.** On the fixed R1600 cap $x\ge 3.5$ put $R=r(3.5)$ and $H=-z$, $D=-b(r)\cos2q$, $S=-b(r)\sin2q$. Prescribe an arbitrary smooth real boundary height

$$
 f(q)=c+H_b+aD(R,q)+b_1S(R,q)
       +\sum_{k\ge4}(c_k\cos kq+d_k\sin kq).
$$

Then the complete fixed metric $g_e$ has a strictly convex isometric height solution with this boundary value, a regular orientation-preserving horizontal development and an embedded spatial disk, provided

$$
 |a|\le .332,\quad |b_1|\le .025,\qquad
 \frac1R\sum_{k\ge4} k\sqrt{c_k^2+d_k^2}\le .010,\qquad
 \frac1{R^2}\sum_{k\ge4} k(k-1)\sqrt{c_k^2+d_k^2}\le .030.       \tag{1}
$$

A smoother-than-needed boundary trace is assumed to use the polar Dirichlet regularity statement directly. Every finite Fourier polynomial is included. The higher harmonics can have independent phases. The two quantitative norm bounds in (1) also cover smooth traces with infinitely many modes. The boundary conditions form a convex set, and along every smooth finite-parameter path of such data the normalized embeddings are strongly continuous in the spatial $C^2$ topology. In particular the original cap and all nine inner Fourier traces described below belong to one path-connected set of genuine isometric disks at the enlarged cut. This removes the entire erroneous Cartesian layer near $x=3.94$ from the part that has to be supplied by an equatorial solver.

## Harmonic extension and comparison

Let $\rho$ be the material radius scaled by $R$. Lift the sum over $k\ge4$ to the material disk by multiplying the $k$-th term by $\rho^k$, and call the extension $J$. A term is the real part of a holomorphic monomial in the regular Cartesian material coordinates, so the Euclidean gradient and Hessian operator norms satisfy

$$
 |\nabla J|\le .010\,\rho^3,\qquad
 |\nabla^2 J|_{\rm op}\le .030\,\rho^2.
$$

Indeed a term of amplitude $A_k$ has gradient norm $k A_k\rho^{k-1}/R$ and Hessian spectral norm $k(k-1)A_k\rho^{k-2}/R^2$. The same estimates apply in operator form at the pole by continuity. Absolute convergence of the two derivative sums makes these estimates valid for the indicated smooth infinite series.

For a real scalar $L$ use the comparison height
$f_L=c+H_b+L(H-H_b)+aD+b_1S+J$.
Write $Q(v)=\det_g\nabla^2v+K|dv|_g^2$, so the Darboux equation is $Q(v)=K$. The directed calculation verifies a lower height with $L=L_u$ and $Q(f_{L_u})>K$, and an upper height with $L=L_d$ and $Q(f_{L_d})<K$. Both comparison Hessians are positive throughout the cap. Since $H-H_b\le0$ and $L_d<L_u$, the two barriers have the required order and share the exact prescribed trace.

For clarity, in the polar orthonormal frame of the **Euclidean material disk**, let $\gamma_{ij}$ be the two-component Christoffel corrections of $g$ relative to the Euclidean connection. If $H^0_{ij}$ and $p^0$ are the Euclidean Hessian and gradient of the trial scalar, the intrinsic Hessian is $H^0_{ij}-\gamma_{ij}\cdot p^0$. The calculation encloses each of the two gradient components of $J$ in the symmetric interval of radius $.010\rho^3$ and each raw Hessian component in the interval of radius $.030\rho^2$. It carries these intervals through the connection correction using the actual metric. To bound the gradient, a positive definite Hessian places its maximum gradient norm on the boundary: an interior stationary value of $|df_L|^2$ has $\nabla^2 f_L(\nabla f_L,\cdot)=0$, hence $df_L=0$. At the rim the estimate on the second angular derivative of $J$ is $|J_{qq}|\le R^2|\nabla^2 J|_{\rm op}+R|\nabla J|$.

The original material metric and $D,S$ allow each $q$ to be folded into $[0,\pi/2]$ using the old half-turn and reflection, with the sign of $b_1$ allowed to switch. The unrestricted derivative intervals for $J$ cover either orientation. A quarter turn changes $(a,b_1)$ into $(-a,-b_1)$ and preserves the allowed higher-mode bounds. Hence it suffices to test $0\le a\le e$, $|b_1|\le .025$, independently of all high-mode phases.

The calculation divides $[0,e]$ into eight equal closed intervals and the material radius into eight consecutive ranges for the derivative bounds. The frozen Taylor enclosure is used in $3.5\le x\le16$ and the invariant polar ray covers $16\le x<\infty$ including the limiting pole in regular material coordinates. The full angular range and the strict boundary conditions are evaluated with outward rounded intervals. The two accepted scale pairs for (1) are $(L_d,L_u)=(.90,1.10)$ in the first four amplitude cells and $(.85,1.16)$ in the last four. Over all cells the barrier squared gradient is less than $.998$, and the boundary turning margin
$\kappa_g(1-f_s^2)-|f_{ss}|$ exceeds $.2907$. Here $s$ is intrinsic arclength on the prescribed boundary. In the smaller neighborhood $|b_1|\le .004$ and with the two right-hand sides $.0075,.021$, all eight cells accept $(.90,1.10)$, with squared gradient below $.923$ and turning margin above $.3096$.

Together with positive $K$ on this material disk, these are the subsolution, supersolution, positive projection and positive boundary-turning hypotheses in the R1604 application of Guan's Dirichlet theorem. The same regular polar approximation gives a unique convex solution and the flat metric $g_e-dw^2$ develops on the simply connected disk. Its positively turning boundary has total turning $2\pi$ by degree and continuation from the original disk. The planar boundary is consequently simple and strictly convex, and the orientation-preserving interior development is one-to-one by degree. The spatial graph is therefore embedded. At a fixed admissible smooth boundary value the Dirichlet linearization is elliptic without a zero-order term, and its zero-boundary kernel is zero by the maximum principle. The R1604 regularity and normalized development then give the asserted continuous dependence. Smooth finite-parameter paths suffice for all the particular words in this result. [R1604](R1604-four-finite-isometric-polar-caps-and-a-scalar-normal-interface.md) and [R1610](R1610-a-disk-of-finite-polar-cap-isometries-and-uniform-spatial-interface-bounds.md).

## The nine actual inner traces and the remaining interface

The [R1622 inner-trace solves](R1622-finite-work-transmitted-by-the-true-polar-disks-and-their-adjoining-thick-collar.md) stored the complete measured Fourier corrections through frequency 168 for three physical R1619 Cartesian annuli and each of the amplitudes $0,.16,.28$. Freeze each stored Fourier coefficient by its exact binary rational value. Project away the components outside the specified physical two-mirror symmetry, or the fourfold symmetry in the terminal case; the [reproduction record](../notes/2026-12-10-r1626-whole-polar-cap-dirichlet-response.md) records the size of that projection. The constant mode is a free vertical translation. If $u_2$ is the real degree-two **cosine amplitude** of the stored correction, replace $a$ by $\alpha-u_2/b(R)$ and retain all the higher allowed modes unchanged. This equality gives the precise physical boundary used in the theorem, including the small difference from treating a floating shape as an exact continuum object.

Across the three words the resulting values at $\alpha=.16$ lie in $(.1581,.1592)$ and those at $\alpha=.28$ in $(.2893,.2898)$. The terminal value stays zero. The actual first and second higher-mode moment bounds lie below $.00741,.02041$, respectively. Thus all nine explicit traces belong even to the smaller neighborhood. An additional independent nine-word interval calculation verifies their full disks directly using $(.90,1.10)$ in every case, with squared barrier gradient below $.889$ and positive turning margin above $.3594$. Both comparisons evaluate the full cap rather than only its rim. Any convex interpolation between these boundary words, with the same structural constraints, has the same complete fixed-metric solution.

The outward conormal of each solution lies between the two barrier conormals. For this direct nine-word calculation their pointwise separation is less than $.157$. This existence-level estimate does not resolve the finer normal mismatches in the Cartesian fits. The [coupled calculations](../notes/2026-12-10-r1626-whole-polar-cap-dirichlet-response.md) instead differentiate the complete numerical cap equation at each stage and feed its Dirichlet-to-normal matrix into the free annulus fit. Equality of the true normal and the whole fixed metric on the adjoining annulus, its target normal tube, and the same-input refinement of a closed movie remain open.
