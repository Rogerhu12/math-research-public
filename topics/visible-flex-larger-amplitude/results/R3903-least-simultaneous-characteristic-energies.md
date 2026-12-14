# R3903. Least simultaneous characteristic energies at a given price

Fix a saddle label in an orthonormal material frame. Let $B$ be the indefinite second form, $u,v$ its two unit null directions with $u\cdot v=c\ge0$, $s=\sqrt{1-c^2}$. Write $v^\perp,u^\perp$ for the perpendicular unit covectors. Given any symmetric residual $R$, consider
$$
 H=R+\lambda B+z_1(v^\perp)^2+z_2(u^\perp)^2,\qquad z_i\ge0,\qquad \lambda\in\mathbb R.
$$
This is the leading price problem with free normal displacement and the two positive wave energies of R3851. Order the lines and their energies so $\alpha=R[u]\ge\beta=R[v]$.

For $\tau>0$, the constraint $\|H\|_{\rm op}\le\tau$ is impossible if $\alpha>\tau$. Otherwise define
$$
 A=\max(\alpha,-\tau),\quad p=(A+\tau)/(2\tau),\qquad
 D=\max\{\beta,-\tau+2\tau(c\sqrt p-s\sqrt{1-p})_+^2\}.
$$
Then **both** energy minima are attained together:
$$
 z_1^*=(A-\alpha)/s^2,\qquad z_2^*=(D-\beta)/s^2.
$$
In particular for any downward closed admissible energy set, feasibility is equivalent to membership of this one pair. For the pointwise closed convex hull in R3851 it suffices and is necessary to test
$$
 (A-\alpha)/\ell_1^2+(D-\beta)/\ell_2^2
 \ \le\ s^2\big[\pi/(\sqrt3\,a)\big]^2
$$
with the period scales ordered as the corresponding covectors. This is a test of the hull, not a claim of simultaneous nonlinear realization. At $\tau=0$ the condition is $\alpha\le0$, with the same formula for the energies using $A=D=0$.

## Proof

The evaluations of $H$ are exactly $\alpha+s^2z_1$ and $\beta+s^2z_2$. Conversely any symmetric matrix with these two evaluations is obtained by choosing $\lambda$, since the two evaluations have common kernel $\mathbb R B$. This proves the zero-price case and the rejection test.

Write $H=2\tau P-\tau I$. The price bound is $0\le P\le I$. For a given $P[u]=p$, the least possible $P[v]$ is
$$
 f(p)=(c\sqrt p-s\sqrt{1-p})_+^2 .
$$
Indeed if $P[v]=q$, Cauchy applied to $P$ and $I-P$ gives $c\le\sqrt{pq}+\sqrt{(1-p)(1-q)}$. Writing the square roots of $p,q$ as cosines of angles in $[0,\pi/2]$ proves the lower bound. For $p\le s^2$ attain zero with $(p/s^2)(v^\perp)^2$. For $p>s^2$ write $v=cu+sw$ for a unit $w$ perpendicular to $u$ and take the projector onto $\sqrt p\,u-\sqrt{1-p}\,w$. Interpolating with $pI$ now attains every second value from $f(p)$ to $p$.

The first evaluation must be at least $A$. Since $f$ is nondecreasing, the second must be at least $D$. Since $D\le A$, interpolation at the stated $p$ attains both lower bounds. This gives the claimed coordinatewise minimum.

## Projection without energy caps

With unrestricted nonnegative energies and free height, the feasible residuals therefore form the intersection $R[u],R[v]\le\tau$. In Frobenius norm let $a_1=R[u]-\tau$, $a_2=R[v]-\tau$, $r=c^2$. The projection subtracts $m_1u^2+m_2v^2$ using the metric identification, where
$$
 m_i=\max(0,\min((a_i)_+,(a_i-r a_j)/(1-r^2))),\qquad j\ne i.
$$
Indeed the Gram matrix of the two outward normals has diagonal one and off-diagonal $r$. If both constraints bind, the inverse gives the last quotient. When only one has a positive multiplier, that multiplier is its positive excess and the other excess is at most $r$ times it. If neither excess is positive both multipliers vanish. These cases give exactly the displayed formula including ties.

The projection and the energy minima allow a fixed tangent space to be tested before choosing physical phases. Neither the projected stresses of a finite discretization nor pointwise availability of the minimizing energies decides the full motion problem.
