# Rational material frame rigidity for arbitrary pole orders without collisions

**Proved.** Let a $C^2$ immersion of a connected closed surface move continuously and exactly isometrically. Suppose the relative rotation of its tangent-normal frame is rational in time on a real interval. Suppose its poles as functions of material position are locally distinct $C^1$ graphs of fixed orders, with $C^1$ Laurent principal coefficients and nowhere vanishing highest coefficients. The constant part at infinity is also taken $C^1$. Then the motion is rigid, in every genus. Repeated poles are allowed, with **arbitrary orders**.

For a repeated pole two points of the [simple-pole proof](./R940-no-motion-of-a-closed-sphere-with-simple-moving-poles-in-the-material-frame.md) need replacement. The highest Laurent coefficient of the spatial differential is no longer necessarily closed. Moreover its vanishing on the tangent of a level no longer removes the whole pole on that tangent. A finite invariant measure gives a closed regular leaf, and a single rotation of the entire leaf, meromorphic in time, removes the singularity. This is a result for rational *frames*, without assuming the positions are rational.

## Reduction of the connection near a moving pole

Use a connected finite cover for orientation and pole labeling as in the [outermost-pole argument](./R940-the-outermost-pole-eliminates-rational-frame-motions-in-every-genus.md). Use the frame notation $R,P,P_t,B(t),\mathcal B$ of the simple-pole proof. For a named pole $\lambda$ of order $m$ write
$$
               R=(t-\lambda)^{-m} L+\cdots,\qquad L=x y^T,\qquad
                       y^T P=(v_1,v_2,w).
$$
The leading rank-one factorization and null identities are unchanged. The leading coefficient of $d(R\,dX)=0$ gives
$$
                              d\lambda\wedge v=0.                     \tag{1}
$$
The second form $B(t)$ is rational with locally continuous principal coefficients by its formula from $P_t^T dP_t$. On the open set $w\ne0$ it has at most a **simple** pole at $\lambda$. Indeed if at a point the order were $k>1$, comparison of order $m+k$ in the spatial frame equation would give $y^TP\,\mathcal B_i(B_{-k})=0$ for each $i$, since the derivative has order at most $m+1$. Its first two entries give $w(B_{-k})_i=0$, impossible. Consequently on that open set the residue $C$ is Codazzi. Locally this follows by isolating the pole in the weak rational identity for Codazzi, clearing factors at other poles to their required powers, exactly as for the simple case. Terms at other poles are regular here as functions of time near the named pole, even after differentiation in space.

Comparison of order $m+1$ where $w\ne0$ now gives
$$
                 C=-im\,d\lambda\otimes\xi,\qquad \xi=i v/w,
                 \qquad \xi\cdot\xi=1.                             \tag{2}
$$
In particular $d\lambda\wedge\nabla\xi=0$. Form the global real function
$$
                h=2\det(\Re v,\Im v)/(|v|^2+|w|^2)
$$
using Hermitian sizes in the denominator. Near $h=0$ we have $w\ne0$. Equations (1) and (2) give the same $|dh\wedge d\lambda|\le C_0 |h|$ there as in the simple-pole proof. On the whole surface, including $w=0$, (1) implies that $\operatorname{sign}(h)d\Re\lambda\wedge d\Im\lambda$ has nonnegative density, strictly positive wherever $h\ne0$ and $d\lambda\ne0$. This uses only that the nonzero covector $v$ is proportional to $d\lambda$ at such points, and multiplication by a nonzero complex scalar preserves orientation in the complex plane. Integrating with the same smooth sign cutoffs shows $h=0$ wherever $d\lambda\ne0$. Thus on this open set $\xi$ is real unit length, $d\lambda$ is proportional to $\xi$, and the leaves orthogonal to $\xi$ are geodesics by (2). Indeed for a unit tangent $T$ to a leaf, $\nabla_T\xi=0$ there.

## Getting a closed leaf with only first derivatives of the pole

If some pole moves, choose the real unit linear functional $\ell$, maximal varying height $H$ and uniform separation $d>0$ as in the outermost-pole proof, with the named pole chosen to attain $H$. Put $f=\ell(\lambda)$. The nonempty open set
$$
                 U=\{f>H-d/2,\ df\ne0\}
