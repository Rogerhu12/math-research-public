# The missing polar translation sheets must be paid by actual critical points in a saddle

Let $P$ be the north material pole, $e$ its outward unit normal, $R=X-P$, $d=-R\cdot e$, $\sigma=R\cdot N$. On the punctured cap assume $d,\sigma>0$. These are conditions on the pole and tangent planes, not global convexity. Use the radial metric $ds^2+C^2d\phi^2$ with $s$ increasing **toward** the pole. Set $Y=X_\phi$, $dY=\omega\times dX$ and
$$
 b^P=Y-\omega\times R,\qquad G=-e\times b^P,\qquad
 V_*=-{\partial_\phi(|R|^2/2)\over d}.
$$
In the north frame $G=(t_2,-t_1)-H(\omega_1,\omega_2)$ if $P=(0,0,H)$. Assume $C^3$ regularity on the punctured interior for the differential tests below, with a continuous trace.

**Scalar test.** On the punctured disk $G=0$ exactly at the critical points of $V_*$. Its local index there is the **negative** of the gradient index. In particular for a nondegenerate critical point, negative projected degree means a maximum or minimum, not a saddle of the scalar.

Indeed $R\cdot b^P=R\cdot Y$ and $d(R\cdot Y)=b^P\cdot dX$. Consequently
$$
 dV_*=-{(b^P-V_*e)\cdot dX\over d},\qquad b^P-V_*e\perp R .
$$
The projection from $R^\perp$ oriented by $R$ to the tangent plane oriented by $N$ has positive determinant $\sigma/|R|$, whereas projection to the plane oriented by $e$ has determinant $-d/|R|$. The remaining quarter-turn and overall scalar signs preserve orientation in dimension two. These invertible maps extend over any small coordinate disk away from the pole, proving the index claim including isolated degenerate points.

**Location and angular jet.** Put $T=Y/C,\ V=X_s,\ N=T\times V$, normal derivative matrix $\left(\begin{smallmatrix}c&m\\m&a\end{smallmatrix}\right)$ in $(T,V)$, $q=C'$, $\alpha=R\cdot T$, $\beta=R\cdot V$. Then $\omega=-CmT+CcV-qN$. At a critical point $b^P=V_* e$ with $V_*=-C\alpha/d$. Taking its two moving tangent components gives
$$
 \sigma c=1-q\beta/C+\alpha(e\cdot T)/d,\qquad
 \sigma m=\alpha(q/C+(e\cdot V)/d).
$$
These are two explicit equations on a candidate band even if the Gauss curvature has several sign changes.

For the derivative write $d\omega=D\,dX$. Differentiating the moving-frame formula and using Codazzi gives $\partial_s\omega=-a_\phi T+m_\phi V$ and $\partial_\phi\omega=C(-m_\phi T+c_\phi V)$. Hence, since $db^P=R\times d\omega$,
$$
 J_G=-d\sigma\det D,\qquad
 \det D=a_\phi c_\phi-m_\phi^2 .
$$
At $c\ne0$ the relation $ca-m^2=K(s)$ yields
$$
 \det D=-c^2\big[\partial_\phi(m/c)\big]^2-K(s)(\partial_\phi\log|c|)^2.
$$
If $c=0$ and $K\ge0$, then $m=K=0$ and differentiating the determinant gives $a c_\phi=0$. At $a=0$ the same determinant inequality follows by taking the quadratic term of the identically zero angular determinant. Thus $J_G<0$ forces $K<0$ even without the assumption $c\ne0$. In all cases it forces $c_\phi\ne0$; in a physical mirror solution neither mirror can carry such a regular critical point.

**Count.** Assume a strictly positive pole neighborhood with the [polar index hypotheses](R940-the-tangent-plane-translation-loop-at-any-pole-of-a-positive-radial-disk-has-local-degree-at-least-three-without-a-spatial-mirror.md) locally, nonconstant rotation there, and isolated pole zero of degree $m_0\ge3$. It suffices to assume this local degree directly. Suppose the outer trace avoids zero and has degree $-1$. If all other zeros are regular, compactness and degree additivity force at least $m_0+1\ge4$ distinct negative-index zeros in the punctured interior. They are the extrema just described. With both mirrors, each quadruple has one point in each open material quarter. In particular any further *positive* regular zeros away from the pole increase the required number of extrema.

**A localized cost without regular zeros.** Fix a small inner circle enclosing just the pole in its cap. Let $\rho_o,\rho_i>0$ be the distances from zero to the outer and inner projected loops. With the same orientations and windings as above,
$$
 \int_{\{K<0,\ |G|<\rho_o\}}
        d\,\sigma\,(\det D)_+\,dA
 \ \ge\
 \pi\rho_o^2+\pi m_0\min(\rho_i,\rho_o)^2 .
$$
Indeed for almost every target in the outer ball the whole disk needs at least one negative preimage. In the smaller ball the inner cap already contributes $m_0$ positive units, so the remainder needs at least $1+m_0$ negative preimages. Equivalently use the degree formula on annuli, shrinking the innermost boundary to the pole, where $G=0$, and then the area formula on the negative-Jacobian set. This needs no regularity at the pole beyond continuity and the inner index. Since the polar neighborhood is positive, there is no negative sheet there. The left hand side only counts the portion of a physical saddle whose *own* projected coordinates enter the required ball; increasing the total angular gradients elsewhere cannot pay this charge.

For example, on the [four actual outgoing polygons](../notes/2026-12-10-all-four-real-pole-translation-polygons-have-index-minus-one-throughout-their-entire-height-window.md), the height sweep gave uniform radii $>.0796,.2315,.2825,.3579$ respectively. The last value alone costs more than $.402$ before the inner contribution. This example specifies a numerical design target if those outer margins are retained by a true entrance. It is not a transfer from a polygon to the limiting immersion.
