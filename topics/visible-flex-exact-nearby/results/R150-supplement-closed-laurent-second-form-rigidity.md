# R150 supplement: a closed Euclidean immersion admits no nonconstant three-term real Laurent family of second forms

**Status.** Proved for a connected closed orientable smooth Riemannian surface, of every genus. This eliminates one proposed finite Gauss–Codazzi construction. It leaves the visible-flex target open.

Let $A,B,C$ be smooth real symmetric two-tensors on $(M,g)$. Suppose on a nonempty open interval of $t>0$ there are isometric immersions into Euclidean three-space with oriented second fundamental form
$
h(t)=A+tB+t^{-1}C .
$
Then $B=C=0$, and all immersions are congruent. The original immersions need only exist separately for each parameter. Fix orientations on $M$ and on ambient space.

**Extension in the parameter.** Codazzi is linear, so $A,B,C$ are separately Codazzi. In any orthonormal frame the Gauss equation $\det h(t)=K_g$ is a Laurent-polynomial identity. In particular
$
\det B=\det C=0,\qquad \operatorname{cof} B:A=\operatorname{cof} C:A=0 .
$
The same Gauss and Codazzi identities hold for every $t>0$. Normalize a point and an oriented frame and develop the Euclidean Gauss–Weingarten equations on the universal cover. Flatness gives an immersion with this frame for every positive $t$. For each based loop its Euclidean monodromy is analytic in $t>0$. Indeed, in a prescribed moving tangent frame along the loop, the matrix of the affine frame-and-position ODE is polynomial in $t,t^{-1}$, with piecewise smooth coefficients along the loop. The convergent iterated-integral solution is analytic locally in complex $t\ne0$, by uniform bounds on compact sets. Frame gauges at endpoints are independent of $t$. The monodromy equals the identity on the original interval by uniqueness of the normalized immersion. The identity theorem gives trivial monodromy for all positive $t$ separately on every loop. Thus the developments descend to immersions $F_t:M\to\mathbb R^3$ for all positive $t$, regardless of whether their images remain embedded. They satisfy $\operatorname{diam} F_t(M)\le d:=\operatorname{diam}_g M$.

**Complete kernel geodesics.** Suppose $B\ne0$ somewhere. On its rank-one open set write $T$ for a local unit vector spanning its kernel, $E$ for an orthogonal unit tangent and $\lambda=B(E,E)=\operatorname{tr}_gB\ne0$. Evaluating Codazzi on $T,E,T$ gives $\nabla_T T=0$. Put $p=\langle\nabla_E T,E\rangle$. Codazzi on $T,E,E$ gives $T\lambda=-p\lambda$. On a geodesic in this line field, $p'+p^2+K_g=0$, either by the curvature identity or geodesic variation. Consequently the scalar $j$ defined by $j'=pj,\ j(0)=1$, satisfies $j''+K_gj=0$ and $\lambda j=\lambda(0)$. All identities are along a consistently oriented local lift of the unit line. The underlying unit geodesic extends for all arclength by compactness. On any finite interval its scalar Jacobi solution extends with finite values. A finite endpoint of the maximal rank-one geodesic interval would have $B=0$ by continuity and local uniqueness of the geodesic line field at rank-one points. This would give $\lambda\to0$ while $j$ stays bounded, contrary to the product identity. Thus this one unit kernel geodesic exists at all arclengths without meeting a zero of $B$.

**Bounded diameter.** Along this geodesic the cofactor identity reads $\lambda A(T,T)=0$, so $A(T,T)=0$. The image unit-speed curve $c_t=F_t\circ\gamma$ has $|c_t''|=|t^{-1}C(T,T)|\le L_C/t$, with $L_C=\sup_M\|C\|_g$. For every $s>0$, integration along its initial tangent gives
$
|c_t(s)-c_t(0)|\ \ge\ s-L_C s^2/(2t).
$
Choose $s>d$ and send $t$ to infinity. The right-hand side exceeds $d$, contradicting the diameter bound. Hence $B=0$. Replace $t$ by $1/t$ for $C=0$. Uniqueness of the first and second form on the universal cover gives congruence. $\square$

The proof applies equally after any positive analytic reparametrization whose image contains an interval, including the corresponding hyperbolic-sine/cosine presentation. It uses the real unbounded parameter in an essential way.
