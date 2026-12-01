# Two freely moving endpoint surfaces on the registered B1 metric

The material sphere and the target first form are fixed. The target in this application is the actual registered B11 first form already used by B1. Both physical endpoints are allowed to change. The following construction gives whole-image material and geometric bounds for those changed endpoints before any assertion about their first forms or thickness.

## One position on the whole material sphere

Choose $c_j\in\mathbb Q^3$, $d_j\in\mathbb Q_{>0}$, and define, for $s\in S^2$,

$$
 k_j(s)=(d_j+|s-c_j|^2)^{-3},\qquad
 \phi_j=k_j/\sum_i k_i,\qquad X_e(s)=\sum_j\phi_j(s)P_{ej}
 \quad(e=0,1).
$$

Binary controls specify exact rational inputs. Both maps are single regular functions of the ambient material coordinates on the entire sphere. Their differential can lose rank, and embeddedness and reach are separate requirements. Each endpoint lies in the convex hull of its own controls. Consequently its whole diameter is bounded by $U_e=\max_{ij}|P_{ei}-P_{ej}|$, including material points omitted from every computational grid.

For one continuation let $z(t)=10t^3-15t^4+6t^5$ and let $b_i$ be the four cubic Bernstein weights at $z(t)$. For a returned spatial path $Y(t,s)$ use the actual position

$$
 F(t,s)=(b_1+b_2)Y(t,s)+b_0X_0(s)+b_3X_1(s)
              +\sum_j\phi_j(s)(b_1D_{1j}+b_2D_{2j}).
$$

The two middle arrays are spatial displacements. All four Cartesian arrays are independent. Every native material derivative is taken on this one function. At either end the donor coefficient is zero. The old source first form remains the target for the complete family, including the replacement at $t=0$. The new normal-test radius is computed from the new first body. A conservative test at $U_0/10$ suffices for the diameter-dependent radius. The previously reported bound for the old endpoint supplies no radius to this formula.

## A physical image change with a convex finite control condition

Take two fixed material labels $a,b$, let $s_j=\phi_j(a)-\phi_j(b)$ and fix a unit vector $v$. For $h>0$ the finite simultaneous constraints

$$
 v\cdot\sum_j s_jP_{1j}\ \ge\ (1+2h)|P_{0i}-P_{0k}|\qquad(\text{all }i,k)
$$

imply both $\delta_E\ge hU_0$ and $\delta_{\rm mat}\ge hU_0$ for the actual two endpoints, with translations and both components of $O(3)$ allowed. Indeed the terminal witness chord has length at least $(1+2h)U_0$. The first image has diameter at most $U_0$. Hausdorff error $\epsilon$ after any rigid motion can change the diameter by at most $2\epsilon$. The material supremum after the same motion is at least its image Hausdorff error. In particular this witness measures an actual image change. It does not depend on the magnitude of any material sliding. This is one sufficient way of driving macro motion and does not impose a diameter difference on all admissible families.

These inequalities define a convex set in the two complete control arrays, since each right side is a norm. A line through a feasible point intersects it in an interval. Alternatively retain a desired new initial array and repair the terminal array after a joint finite step. If $s\ne0$ and the scalar support deficit is $d>0$, the least sum of squared terminal-control corrections for this oriented inequality is

$$
 \Delta P_{1j}=d\,s_jv/\sum_i s_i^2.
$$

Cauchy–Schwarz gives the lower cost $d^2/\sum s_i^2$, attained by this formula. The sum of the corrections vanishes. In the real solver the line search and this projection are floating proposals. Endpoint bounds below are evaluated again on each stored position.

## Two endpoint certificates

Take rational labels on both stereographic hemispheres. Their position coordinates are rational. For an efficient enclosure replace each unnormalized $2^{40}k_j$ by its integer floor $m_j$. With $M=\sum m_j>0$, omitted mass is smaller than the number of centres $N$. In a coordinate with control range $L$, replacing the exact normalized average by the normalized floor average changes its value by at most $NL/M$. Rounding both the controls and the final quotient to a $2^{-36}$ lattice adds at most $2^{-36}$ per coordinate. These estimates enclose the actual endpoints at each selected label. Apply the existing directed Davenport calculation separately to proper and improper rotations on the same labels and subtract the uniform position errors on both ends. Taking the smaller of the two results gives a material lower bound. Divide by $U_0$ for a conservative ratio.

