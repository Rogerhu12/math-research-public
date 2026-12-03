# A single angular clock for a physical annulus is a convex problem for each fixed target metric

Let a regular annular position $X(t,u)$ be $C^2$, with $u$ of period $2\pi$. Write $e=X_u/h$, $h=|X_u|$, $q=e\cdot X_t$ and $S=|X_t-qe|>0$. Fix continuous positive functions $p(t),\lambda(t)$ and $0\leq\varepsilon<1$. We ask for one orientation-preserving lift $\Theta(t,u+2\pi)=\Theta(t,u)+2\pi$ such that, in the original labels,
$$
 (1-\varepsilon) H\preceq I_X\preceq (1+\varepsilon) H,
 \qquad H=\lambda^2dt^2+p^2d\Theta^2.                              \tag{1}
$$
Actual prescribed angular traces, including the two-jets of the identity on protected collars, may be imposed as affine constraints. The physical latitude curves and the two radial profiles in this statement are fixed.

## The two conic inequalities

Put $a=(1+\varepsilon)^{-1/2}$, $b=(1-\varepsilon)^{-1/2}$, and set
$$
 L=\lambda/S,\qquad c=p\Theta_u/h,\qquad
 \sigma=p(\Theta_t-q\Theta_u/h)/S .
$$
There is a clock meeting (1) if and only if one lift obeys the following inequalities at every site. For $a<L<b$ they are precisely
$$
 \left\|(\sigma/\sqrt{b^2-L^2},\ c/b)\right\|_2\leq1,
 \qquad
 \left\|(1,\ \sigma/\sqrt{L^2-a^2})\right\|_2\leq c/a.            \tag{2}
$$
At $L=a$ or $L=b$ require $\sigma=0$ and $a\leq c\leq b$. Outside $[a,b]$ the site is infeasible. When $a=b$, the same endpoint rule applies. These are convex constraints on the derivatives of one angular function. Linearity of the periodicity, end matching and mirror conditions preserves convexity. Every feasible function is strictly increasing in the angular variable since $c\geq a>0$.

Indeed the orthonormal coframe of $I_X$ is $(S\,dt,\,h\,du+q\,dt)$. The matrix for $H$ in this coframe is
$$
 M=\begin{pmatrix} L^2+\sigma^2 & \sigma c\\ \sigma c & c^2\end{pmatrix}.
$$
The upper inequality $M\preceq b^2I$ is equivalent to $c\leq b$, $L\leq b$ and $b^2\sigma^2\leq(b^2-L^2)(b^2-c^2)$, with the $(1,1)$ diagonal retained at degeneracies. The lower inequality $M\succeq a^2I$ gives $c\geq a$ and $a^2\sigma^2\leq(L^2-a^2)(c^2-a^2)$. If $c=a$, it also forces $\sigma=0$ and $L\geq a$. When $c>a$ the determinant itself forces $L\geq a$. The upper determinant and its diagonal likewise give $L\leq b$. Under $a<L<b$, (2) includes both diagonals, even for $c=a,b$. At either endpoint use both original diagonal tests, giving the stated endpoint rule.

For any unchosen $\lambda$, a necessary radial interval on each physical latitude is
$$
 a\max_u S(t,u)\ \leq\lambda(t)\leq b\min_u S(t,u).
$$
Integration of $a\leq c\leq b$ around one full turn gives $aP(t)\leq p(t)\leq bP(t)$, where $P=\int h\,du/(2\pi)$. Consequently a prescribed folded or stretched meridian cannot be repaired solely by an angular relabeling whenever $(\max S^2-\min S^2)/(\max S^2+\min S^2)>\varepsilon$. The two scalar intervals alone do not impose angular integrability.

## Integrability and an explicit finite realization

For $C^2$ clocks one can use $U=\Theta_u$, $T=\Theta_t$ of class $C^1$, both periodic. Impose $U_t=T_u$, $\int_0^{2\pi} U\,du=2\pi$, and anchor one value of the lift. Then
$$
 \Theta(t,u)=\Theta(t_0,0)+\int_{t_0}^t T(v,0)\,dv+\int_0^u U(t,z)\,dz
$$
has these derivatives, with a degree-one diffeomorphism on each circle. Specifying both boundary clocks fixes their relative twist and is an additional affine constraint. In particular (2) for independently chosen pairs $(c,\sigma)$ at different points is only a relaxation.

One finite implementation takes a cubic radial partition of unity $B_j$ and a $C^2$ window $0\leq w\leq1$ with zero two-jet at both protected ends. Set
$$
 \Theta=u+w(t)\sum_j B_j(t)\sum_{k=1}^m d_{jk}\frac{\sin(2ku)}{2k}.
$$
It has the two reflection symmetries, commutes with the half-turn, and preserves all hard end jets. The trigonometric derivative is the convex mixture of $1$ and $1+\sum_k d_{jk}T_k(\cos 2u)$, where $T_k$ denotes the Chebyshev polynomial. Exact rational lower Bernstein coefficients on a subdivision of $[-1,1]$, applied to dyadic $d_{jk}$, suffice for positive orientation at all angles and all radii. The second derivatives of this same lift give the six physical position jets after inversion. Evaluation at finite points of (2) checks only those points. An all-annulus certificate additionally needs simultaneous enclosures of the fixed physical field, the profiles and the chosen single clock on the intervening cells.

For a sampled site every unit vector gives a supporting affine inequality for each norm in (2). Separating by the current unit maximizing vector or solving the cones directly acts on the same global coefficients. Bisection in $\varepsilon$ for fixed $p,\lambda$ preserves nesting. A failure for one fixed choice of profiles or one finite angular basis does not exclude other profiles or more general coordinates. The closed-loop constraint for arbitrary radial profiles and the independent freedom to change the physical latitude surfaces remain as in the companion circulation criterion.

## The circumferential scale can be released without leaving convexity

Keep the physical surface and $\lambda$ fixed. Choose any positive reference function $p_0$ and write $z=p_0/p$. Define $c_0=p_0\Theta_u/h$ and $\sigma_0=p_0(\Theta_t-q\Theta_u/h)/S$. Division of (2) by $p/p_0$ gives exactly
$$
 \left\|(\sigma_0/\sqrt{b^2-L^2},\ c_0/b)\right\|_2\leq z,
 \qquad \left\|(z,\ \sigma_0/\sqrt{L^2-a^2})\right\|_2\leq c_0/a.       \tag{3}
$$
At $L=a$ or $L=b$ the condition is $\sigma_0=0$ and $az\leq c_0\leq bz$. For $z>0$ these two constraints are jointly convex in $z$, $\Theta_t$, and $\Theta_u$. An arbitrary positive $C^2$ radial function $z$ is allowed if the regularity of $p_0$ is the same; then $p=p_0/z$ has that regularity. A chosen positive lower bound on $z$ is a solver guard. A prescribed pair of hard-end profiles can be enforced by their actual reciprocal ratios (with their matching derivatives when needed). Thus the constraint of one common circumferential scale at every physical time is compatible with a conic solve over every angular label. When $p_0=P$ is the true circumference divided by $2\pi$, the exact full-period constraint already implies $1/b\leq z\leq1/a$. Quadrature estimates of $P$ need their own error allowance before those restrictions are imposed as certified bounds.