$$
has a $C^1$ unit tangent field $T$ obtained by turning the dual of $\xi$ by a positive right angle. The covector $\xi$ itself is independent of the scalar used for the factorization. On $U$ we have $df=q\xi$ with real continuous nonzero $q$. For the metric area form $\nu$,
$$
                           \iota_T(q\nu)=-df .
$$
Thus the flow preserves $q\nu$ wherever defined. For clarity this needs no second derivatives of $f$. In a local flow box with time coordinate $s$ and transverse coordinate $z$, the function $f$ is a function of $z$ alone. The coefficient of $q\nu$ in these coordinates is $-f'(z)$, independent of $s$.

Extend $T$ as a $C^1$ field to the compact surface by using $\xi$ normalized in real part near $h=0$ and cutting off to zero away from this neighborhood. Its flow is complete. While an orbit from $U$ stays in $U$, $f$ is constant and the product of $q$ along the orbit with the flow area Jacobian equals its nonzero initial value by the local calculation. That Jacobian remains finite and positive on every bounded time interval. Since $|q|=|df|$ on $U$, no orbit can leave $U$ in finite time, forward or backward. In particular $|q|\nu$ is an invariant finite measure positive on every open subset of $U$.

Choose a small positive-measure flow box in $U$ with transverse coordinate $f$ and time width less than one. Two nonnegative integer translates must meet by finiteness of the measure. Thus a trajectory returns to the box after a positive integer time, and has the same transverse coordinate. The two points are on a common local flow segment of length less than one, giving a nonzero period. This furnishes a closed regular geodesic $\gamma$ on which $\lambda=\lambda_*$ is constant. In contrast to an argument requiring a globally regular value, nothing is assumed about points where $df=0$ on other components of this very level.

## Removing the whole pole from the leaf

Use arclength $s$ along $\gamma$ and the intrinsic orthonormal pair with first vector its unit tangent $T$ and second vector obtained by positive rotation. This pair is parallel along the geodesic. Put $P_t(s)$ for the three-column moving frame in this trivialization and use the same letters for ambient and intrinsic tangents when pulled by $dX$. By (2) the row $B(t)(T,\cdot)$ is regular at $t=\lambda_*$ for every $s$. Hence along the whole leaf
$$
                     \partial_s P_t=P_t\mathcal B_T(B(t))            \tag{3}
$$
has a coefficient holomorphic through $\lambda_*$ on one common disk and continuous along the leaf. In addition
$$
                          B(\lambda_*)(T,T)=0                        \tag{4}
$$
where only the regular entry is evaluated. Indeed the first column $P_t e_1$ has no term of order $m$ by (1). Its derivative along the leaf still has none, since the pole location is constant there. By (3) this derivative equals $B(t)(T,T)P_t e_3$, and the latter normal column has a nonzero order-$m$ term since $w\ne0$. This proves (4).

Finally replace $P_t(s)$ on this leaf by
$$
                       G(t,s)=P_t(0)^T P_t(s).
$$
It has the same equation (3) with initial value $I$. It extends holomorphically through $\lambda_*$ with continuous dependence on $s$, by the convergent iterated-integral expansion of (3) on each smaller closed disk. Indeed the $k$th term is bounded by the $k$th power of length times a uniform coefficient bound to the $k$th power divided by $k!$. At $t=\lambda_*$ its first column is identically $e_1$ by (4). Consequently
$$
                    \int_\gamma G(\lambda_*,s)e_1\,ds
                              =\operatorname{length}(\gamma)e_1 .
$$
On the real interval the integral is zero since the first column is the actual closed-curve tangent multiplied by a single constant rotation for the whole curve. The integral is holomorphic on the complement of all other poles along the curve, after the named singularity has been filled. The pole $\lambda_*$ is in the real-axis component by the same ray in the increasing $\ell$ direction as in the outermost-pole proof. This contradicts the holomorphic identity theorem.

All poles are fixed. Partial fractions of the differential again give a fixed finite-dimensional position span after translation, proving rigidity. When an order drops on a material subset, a pole splits, or two distinct poles meet, the leading line or the uniform separation used above can fail. These are not covered by the fixed-order theorem.