The minimum directional width $w(K)=\min_{|v|=1}(\max_Kv\cdot x-\min_Kv\cdot x)$ supplies an independent image test. It is invariant under every rigid motion and changes by at most twice Hausdorff distance. Any one rationally specified direction evaluated on the controls therefore bounds $w(X_e)$ above. To obtain a lower bound, take measured chords $u_i$ from the rounded positions. The minimum of $\max_i|v\cdot u_i|$ on the unit sphere equals the radius of the largest origin-centered ball in $\operatorname{conv}\{\pm u_i\}$. If the vectors span $\mathbb R^3$, its reciprocal is the greatest norm in the bounded polar $|u_i\cdot x|\le1$. The maximum is attained at a vertex, found by three independent equalities with signed right sides and verification of every inequality. Subtract twice the uniform endpoint-position error after restoring the lattice scale. Missing span gives the zero lower bound. Compare each inner diameter or minimum width with the other endpoint's outer bound in both directions. Half any positive excess is a lower bound for $\delta_E$, independently of correspondence. Neither endpoint certificate asserts a continuous Gram or rolling-ball bound.

## Approximation of a given spatial endpoint

The use of positive rational weights does not require an axisymmetric or convex endpoint. To see precisely which resolution is involved, let $X:S^2\to\mathbb R^3$ be $C^2$ and use a common parameter $d>0$ in the rotational kernel $k_d(s,p)=(d+|s-p|^2)^{-3}$. Its surface integral, independent of $s$, is

$$
 M_d=\tfrac\pi2\bigl(d^{-2}-(d+4)^{-2}\bigr).
$$

For every fixed material chord radius $r>0$, the mass outside $|p-s|<r$ divided by $M_d$ tends uniformly to zero as $d\downarrow0$. Thus the normalized averaging operator converges uniformly to the identity on continuous functions. It commutes with every simultaneous rotation. Differentiating the rotation action once or twice shows that it also converges on the first two rotation derivatives of $X$. The three coordinate rotation fields span each tangent plane, so this is $C^2$ convergence on the sphere.

For each fixed $d$, choose a fine positive quadrature with rational sphere sites and rational masses. The kernel and its first two derivatives in $s$ are uniformly continuous on the compact product; the numerator and denominator and their first two derivatives converge uniformly to the corresponding integrals. The positive denominator preserves this convergence under division. Rational masses can be realized by integer repetitions of sites after a common scaling. Use controls $X(c_j)$ or sufficiently close rational controls. With the former, $U_e$ lies below the diameter of $X$ and approaches it as the sites become dense. With control errors at most $e$, the upper comparison changes by at most $2e$. The same sites and weights work for two endpoints by uniform approximation of both coordinates. This endpoint approximation does not produce an isometric path, a rate for a particular finite control set, or a uniform-in-time reach certificate. The interior physical motion, its three Gram components and both orders of the normal-ball inequalities are still determined on the actual family.

## Regularized material pairs on a complete rational endpoint

The normal-chord characterization of reach and its short-bond normalization are used in the existing R938 two-jet chord construction. The following applies them to the same **global positive rational endpoint** that supplied the two image bounds above. It gives an explicit rational extension across the material diagonal and a finite strict-margin test on the full product of spheres. All coefficients here specify the real position, including any binary floating coefficients interpreted as exact rationals.

Use either stereographic chart
$$
 s_\epsilon(x)=\frac{(2x_1,2x_2,\epsilon(1-|x|^2))}{1+|x|^2},\qquad \epsilon\in\{-1,1\}.
$$
Write $m_j=1+d_j+|c_j|^2$. On that chart the squared-width expression $d_j+|s_\epsilon(x)-c_j|^2$ equals $A_j(x)/(1+|x|^2)$, where
$$
 A_j(x)=m_j-2\epsilon c_{j3}-4c_{j,h}\cdot x+(m_j+2\epsilon c_{j3})|x|^2
 \ \ge\ d_j(1+|x|^2).
$$
The common cubic factor cancels in the normalized weights. Thus $Y(x)=\sum_jP_j A_j^{-3}/\sum_jA_j^{-3}$, with a positive denominator on every finite chart rectangle.

