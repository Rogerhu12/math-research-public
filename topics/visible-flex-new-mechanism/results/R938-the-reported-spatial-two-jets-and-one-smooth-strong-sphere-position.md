# The reported spatial two-jets of the strong shell and the derivatives of one smooth position

The numerical strong shell stores a centerline position from 128-point quadrature. It separately uses the velocity and the differentiated velocity for its two spatial derivative slots. At a junction of two rounded integration panels the mathematical derivative of the finite sum can differ from the reported derivative. This matters when passing from a finite search to a single smooth closed surface. The [uniform position comparison](R938-uniform-spine-integration-transfer-and-free-registered-material-supports.md) already bounds the position slot at every material upper limit. The following estimates transfer the other two slots to the **same** smooth centerline. They require no differentiation of a quadrature error. All comparisons below concern real functions defined by their declared coefficients. Floating evaluation and the material inverse chart introduce separate errors.

## A common target on every turn panel

For one turn let $r$ denote its radius, $a$ its ramp width and $M>0$ its total angle. Let the exact half-width be $e_*=(rM+a)/2$ and let $d=|e_b-e_*|$ for the stored half-width $e_b$. Use the same positive $r,a,M$ for both evaluations. Let $p_* = \theta_*/M$ be the normalized angle assembled with $e_*$, its constant exterior values 0 and 1, and the quintic step $S$. Write $p_b,p_b^{[1]},p_b^{[2]}$ for the stored angle and its two *reported* derivative functions. These superscripts name entries of the implementation, including at a binary knot. Put
$$
d_0={4d\over rM},\qquad
d_1={15d\over4rMa},\qquad d_2={30d\over rMa^2},
\qquad B_1={1\over rM},\qquad B_2={15\over4rMa}.
$$
At the same material coordinate, $|p_b-p_*|\le d_0$ by the clipped-primitive comparison in the preceding paper. The first derivative entry is the difference of two translates of $S$ divided by $rM$, with each argument moved by at most $d/a$. The clipped $S$ is globally $15/8$-Lipschitz. Its first derivative is globally 15-Lipschitz since in the active unit interval $S''(z)=60z(1-z)(1-2z)$. The second entry is the difference of the corresponding $S'$ values divided by $rMa$. Thus
$$
|p_b^{[1]}-p_*'|\le d_1,\qquad |p_b^{[2]}-p_*''|\le d_2 .
$$
The absolute derivative bounds are $B_1,B_2$ on both sides. The angle saturation error at the end of the stored turn was included in $d_0$. These estimates therefore also apply in the narrow region between distinct real and rounded knots.

For the time-dependent mixed long turn, its normalized angle is a convex combination of the two normalized input angles. If $m$ is the quintic time weight and $s_0$ the initial mild strength, the weights are $(1-m)s_0M_0/M_t$ and $mM_1/M_t$, with $M_t=(1-m)s_0M_0+mM_1>0$. Take each of the five preceding bounds as the correspondingly weighted sum. The mild-only spine has just one normalized angle. In the director estimates use the actual angle amplitude multiplying that normalized angle, which is $s_0M_0$ on the mild spine.

At a fixed observed time let $P(z)=\sum_j c_j z^j$ be the actual frozen complex polynomial. The **common spatial target** is $C_*(u)=C_*(u_0)+\int_{u_0}^uP(p_*(x))\,dx$, with the matching constant velocities on the tails. Its exact first two derivatives are $P(p_*)$ and $P'(p_*)p_*'$. The stored quantities are $P(p_b)$ and $P'(p_b)p_b^{[1]}$. With
$$
L_k=\sum_{j\ge k}(j)_k(|\Re c_j|+|\Im c_j|)(1+d_0)^{j-k},
$$
the derivative errors are at most $E_1=L_1d_0$ and $E_2=L_2B_1d_0+L_1d_1$. For the weighted axial integral with the same coefficient function $0\le b(u)\le1$, the bounds become $E_1$ and $E_2+\|b'\|_\infty E_1$. Here $\|b'\|_\infty\le15/[8(O-I)]$ for the actual inner and outer weight radii. The position error $E_0$ comes from the preceding all-prefix estimate, componentwise with the appropriate Euclidean conversion.

