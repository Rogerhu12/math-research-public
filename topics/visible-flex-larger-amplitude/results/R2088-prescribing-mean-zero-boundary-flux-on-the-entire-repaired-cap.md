# R2088. Conormal control of exact polar caps along the entire repaired movie

**Proved.** The full R2080 movie admits an alternative local parameter for its actual cap solutions. At each physical phase an arbitrary sufficiently small mean-zero function on the material rim can be prescribed as a change of its reference conormal flux. An exact isometric embedded cap on the entire original disk realizes that function plus a uniquely determined constant. The constant vanishes at first order and is bounded quadratically in the prescribed change. The perturbation size can be chosen uniformly in phase. Consequently in a shoulder solve the cap can supply its boundary height as an output when the mixed boundary derivative is prescribed as an input. The shoulder must still meet that height and the scalar compatibility condition.

**The linearized equation of the true physical disk.** Use the convex downward height $u$ of the actual R2080 cap at one time. Set $p=\sqrt{1-|du|_g^2}>0$, $B=(\nabla^2_g u)^\sharp/p$, and $P=(\operatorname{tr} B)I-B$. Then $B$ is the shape operator for the corresponding normal, $P$ its positive cofactor, $PB=KI$ and $\operatorname{div}P=0$ by Codazzi. Differentiating $p^2$ gives $\nabla p=-B\nabla u$. All quantities here come from the exact Dirichlet cap. With
$$
 \mathcal F(u)=\log\det_g\nabla^2u-\log K-\log(1-|du|_g^2)
$$
the reference linearization has the divergence representation
$$
 Lw=(\nabla^2u)^{-1}:\nabla^2w+
 {2\langle\nabla u,\nabla w\rangle_g\over p^2}
 ={p\over K}\operatorname{div}(A\nabla w),\qquad A=p^{-2}P .
$$
Indeed the second-order coefficient on the last right hand side is $P/(pK)$, and $P\nabla p=-K\nabla u$ gives exactly the displayed drift. The tensor $A$ is symmetric positive definite on the whole compact disk. Elliptic bootstrap gives the coefficient regularity used here, including at the finite-regularity pole of R1878.

Let $\nu$ be the outward unit material conormal and set $\mathcal Nw=\langle A\nabla w,\nu\rangle$. If $w_f$ solves the homogeneous linearized equation with boundary value $f$, Green's formula shows
$$
 \int_{\partial M} f\,\mathcal N w_h\,ds
 =\int_M \langle A\nabla w_f,\nabla w_h\rangle\,dA .
$$
Thus the true Dirichlet-to-conormal map is symmetric nonnegative, its nullspace consists exactly of constant functions, and its range consists of boundary data with zero integral. For the range assertion, solve the uniformly elliptic Neumann problem with these conormal values and normalize at the pole. The weak solution exists by the energy form and Poincaré's inequality on functions modulo constants. Boundary and interior Schauder regularity give $C^{2,\alpha}$ for boundary data in $C^{1,\alpha}$ and fixed small $\alpha$. In particular this is an isomorphism from $C^{2,\alpha}(\partial M)/\mathbb R$ onto $C^{1,\alpha}_0(\partial M)$. With inward direction $n=-\nu$ from R2060, the corresponding signed inward quantity is $p^{-2}(B_{TT}\partial_n w-B_{Tn}\partial_T w)$. Its coefficient of the true transverse height derivative is strictly positive.

**The full nonlinear perturbation.** Keep $A,\mathcal N$ fixed at the reference cap. Given a small $\xi\in C^{1,\alpha}(\partial M)$ with $\int\xi\,ds=0$, solve for the physical height increment $w$ and a real scalar $c$:
$$
 \mathcal F(u+w)=0,\qquad \mathcal Nw=\xi+c,\qquad w(o)=0,
$$
where $o$ is the material pole. The last condition fixes the vertical translation of the new graph. The derivative in $(w,c)$ at zero is $(Lv,\mathcal Nv-\gamma,v(o))$. It is bijective. For data $(f,h,m)$ choose
$$
 \gamma={\int_M (K/p) f\,dA-\int_{\partial M}h\,ds\over |\partial M|}.
$$
The Neumann compatibility for $\operatorname{div}(A\nabla v)=(K/p)f$ with flux $h+\gamma$ is now satisfied. Its unique solution modulo constants can be set to $v(o)=m$. The same elliptic estimates give a bounded inverse. The implicit function theorem therefore produces the unique nearby solution $(w,c)$ with smooth, in fact analytic, dependence on $\xi$. For a mean-zero variation, the derivative of $c$ is zero by the displayed compatibility formula with $f=0$. On a smaller neighborhood the second derivative of the solution operator is bounded, so $|c|\le C\|\xi\|_{C^{1,\alpha}}^2$.

The reference disk and coefficient tensors depend continuously in the needed spaces along the compact R2080 trajectory. This follows either by applying the Dirichlet implicit theorem with two more spatial derivatives (available from the $C^{4,\mu}$ metric and $C^{2,\mu}$ curvature) or by the corresponding Schauder estimates. Compactness supplies a common small neighborhood and a common quadratic constant. Strict convexity, spacelikeness and positive projected boundary turning persist for the perturbed heights. Developing the projected flat metric with the original normalized frame again gives embedded isometric disks. A continuous small perturbation in time gives a strong spatial $C^2$-continuous physical cap movie, and zero data at the two endpoint times preserve both marked endpoint caps. The flux being controlled is explicitly the conormal of the increment measured with $A$ frozen at the reference solution. No nonlinear identity setting $c$ identically to zero, or equality to the curvature traction of R2076, is asserted.

**Physical inputs.** [R2080](R2080-exact-selection-of-the-repeated-repaired-midpoint-and-the-two-adjacent-cap-slabs.md) fixes the actual reference family; [R2060](R2060-projected-turning-and-conormal-recovery-on-the-repaired-polar-rim.md) gives the scalar height-and-conormal matching of its second jets; [R2076](R2076-a-weak-boundary-flux-for-two-physical-darboux-comparison-heights.md) treats the separate curvature traction used in the mixed-annulus feasibility test.
