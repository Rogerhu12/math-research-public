# A finite material-displacement bound for both components of the rigid-motion group

Take one comparison time and the same material labels at that time and at time zero. Let $X_i(c),Y_i(c)\in\mathbb R^3$ be the two sets of actual positions. Both may be affine functions of the same finite Cartesian controls $c$. The estimates below also apply to a finite list of exact surface positions. They apply to the corresponding continuous material discrepancy once the lower bound is divided by an upper bound for the true complete initial diameter. The [two-cap circle formula](R935-the-exact-material-half-turn-discrepancy-of-two-parallel-cap-circles.md) gives an explicit special choice of labels.

## The affine bound uniform over rotations and reflections

Fix one set of nonnegative weights summing to one for each determinant sign $h=\pm1$. Use the same labels at the two times. In this section all positions for a given sign are centered with its own weights, including the auxiliary positions $a_i,b_i$ below. For $Q\in O(3)$ of determinant $h$, minimizing over translations gives $\sum_i w_i|y_i-Qx_i|^2$. It is bounded above by the squared maximum error after the optimal translation for that maximum. Choose any two auxiliary position arrays, held fixed in the following inequality. Expanding the nonnegative square of $(y_i-b_i)-Q(x_i-a_i)$ gives
$$
 \sum_i w_i|y_i-Qx_i|^2\ \ge\ A(c)-2\langle Q,C(c)\rangle_F,
$$
where
$$
 A=\sum_i w_i\bigl(2x_i\cdot a_i+2y_i\cdot b_i-|a_i|^2-|b_i|^2\bigr),\qquad
 C=\sum_i w_i\bigl(y_i a_i^T+b_i x_i^T-b_i a_i^T\bigr).
$$
The coefficients $A,C$ are affine even though both endpoint arrays change. If the auxiliary positions equal the actual endpoints of a chosen state, the omitted term and its first derivative vanish there simultaneously for every $Q$. In a displaced state, rotations other than the fitted starting rotation are included in the same bound.

Write $J_h=\operatorname{diag}(1,1,h)$ and $Q=R J_h$ with $R\in SO(3)$. For $M=CJ_h$ put $v=(M_{32}-M_{23},M_{13}-M_{31},M_{21}-M_{12})$ and
$$
 K(M)=\begin{pmatrix}\operatorname{tr} M&v^T\\ v&M+M^T-(\operatorname{tr}M)I_3\end{pmatrix},\qquad
 H_h(c)=A(c)I_4-2K(M(c)).
$$
Indeed the unit quaternion $(q_0,q)$ induces $R=(q_0^2-|q|^2)I+2qq^T+2q_0[q]_\times$, and $\langle R,M\rangle_F=(q_0,q)^TK(M)(q_0,q)$. All rotations are represented. Thus $H_h(c)\succeq d^2I_4$ for both signs suffices for a material discrepancy of at least $d$ at this one time. The support and weights may differ for the two signs. The comparison time must agree. For variable $d\ge0$ these are the two affine block constraints
$$
 \begin{pmatrix}H_h(c)&dI_4\\dI_4&I_4\end{pmatrix}\succeq0 .
$$
A reference array can come from a previously rejected surface if its coordinates are used only as auxiliary values. Its possible curvature, strain or self-intersection does not enter this algebra. The candidate coordinates, weights, material correspondence and diameter must be those stated for the new bound.

## Simultaneous diameter and full spatial scope

For a finite initial cloud let $D_f(c)=\max_{i,j}|X_i(c)-X_j(c)|$. At each determinant sign one may enforce $H_h(c)\succeq\gamma^2D_f(c)^2I_4$. The domain is convex because it is the intersection, over all pairs and all unit four-vectors $q$, of the sublevel sets of $\gamma^2|X_i(c)-X_j(c)|^2-q^T H_h(c)q$. The longest actual pair and a minimum eigenvector of $H_h$ separate a violating finite iterate. In particular the cut contains the derivative of the changing diameter. A fixed set of starts and an exchange stopping with positive violations gives a candidate for a new physical test.

If the new initial surface is within $e_0$ of the initial sampling set, its complete diameter is at most $D_f+2e_0$. If the two matched arrays have respective pointwise position error $e_X,e_Y$, use $d\ge\gamma(D_f+2e_0)+e_X+e_Y$. This follows from the triangle inequality for each rigid map before minimizing over it. With exact material samples the last two terms vanish. These implications concern matched material positions. Positive unlabelled shape distance, the entire common metric and reach for every time retain their own hypotheses. In a nonlinear rotation parameter this affine model applies after fixing the rotation, or by evaluating a fresh finite candidate with its true coordinates.
