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
