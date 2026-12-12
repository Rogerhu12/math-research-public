# R2406. Reduce the exact cubic spectral price to two scalar polynomials and eliminate the mixed entry

**Exact primal test.** Use R2346's two inverse labels, columns $T_\xi,T_\eta$, $a=p'/(2b),d=q'/(2b),J=1+a+d>0$. Take any smooth odd source tensor $R$ under joint reflection, in particular R2374's entire cubic coefficient. Let $G$ be the fixed positive reference in the original fast coordinates. Write $g_{ij}=G(T_i,T_j)$ in the pulled-back frame. This reduces the **uniform spectral** optimization to two scalar even trigonometric polynomials and elementary inequalities. It applies also at vanishing amplitudes.

For the source set $r=R(T_\xi,T_\xi)/2,\ s=R(T_\eta,T_\eta)/2$, $H=(r_\eta+s_\xi)/J$. Let $m_1$ be the $\eta$-mean of $H$ minus its joint mean and $m_2$ the $\xi$-mean minus the joint mean. Put
$$
 C=-\langle a m_1\rangle-\langle d m_2\rangle .
$$
This is the joint mean since $\langle JH\rangle=0$. For the cubic physical source one can use just
$$
 m_i=-(L_i-\langle L_i\rangle)/2
$$
from R2374. Indeed the integral pairing with the cofactor Hessian of $\alpha(\xi)$ is
$$
 2\left\langle \alpha''s/J-\alpha'(a's+d'r)/J^2\right\rangle
 =-2\langle\alpha'H\rangle .
$$
Here $D^2_y\xi$ is the negative of $[a'D\xi\otimes D\xi+d'D\eta\otimes D\eta]/J$. Integrating the first term in $\xi$ cancels $a's$, and integrating in $\eta$ gives the last equality. Exchange labels for the other pairing.

Let $P$ denote the zero-mean primitive after subtracting the mean of its one-variable argument. A particular pair of remaining diagonal halves is
$$
 r_*=(1+a)P m_2+P(d m_2)+C P d,\qquad
 s_*=(1+d)P m_1+P(a m_1)+C P a .
$$
Indeed $\partial_\eta r_*+\partial_\xi s_*=J(m_1+m_2+C)$. Both halves are odd. Taking zero mixed entry leaves exactly the required line averages and the rest is removable by R2350, with no division by either amplitude.

**All competing diagonals.** Vary even periodic scalar functions $U,V$ freely and set
$$
 r'=r_*+(1+a)U_\xi+V_\xi,\qquad
 s'=s_*+dU_\eta-V_\eta .
$$
These are precisely the available odd diagonals. In the original fast tangent variable of R2346 take $A_1=U+V,A_2=-V$. The added diagonal halves are $T_\xi\cdot A_\xi,T_\eta\cdot A_\eta$. Conversely every tangential field admits this representation, and the normal variable changes only the mixed entry. Joint odd projection of any competing residual cannot increase its norm since the norm ball is symmetric and $g_{ij}$ are even. Even tangent potentials and odd normal field suffice by the cell parity. Only the *first* derivatives of the two scalar fields enter these formulas.

**Test at price $\tau>0$.** Define
$$
 A_\pm=\sqrt{(\tau g_{11}\pm2r')(\tau g_{22}\pm2s')}.
$$
Require at every phase
$$
 2|r'|<\tau g_{11},\qquad 2|s'|<\tau g_{22},\qquad
 2\tau|g_{12}|< A_-+A_+ .
$$
These inequalities hold for some two even trigonometric polynomials if and only if the frozen optimum is strictly below $\tau$. This is a convex feasibility test because the geometric mean is concave on the positive quadrant.

Indeed the two strict matrix inequalities for the remaining tensor are the displayed diagonal tests plus intersection of two open intervals for its mixed entry. Their centers and radii are $(\tau g_{12},A_-)$ and $(-\tau g_{12},A_+)$. Under strict overlap the smooth choice
$$
 z=\tau g_{12}(A_+-A_-)/(A_-+A_+)
$$
lies in both and is odd. The linearized normal freedom recovers this entry by dividing its required increment by $-2bJ$ in the pulled-back mixed equation, after accounting for the tangent contribution. The R2346 change of unknowns then gives physical position correctors. Conversely a smooth strict competitor keeps positive margins on the compact torus, so approximate its two even potentials in $C^1$ by even trigonometric polynomials. This proves the equivalence and convergence of the nested degree infima without imposing a cutoff on the mixed entry.

The first particular pair uses only the two slow transport functions. The final formula allows the entire off-diagonal tensor to be optimized without an independent mesh of normal coefficients. The test still ranges over all fast phases, and an actual finite-frequency wave has to include the correction's derivatives at higher orders.