The same comparison can use an exact exponential velocity. On $[0,1]$ add to the two derivative bounds $\|P-\exp(-i\omega\cdot)\|_\infty$ and $B_1\|P'+i\omega\exp(-i\omega\cdot)\|_\infty$, respectively. Both are bounded by comparing each coefficient to the corresponding Taylor coefficient and adding the real-segment integral remainder. With degree $n$, the remainder bounds are $|\omega|^{n+1}/(n+1)!$ for the first function and $|\omega|^{n+1}/n!$ for its first derivative. The polynomial-to-exponential comparison takes place at $p_*$ after transferring the frozen polynomial entries from $p_b$.

For the position director $N(p)=i\exp(-i\omega p)$, write $c_j$ here only for the derivative errors of the director of order $j$. Then
$$
c_0=|\omega|d_0,\quad
c_1=|\omega|d_1+|\omega|B_1 c_0,\quad
c_2=|\omega|d_2+2\omega^2 B_1d_1+(|\omega|B_2+\omega^2 B_1^2)c_0 .
$$
These follow by subtracting $N'=-i\omega p'N$ and $N''=(-i\omega p''-\omega^2(p')^2)N$ at the common material coordinate. For the planar position $C(u)+hN(u)$ the errors in the slots $u,h,uu,uh,hh$ are bounded by $E_1+|h|c_1,c_0,E_2+|h|c_2,c_1,0$ respectively. The middle Cartesian coordinate $y$ has zero transfer error. The position bound is $E_0+|h|c_0$.

## Changes of material coordinates and actual shape coefficients

All quantities above describe one material coordinate system. For a twice differentiable material chart $x=\chi(\xi)$, ambient derivative errors bounded by $e_1,e_2$ in the operator norms transfer to $e_1\|D\chi\|$ and $e_2\|D\chi\|^2+e_1\|D^2\chi\|$. For a sum of scalar or matrix coefficient fields multiplying the spines, apply the product rule before summing. In particular a cap term $w(X-a)$ whose reference anchor is also recomputed has value, derivative and second derivative errors bounded by
$$
 w_0(e_0+e_a),\quad w_1(e_0+e_a)+w_0e_1,\quad
 w_2(e_0+e_a)+2w_1e_1+w_0e_2 ,
$$
where $w_j$ bounds the $j$th derivative of this same material weight. An anchor frozen independently in both versions has $e_a=0$. An added compact polynomial or signed-disk scalar depending only on the common exact material coordinates has zero transfer error. For a polynomial in the retained physical position itself, compose with that position and apply the same two-term chain rule. The part of the strong generator using $(I-J)$ and $J$ carries the two corresponding matrix norms. No field which changes the target coordinates or the basis may receive the zero-error case by inheritance.

For each fixed spatial polynomial $P$ this constructs one centerline of class $C^2$ with a genuine second derivative. A smooth time family uses smoothly chosen coefficients, or separate uniform bounds comparing its actual time-dependent coefficients to that family. Rounding a new tuple of coefficients at each machine time does not establish time regularity. A different reference used to induce a metric specifies its own first form unless equality is proved.

## Quantities that follow from a two-jet enclosure

Let $T$ be a reported tangent matrix, $H$ its reported second spatial derivatives, $n$ its unit normal, and $s=\sigma_{\min}(T)>0$. Let the coherent spatial field have tangents within $e_1<s$ and Hessian within $e_2$ in bilinear norm on material unit directions. Then the Gram difference has norm at most $2\|T\|e_1+e_1^2$. The cross-product difference is at most $2\|T\|e_1+e_1^2$ as well. If the reported cross product has length $A$, the two consistently oriented normals differ by at most $c=\min(2,2(2\|T\|e_1+e_1^2)/A)$. This uses the elementary normalization estimate and the positive rank from $s>e_1$.

If $K_b$ bounds both reported absolute principal curvatures, then all actual normal curvatures of the coherent field at this coordinate have absolute value at most
$$
 {K_b+(e_2+\|H\|c)/s^2\over(1-e_1/s)^2}.
$$
For a material vector $v$, the new squared speed is at least $(1-e_1/s)^2|Tv|^2$. The new normal numerator differs from the old by at most $(e_2+\|H\|c)|v|^2$, which proves the formula by taking the supremum over tangent directions. These comparison estimates apply on every region with the stated derivative enclosures and positive least stretch. Finite measurements on selected time or material labels supply only those labels. A global reach conclusion still requires the separated pairs and the small material chords on the same coherent surface.
