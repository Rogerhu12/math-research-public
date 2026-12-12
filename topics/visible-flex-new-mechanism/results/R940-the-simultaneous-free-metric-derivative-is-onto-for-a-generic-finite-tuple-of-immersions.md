# Surjectivity of the simultaneous metric derivative for a generic finite tuple of immersions

**Proved.** Fix $2\le n<\infty$ and a compact closed oriented material surface. For a residual set of $n$-tuples of smooth immersions in $\mathbb R^3$, arbitrary smooth right sides in
$$
  \mathcal L_{V_i}g_i+2w_i b_i-h=f_i,\qquad i=1,\ldots,n        \tag{1}
$$
admit a linear right inverse with bound
$$
 \sum_i(\|V_i\|_{H^s}+\|w_i\|_{H^{s-1}})+\|h\|_{H^{s-1}}
     \le C_s\sum_i\|f_i\|_{H^s},\qquad s=0,1,\ldots .
$$
Here $g_i$ and $b_i$ are the first and signed second forms of the actual positions. The same $h$ is used in every row. The topology is $C^\infty$ and one can restrict to embeddings. In particular no assumption of ellipticity of the simultaneous derivative or prescribed sign of the curvature is needed for this generic statement. The perturbations in this theorem are independent for the different positions. This does not assert genericity within an exact isometry level set, a symmetry class or a specified finite basis.

Use the [global escape result](./R940-escaping-shared-asymptotic-rays-give-a-global-inverse-modulo-smooth-stresses.md). We verify each of its two requirements separately.

## No common ray can persist

Use a unit background cosphere and the notation $p_i=|\xi|b_i(v,v)$ and $D_i$ of that result. We show that generically for every ordered pair $i\ne j$,
$$
              (p_i,p_j,D_i p_j,D_i^2 p_j)\ne(0,0,0,0) .         \tag{2}
$$
Here powers of $D_i$ act on functions restricted to the cosphere. If the projection of $D_i$ to the surface is nonzero, the four equations are independent in the immersion jets. The first equation varies by a normal second derivative of $X_i$. The three others vary triangularly by independent normal jets of $X_j$ of orders 2, 3 and 4. For the highest order in the $k$th row the contraction is along $v,v$ and $k$ copies of the nonzero projected vector. This functional is nonzero because the product of nonzero linear homogeneous polynomials is nonzero.

On $p_i=0$, vanishing projected vector means $b_i(v,\cdot)=0$, two independent conditions. If $p_j=0$ as well, exclude either of the following additional conditions:
* $b_j(v,\cdot)=0$ in place of $p_j=0$.
* $D_i=0$ on the cosphere.

The first case has four independent second-jet equations. In the second case the remaining vertical derivative of the Hamilton vector on the cosphere vanishes, which adds one independent third-jet equation to the three second-jet equations. Indeed in background normal coordinates the vertical component is the component of $-\partial_x p_i$ perpendicular to $\xi$, with highest normal jet in direction $(v,v,v)$. Outside these exceptions $D_i$ is nonzero vertical and $p_j$ has a simple angular zero. Thus $D_i p_j\ne0$ there.

For completeness the dimension argument can be done with polynomials times bump functions. Perturb all three Cartesian components of each immersion independently by coordinate polynomials through degree four multiplied by a smooth cutoff equal to one on a smaller chart. Use finitely many such charts covering the surface. At every point all jets through order four are independently accessible. In the product of the perturbation space of dimension $m$ with the three-dimensional cosphere each of the forbidden loci just described has local dimension $m-1$ or less by the implicit function theorem. Its projection has Lebesgue measure zero, as follows by covering by countably many bounded Lipschitz parameter patches. Hence perturbations as small as desired in the smooth topology avoid all of them. Condition (2) is open by compactness. An interval in a shared set would give a subinterval with one fixed partner since there are only finitely many closed partner sets. This contradicts (2).

## Finite jets excluding the stress at a point

Fix a material point and local coordinates. By arbitrarily small changes of second derivatives, arrange that every $b_i$ is nonsingular and no two have a common complex null line there. These are finitely many nonvanishing polynomial conditions on independent normal second derivatives, attainable for instance by positive diagonal forms with distinct axis ratios.

Consider the equations for symmetric contravariant tensor densities
$$
    \operatorname{div}_{g_i} T_i=0,\qquad b_i:T_i=0,\qquad
                               \sum_i T_i=0.                    \tag{3}
