# Complete Gauss and focal interpolation through parabolic curves, with a prescribed moving equator

**Proved.** There is a global test for joining two smooth shape fields at one fixed metric while imposing the Gauss equation and the sharp pointwise focal bound at *all* times. In particular a single negative annulus with a planar geodesic waist and two positive caps passes the test automatically under the sign hypotheses below. One can retain a prescribed motion on the waist, including the [paired analytic motion](R940-degree-seven-normal-curvature-by-a-new-signed-interpolation-of-the-same-two-ovals.md). The construction crosses the two parabolic circles smoothly. No Codazzi identity is asserted for the interpolants. This separates the global Gauss and focal conditions from the differential equations still to solve.

## Criterion on any oriented closed surface

Let $g$ be smooth with Gauss curvature $K$ and suppose zero is a regular value of $K$ (the zero set may be empty). Take two smooth $g$-self-adjoint fields $S_0,S_1$ with $\det S_i=K$. Put
$$
    H_i=\tfrac12\operatorname{tr} S_i,\qquad U_i=S_i-H_i I,\qquad
    L(x)=\max(\|S_0(x)\|,\|S_1(x)\|),
$$
where the last norms are operator norms. The traceless symmetric fields belong to an oriented real plane bundle. Use the Euclidean norm $|U|=(\operatorname{tr}(U^2)/2)^{1/2}$ there. In an oriented orthonormal frame the coordinates of $U$ are $(U_{11},U_{12})$. Frame changes act by rotations. Hence the rotation carrying $U_0/|U_0|$ to $U_1/|U_1|$, wherever defined, is a well-defined circle-valued function independent of frame. Denote it by $r$.

A smooth joining $S_s$, $0\le s\le1$, with
$$
                     \det S_s=K,\qquad \|S_s(x)\|\le L(x)                    \tag{1}
$$
exists **if and only if** the following hold.

1. The signs of $H_0,H_1$ agree at each point of $\{K>0\}$.
2. On each connected component of $\{K<0\}$, the winding of $r$ is zero on every closed curve.

The same conditions are necessary even for a continuous joining with only the determinant prescribed. In particular, allowing extra focal budget does not relax these two tests.

Indeed for $S=HI+U$ one has
$$
             \det S=H^2-|U|^2,\qquad \|S\|=|H|+|U|.                         \tag{2}
$$
The positive region forbids a sign change of $H$. On the negative region $U$ never vanishes, so the rotation relative to $U_0$ gives a homotopy from the constant one to $r$. This proves necessity.

For sufficiency first consider the parabolic boundary. Neither $S_i$ vanishes at any parabolic point, since the determinant has zero derivative at a zero matrix and $dK\ne0$ there. Both $U_i,H_i$ are therefore nonzero on that compact set. The signs of $H_i$ agree there by continuity from the positive side. Take a sufficiently small collar $|K|\le2\delta$ where these statements persist, reducing $\delta$ so that $|H_i|>2\sqrt{2\delta}$ throughout the collar. The collar is a product by the flow of $\nabla K/|\nabla K|^2$. On $\{K<2\delta\}$ the function $r$ admits a smooth real lift $\phi$ with $r=e^{i\phi}$. In fact the product collar adds no loops, and path lifting of the argument is independent of path precisely by condition 2. This applies separately on each component.

For $K<2\delta$ set
$$
 \begin{split}
 H_s^*&=(1-s)H_0+sH_1,\\
 U_s^*&=\sqrt{(H_s^*)^2-K}\, e^{is\phi}\frac{U_0}{|U_0|}.
 \end{split}                                                              \tag{3}
$$
Complex multiplication denotes rotation of the oriented traceless plane. The radicand is strictly positive, also on the positive part of the collar. We have $|H_s^*|\le\max_i|H_i|$ and $|U_s^*|\le\max_i|U_i|$.

For $K>0$ there is a second formula, $U_s^\circ=(1-s)U_0+sU_1$. Use (3) up to $K=\delta$. On the overlap $\delta<K<2\delta$ pass smoothly from $U_s^*$ to $U_s^\circ$ by a convex combination depending only on $K$, constant near both ends. Beyond the overlap use $U_s^\circ$. Everywhere on the positive side recover
$$
                     H_s=\operatorname{sign}(H_0)\sqrt{K+|U_s|^2}.
