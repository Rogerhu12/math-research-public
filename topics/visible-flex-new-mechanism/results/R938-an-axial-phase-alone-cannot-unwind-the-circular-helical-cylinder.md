# Axial phase compatibility on the circular helical cylinder

Fix the helical capsule with $R=.105$, $\kappa=1/.212$ on its constant-turn interval, initial torsion $n_0\kappa$ with $n_0=12/5$, and the terminal planar centre curve with this same curvature. Compare the circular surfaces at the same longitudinal arclength $s$. Allow any continuously differentiable rotation of the labelled transverse circle by $\psi(s)$ and any global rigid motion. For this class the relative metric error in operator norm is greater than $1.6$ somewhere on the constant-turn interval. This conclusion uses only that interval. It allows arbitrary values and winding of the lifted phase at its two ends.

Put $q=R\kappa$ and $H=1+q\sin\phi$. The initial metric is
$$
H^2ds^2+R^2(d\phi+n_0\kappa\,ds)^2 .
$$
For the terminal circle rotated by $\psi$ replace $H$ by $1+q\sin(\phi+\psi)$ and $n_0\kappa$ by $\psi'$. In the dual frame of the two displayed initial orthonormal one-forms the terminal Gram matrix is
$$
\begin{pmatrix}
(1+q\sin(\phi+\psi))^2/H^2+d^2&d\\d&1
\end{pmatrix},
\qquad d=R(\psi'-n_0\kappa)/H.
$$
These formulas follow by differentiating the circular position using its Frenet frame. They concern the complete analytic circles.

Suppose the error is at most $8/5$. The upper bound on the first diagonal implies
$$
q|\sin(\psi/2)|\le \frac{\sqrt{13/5}-1}{\sqrt{13/5}+1}<.235 .
$$
Indeed one of $\phi=-\psi/2,\pi-\psi/2$ has the two sines equal to $-|\sin(\psi/2)|$ and $+|\sin(\psi/2)|$ in that order. Since $q>.495$ we have $|\sin(\psi/2)|<.475<\sin(.5)$, the last inequality following from $.5-.5^3/6>.475$. Continuity thus confines the entire phase lift to one interval of width $2$ about one multiple of $2\pi$. At $\sin\phi=-1$ the off-diagonal inequality gives
$$
\psi' \ge (12/5)/.212-(8/5)(1-q)/.105>3.6 .
$$
The true constant-curvature interval has length $\pi(.212)-.016>.64$. Its accumulated phase consequently exceeds $2$. This contradicts confinement to one interval.

## What a free section can change

For reference, the pointwise two-sided Gram test of the [finite latitude motion](R935-uniform-relative-Gram-cones-for-a-finite-commuting-latitude-motion.md) also applies to a general current raw slice $Y(s,\theta)$. At $\theta=\phi+\psi$ write $C=Y_\theta$, $E=Y_s$, $P=|\operatorname{proj}_{C^\perp} E|^2/H^2$, $Q=|C|^2/R^2$, and $b=(E\cdot C/|C|^2+\psi'-n_0\kappa)|C|/H$. For $Q>0$ the actual matrix has entries $P+b^2,\sqrt Q\,b,Q$. The upper bound $UI$ gives $P,Q\le U$ and $b^2\le(U-P)(U-Q)/U$. A positive lower bound $LI$ gives $P,Q\ge L$ and $b^2\le(P-L)(Q-L)/L$. These determinant tests keep the same material angle and the same phase derivative at all observations on a slice. Free center motion changes $E$. A genuinely nonplanar or noncircular section also changes $C$ or the component of $E$ orthogonal to it. The [two-rotation source](../scripts/r938_two_whole_unit_sphere_rotations_and_their_real_closed_polynomial_primitive.py) and the Cartesian corrections of the actual 85-change shell retain these additional freedoms. The circular calculation above supplies no error lower bound for that full shell.