$$
Use Taylor coefficients as homogeneous polynomials in two local variables. At order $l$ prescribe the algebraic equations through order $l$ and the divergence equations through order $l-1$. The freedom in lifting one solution at lower orders is the homogeneous system on the top coefficient $U_i$,
$$
            \partial_a U_i^{ab}=0,\qquad b_i:U_i=0,\qquad
                                  \sum_i U_i=0,                 \tag{4}
$$
with forms taken at the point. For $l=0$ the first equation is vacuous. Every divergence-free homogeneous coefficient can be written uniquely as
$$
        U_i=\begin{pmatrix}\partial_{22}&-\partial_{12}\\
                          -\partial_{12}&\partial_{11}\end{pmatrix}P_i
$$
for a homogeneous polynomial of degree $l+2$. Indeed after the quarter rotation the two rows are closed by divergence, and symmetry permits a second integration. Homogeneous primitives are obtained by radial integration. There is no affine freedom at this degree. The normal equation is a nonzero second order constant coefficient scalar operator on $P_i$. It factors over the complex numbers into independent first derivatives along two lines, so the solutions are the two pure $(l+2)$nd powers of linear forms annihilating the respective lines. Equivalently the rotated covectors of these powers are the two null directions of $b_i$. The sum equation is $\sum_iP_i=0$.

All $2n$ projective linear forms are distinct. Their $(l+2)$nd powers span dimension $\min(2n,l+3)$ by the Vandermonde determinant in an affine chart avoiding infinity. The real dimension in (4) is thus $\max(0,2n-l-3)$ by complexification. In particular the total dimension of lower solution jets of **any** order is bounded by
$$
                B=(2n-3)(2n-2)/2 .
$$

Choose an integer $d$ with $d+3-2n>B$. Freeze the immersion jets through order $d+1$, leaving the order $d+2$ normal jets free. The solution space of stress jets through order $d-1$ is fixed and has dimension at most $B$. Given any such lower solution with $T_i(0)\ne0$, consider the lift through order $d$. Changing only the order $d+2$ normal jet of $X_i$ leaves the divergence equations through $d-1$ unchanged, since the Christoffel symbols use at most two derivatives. It changes just the $i$th normal equation at top order by an arbitrary degree $d$ polynomial. In fact the change is, up to sign, the Hessian of the perturbing homogeneous polynomial contracted against $T_i(0)$. Any nonzero constant coefficient homogeneous second derivative operator maps degree $d+2$ onto degree $d$. Its transpose in the derivative pairing with dual polynomials is multiplication by a nonzero polynomial and hence injective.

In the quotient by possible top stress corrections this arbitrary change has rank at least $d+3-2n$. Indeed to realize changes in just that normal row, divergence and sum require homogeneous Airy polynomials as above with $\sum P_j=0$. Each $P_j$ with $j\ne i$ has only two coefficients and $P_i$ is their negative sum. At most $2(n-1)$ dimensions of the $d+1$ possible changes can be realized. This bound remains true when the lift equations before varying the immersion have nonzero lower-order forcing, by taking differences.

In the product of the allowed order $d+2$ perturbations and the at most $B$ dimensional lower stress space, impose liftability by projecting the inhomogeneous equations onto the cokernel of their fixed top stress matrix. Wherever $T_i(0)\ne0$ there are at least $d+3-2n$ independent equations in the perturbation variables by the rank calculation. The loci are covered by countably many smooth patches of dimension strictly less than the dimension of the perturbation space (use any full minor and discard the other equations). Their projections have measure zero. Take the finite union over $i$. Thus arbitrarily small smooth perturbations force every solution jet at the point to have zero value there. This only excludes a nonzero value and does not demand that all its derivatives vanish.

## From points to the whole surface

At a fixed point the bad condition that some admissible stress jet through order $d$ has value vector of norm one and total jet norm at most $m$ is closed by compactness of this jet ball. It has empty interior by the perturbations above, realized by local polynomials with cutoffs. Intersect the open dense complements for positive integral $m$ and a countable dense set of material points. On this residual set a smooth solution of (3) vanishes everywhere by continuity. Intersect also with the open dense set (2) and apply the global escape result. This proves (1) with the stated bounds.

For the actual correction problem this permits starting at arbitrarily small independent smooth changes to any finite tuple of smooth embedded trial positions with strict geometric room. A finite collection of $C^2$ embeddings can first be smoothed in $C^2$ by local convolution and partition of unity. The result allows the common tensor to move. It supplies no upper bound on the constants under such changes. In particular small Gram errors at a prescribed finite family do not by themselves bound the first step of a [time doubling](./R940-one-linear-correction-per-clock-doubling-and-a-frozen-limiting-metric.md), and a solved linear equation need not have a small quadratic remainder.