For $q=x+hv$, set
$$
 Df=\frac{f(q)-f(x)}h,\qquad
 Ef=\frac{f(q)-f(x)-h f'_0}{h^2},\qquad f'_0=df_x v.
$$
For a quadratic $A(x+hv)=a+h b+h^2c$, $DA=b+hc$ and $EA=c$ at all $h$, including zero. Store the two endpoint values and the initial directional derivative as well. Multiplication and reciprocal propagate the remaining entries exactly:
$$
\begin{aligned}
 D(fg)&=(Df)g(q)+f(x)Dg,\\
 E(fg)&=(Ef)g(q)+f'_0Dg+f(x)Eg,\\
 D(1/f)&=-Df/[f(x)f(q)],\\
 E(1/f)&=-Ef/[f(x)f(q)]+f'_0Df/[f(x)^2 f(q)].
\end{aligned}
$$
These identities follow successively by subtracting the constant and linear Taylor terms in the product; the reciprocal formulas follow by taking the product with $1/f$. They extend to $h=0$, where $D f=f'_0$ and $E f=\tfrac12 d^2 f_x[v,v]$. Apply them through the cubes, positive sum and division in the actual definition. This obtains vectors $U=DY$ and $W=EY$ without small denominators from label separation. For the opposite order take $q$ as base and $-v$ as direction. This second evaluation uses the tangent plane at the actual other material label.

Write $N=Y_{x_1}\times Y_{x_2}$. At any distinct pair in this chart, $N\cdot (Y(q)-Y(x))=h^2 N\cdot W$ and $|Y(q)-Y(x)|^2=h^2|U|^2$. Hence the following strict inequalities give immersion, distinct represented points, and both signed normal-ball tests at radius $r>0$:
$$
 |N|^2>0,\qquad |U|^2>0,\qquad
 |N|^2|U|^4-4r^2(N\cdot W)^2>0.
$$
At $h=0$ their third member is the squared normal-curvature test in direction $v$, with the correct factor from the second Taylor coefficient. The normalized factors stay finite at every direction on the diagonal. For a distant pair with possibly different chart signs use $d=Y(q)-Y(x)$ and the direct strict expressions $|d|^2>0$ and $|N|^2|d|^4-4r^2(N\cdot d)^2>0$.

Here is a compact cover for a test of the whole product. Choose the first sign so that $\epsilon s_3\ge0$, giving $|x|\le1$. If $|s-s'|\le1/2$, then $\epsilon s'_3\ge-1/2$, so the same chart represents the second label with $|q|^2\le3$. Use $h=|q-x|_\infty\in[0,3]$ and one of four direction charts $v=(\pm1,k)$ or $(k,\pm1)$, $|k|\le1$. Include their entire limits $h=0$. Checking the larger rectangle $x\in[-1,1]^2$, $0\le h\le3$, $|k|\le1$ is also sufficient; the extra pairs remain points of the same surface in a finite chart. For $|s-s'|\ge1/2$ put each label in its own appropriate signed chart, with $x,q\in[-1,1]^2$. In the four products of sign charts, discard a box only if its *upper* squared material separation is strictly below $1/4$, or if its geometric tests have all passed. Thus both material orders, both stereographic poles and the threshold itself are covered.

Use interval arithmetic with outward rounding. A complete strict pass for an endpoint proves a global embedded immersion by compactness and the distinct-pair tests. The standard normal-chord characterization then proves reach at least $r$. Conversely, if $Y$ is an embedded immersion of reach $R>r$, every test on this cover has a strict uniform margin on its compact relevant domain. Indeed the unnormalized normal-chord ratio is bounded by $1/R$; in the normalized chart the factors $|N|$ and $|U|$ have positive minima by immersion on the diagonal and injectivity off it. Away from the material diagonal the direct chord likewise has a positive minimum. Bisection with enclosures converging under box shrinkage and sufficient arithmetic precision must terminate for such a strict margin. For distant boxes near the separation cutoff this follows by continuity on a compact neighborhood of the cutoff; their test remains strict even if a box crosses it. An exhausted cell or precision budget records an unresolved bound. A point counterexample at $r=U_0/10$ only disproves this particular sufficient test unless the violation also holds at a separately proved lower radius $L_0/10$, $L_0\le D_{\rm initial}$. Strict failure there disproves the endpoint's eligibility. Each conclusion is for the endpoint checked; interior times still require the actual spatial motion.

For a physical control update $P_j(\alpha)=P_j+\alpha V_j$, the four real vectors $Y$, $Y_{x_i}$, $U$, and $W$ are affine in the step at fixed material data. The initial hull upper squared is the maximum of the finitely many quadratics $Q_{ij}(\alpha)=|P_{0i}(\alpha)-P_{0j}(\alpha)|^2$. At radius one tenth of that upper, the exact short-pair test is the intersection of the degree-at-most-eight conditions
$$
 25|N(\alpha)|^2|U(\alpha)|^4-
 Q_{ij}(\alpha)(N(\alpha)\cdot W(\alpha))^2>0.
$$
The distant formula has the same degree. The spatial directions that enter these conditions also change the two actual endpoint images and their material distance. They can be optimized jointly. Root isolation at finitely many chosen pairs proposes steps; only a full material cover supplies the preceding reach statement.

## Physical refinements with exact data at selected material points

A spatial update can refine the material partition of the preceding sections without changing the received surface. Select any current weight $\phi$. Replace it by $\phi(1-\psi),\phi\psi$ with $0\le\psi\le1$. Copy its old Cartesian control into both children at both physical endpoints and in the interior Bernstein arrays. The sum of the two contributions is identically the old position for every material label and time. Its first and second material derivatives agree as well. The refined partition remains nonnegative with sum one. Consequently the control diameter, support and direction computations above still provide whole-image outer bounds for arbitrary independent motions of the new controls. At the initial copy these bounds can use exactly the same old hull. A rational choice such as $\psi=(h/(h+|s-c|^2))^2$ adds a local length scale with no change to the received position.

There is a second choice that can act directly on true endpoint curvature. Fix a finite set of distinct rational labels on $S^2$, select $p$ among them, and use the other $n$ labels as locks. All exact rational statements use the rational stereographic labels themselves. Choose $h,\delta>0$, a rational ambient vector $e$ and $\ell(s)=e\cdot(s-p)$. Put
$$
 L_p(s)=\left(\frac{\delta}{\delta+|s-p|^2}\right)^2
 \prod_{q\ne p}\left(\frac{|s-q|^2}{|s-q|^2+|p-q|^2/(8n)}\right)^2,\qquad
 \psi(s)=L_p(s)\frac{\ell(s)^2}{h+\ell(s)^2}.
$$
Take the empty product as one when $n=0$. All denominators are positive; $0\le\psi<1$ and $L_p(p)=(1+1/(8n))^{-2n}\ge e^{-1/4}$ for $n>0$. At every lock $q$ the mask vanishes to order at least four. At $p$ it has zero value and differential and Hessian $2L_p(p)d\ell\otimes d\ell/h$ for *any* torsion-free connection. Move only the new child's endpoint coefficient by a real vector $v$. The actual endpoint changes by $\phi\psi v$. Its value and its two tangents stay fixed at $p$; its full two-jet stays fixed at every lock. Its Hessian increment at $p$ is
$$
 \frac{2\phi(p)L_p(p)}{h}\,v\otimes(d\ell\otimes d\ell).
$$
This is an actual position with those derivatives, including its behavior between the finitely many specified labels.

Take restrictions of two rational ambient covectors to the tangent plane at $p$ that are independent there; two of the three Cartesian coordinate covectors always suffice. Use these and their sum as the three choices of $e$. Their tensor squares span $\operatorname{Sym}^2 T_p^*S^2$. Choose a parent with positive $\phi(p)$, split its surviving first child successively for the three masks and allow an independent $v$ at each new child. At $p$ the surviving parent value is unchanged after each split. Therefore the three vectors can set all three Cartesian Hessian entries to prescribed values. Repeating at the other selected points with the corresponding locks keeps every previous specified jet, even if a parent control is shared. In this recursive argument copy the *current* parent coefficient before moving one child. For normal choices of the three vectors, the induced first form and tangent plane at $p$ are unchanged and the three actual second fundamental form entries at $p$ may be prescribed. If a subsequent free move changes other controls the data must be recomputed. The prescription makes no assertion that a chosen curvature field satisfies the Gauss equation for an exactly fixed metric nearby.

For fixed distinct sites, cap width $\delta$, parent weights and desired Hessians, required control changes are $O(h)$. The bound $|(d/dt)\,t^2/(h+t^2)|\le C/\sqrt h$ shows that the spatial $C^1$ change of each such update tends to zero at rate $O(\sqrt h)$. With finitely many sequential masks the same estimate holds, using the product rule for preceding surviving factors. The control set after the splits is within $O(h)$ of the old hull, so its upper diameter increases by at most $O(h)$. These statements concern a prescribed finite set. In particular, making $h$ arbitrarily small can leave a curvature violation nearly intact in neighboring regions. Physical optimization can retain positive widths and add the observed neighboring labels, freestanding Cartesian variations, and rolling-ball constraints on the entire true surface.

The directed endpoint-position evaluation extends to these refinements. Start with integer lower raw masses as before, and split an integer parent mass $m$ into $m-\lfloor m\psi\rfloor,\lfloor m\psi\rfloor$ at an exact rational label. Each split moves less than one raw unit between two child branches. Subsequent nonnegative splits preserve total mass and do not increase total variation distance. If the coordinate range of all final controls is $L$, each split adds at most $L/M$ to the coordinate error of the normalized average of total mass $M$. The number of base centres plus the number of splits therefore replaces the former base-centre count in the error bound. This applies equally to both material handednesses and to the two independent endpoint images. The regularized material-pair algebra in the preceding section applies directly through these rational masks, whose denominators are bounded away from zero on each compact chart.

The same partition permits simultaneous changes of the two tangents and the three Hessians with all selected *positions* fixed. Split the incoming weight first by $L_p/2$, then split this packet by
$$
 a_h(\ell)=\frac{(h+\ell)^2}{2(h^2+\ell^2)}.
$$
Both children are nonnegative. Give them opposite Cartesian increments $v,-v$, taking $v$ on the $a_h$ side. The change of position is
$$
 \phi\,\frac{L_p}{2}(2a_h-1)v
   =\phi L_p\,\frac{h\ell}{h^2+\ell^2}\,v.
$$
It vanishes at $p$ and to order four at the other locks. Its differential at $p$ equals $\phi(p)L_p(p)v\otimes d\ell/h$. The initial split leaves at least half of the incoming weight at every point, so its first child remains available for the next construction. Do this for the two independent cotangent directions, then apply the three quadratic masks above to their surviving parent. The map from five Cartesian increments to the two tangents and three Hessians is block triangular with invertible diagonal blocks, also in the presence of the nonzero second derivatives of the two slope fields. Thus any five specified Cartesian derivatives are attainable at $p$ with its position and all other locked jets retained. For fixed prescribed data the control perturbations tend to zero as $h\downarrow0$ (taking the slope and quadratic mask parameters to zero together). In particular the slope field has bounded second derivative *at* $\ell=0$ after matching its prescribed first derivative, because the scalar function $h\ell/(h^2+\ell^2)$ has zero second derivative there. Its Hessian on surrounding material can grow as $1/h$ after this matching. No uniform curvature estimate follows from the finite interpolation.

For example, write the old $2$-by-$3$ derivative matrix as $T$ and its induced metric as $H=TT^\top$. If the target at this actual material label is $g$, let $L_H,L_g$ be the lower Cholesky factors and prescribe $T'=L_g L_H^{-1}T$. Then $T'T'^\top=g$ and the oriented tangent plane is unchanged. One can prescribe the remaining normal second derivatives in that plane to reduce a physical curvature violation, or give the full Cartesian second derivatives $\Gamma^k_{ij}(g)T'_k+b_{ij}n$ for a chosen bounded second form $b$. With $g$ twice differentiable the scalar choice $\det b=K_g\det g$ satisfies the pointwise Gauss equation. The complete first and second derivatives of the five actual rational fields, taken after their successive splits, give a linear system for the control increments. A finite number of such point prescriptions does not solve their spatial compatibility on an open set or through time. Actual neighboring curvature, short chords and all three metric components remain part of the physical decision.