$$
This agrees with (3) where the first formula is retained. The bound on $|U_s|$ survives convex combination. By (2), the endpoint maximizing $|H_i|$ also maximizes $|U_i|$ at each fixed point. This proves (1), including through the transition. If the parabolic set is empty the appropriate single formula on each component suffices.

The coordinates also describe the available freedom for an exact solve. On $K<0$ one may vary the real half-trace and the lifted phase independently, subject only to
$$
               |H_s|\le (L+K/L)/2
$$
for the budget in (1). On $K>0$ the allowed traceless coordinates form the closed disk $|U_s|\le (L-K/L)/2$ with the selected sign of the trace. These formulas follow by solving (2) for the largest norm allowed at fixed $K$. In either open region one can keep a prescribed local path on a smaller compact set if it already joins the endpoints there and obeys the same bounds. On the negative side require that the phase lift of the prescribed path starting at zero ends at the chosen $\phi$ on a neighborhood of that compact set. Blend half-traces and real phases by a cutoff inside the neighborhood, then use (3) with those values. On the positive side blend the traceless parts and use the positive-region formula with the selected sign. No modification of the parabolic transition is required when the compact sets stay off it.

## Single equatorial annulus with a prescribed path

Suppose on the sphere the negative region is an annulus retracting onto the planar waist. Suppose in the orthonormal waist tangent and transverse frame the two fields there are
$$
                     S_i=\operatorname{diag}(p_i,K/p_i),\qquad p_i>0 .
$$
Then $r=1$ on the entire waist, because each $U_i$ has positive first diagonal entry there and zero off-diagonal. Thus condition 2 is automatic and $\phi$ may be chosen zero on this circle. If the positive caps have the matching signs in condition 1, we obtain a whole-sphere joining.

More precisely one may impose on the waist any smooth angular curvature
$$
              p_s=p_0+\eta_s(p_1-p_0),\qquad
       0\le\eta_s\le1,\quad\eta_0=0,\quad\eta_1=1                            \tag{4}
$$
with smooth $\eta_s$ depending also on the waist point. There the desired half-trace $h_s=(p_s+K/p_s)/2$ is between its endpoint values, since $K<0$. Its interpolation weight relative to them is the smooth function
$$
                   \omega_s=\eta_s\,\frac{1-K/(p_s p_0)}{1-K/(p_1 p_0)}.
$$
This formula works through $p_1=p_0$. It takes values in $[0,1]$ by monotonicity, or by direct substitution at equality. Extend $\omega_s$ constantly along normal coordinates in a small material collar, then blend it with $s$ by a cutoff supported in the negative region. Use that weight instead of $s$ in the first line of (3). The phase on the waist remains zero, giving exactly $\operatorname{diag}(p_s,K/p_s)$ there, with the entire bound (1).

For the paired interpolation of the linked result, use $a=2s-1$, $p_0=p_-$, $p_1=p_+$. Formula (4) holds smoothly. In its notation the normalized rate $p(a,q)/\bar p$ is analytic in $\lambda$ and equals one when $\lambda=0$. The difference between the normalized endpoint rates has a simple zero there since $F'(0)>0$ in that construction. Thus the quotient defining $\eta_s$ has a removable singularity, and at $\lambda=0$ its value is $s$ by the first-order expansion $Q_\lambda(a)=1-c\lambda a+O(\lambda^2)$ with $c>0$. Away from zero use the proven monotonicity. The simple affine angular-curvature interpolation is also allowed.

If the two endpoint fields are interchanged by a material axis exchange or preserved by fixed mirror symmetries, the construction can respect these symmetries, with time reversal for the exchange, provided the prescribed waist path does so. Under an orientation reversing material map the phase ratio is conjugated, and exchanging the endpoints inverts the ratio. The corresponding signs for the lift follow by uniqueness with lift zero on the waist. Thus the rotation in (3) respects the symmetries. At equality of the two waist endpoint rates use $\eta_s=s$ as above, or explicitly require equivariance of the chosen weight. A collar and cutoff from invariant distance to the waist preserve this property.

## Remaining equation

For smooth data the complete system for a field chosen within these bounds still includes
$$
                  (\nabla_{e_1}S_s)e_2-(\nabla_{e_2}S_s)e_1=0
$$
in each orthonormal frame, simultaneously throughout the motion. Even when the two endpoints solve this system the interpolants constructed here need not. A solution on a simply connected sphere would supply an immersion after frame and position integration. Global injectivity and a full tube at the required scale still need additional checks. Thus (1) controls only the focal component of reach and does not certify the spatial family in the topic objective.
