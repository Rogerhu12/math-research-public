# R3449. The central material peak after the radial change

In R3397 write $P_\lambda$ for the true full-motion peak in ppb. Then
$$
 .88803396957810<P_1<.94251124.
$$
For every $0\le a<b\le1$ with $a\le.15$,
$$
 P_b<P_a-.00083(b-a).
$$
The first parameter may also range up to $.156$ if the factor is reduced to $.00009$. These comparisons include the version with the shorter retained time interval.

[Physical tangents](https://github.com/Rogerhu12/math-research-public/actions/runs/49251127613). Use the 640-bit R3421 calculation with all 120 translated polynomial coefficients. Add the exact product $sA$ of R3397 before spatial differentiation, with the same clock as there. Take the binary64 time $.6458248632678928$, angle zero and the right endpoint of zero-based radial cell 469 on the common refinement of R3381. For the two signed eigenvalues $m\pm r$ against the initial metric, the balls imply
$$
 .39607662127290907<m<.39607662127290908,\qquad
 .49195734830519941<r<.49195734830519942.
$$
Use $m+r$, without the $10^{-10}$ discount of the ranking key.

At the exact R3421 label use $H=g^{-1}(G_0-g)10^9$ and $B=g^{-1}(G_1-g)10^9$, with $g$ the initial metric and $G_\lambda$ the current one. The old larger eigenvalue is $\eta>.96194903298462$. If $\xi$ is the smaller one, $E=(H-\xi I)/(\eta-\xi)$ is the rank-one $g$-orthogonal projection on the old maximizing direction. Thus $\operatorname{tr}(EB)$ evaluates the new signed price in that same material direction. The CARRIED_MATERIAL_DIRECTION balls give
$$
 .83793895666549259<\operatorname{tr}(EB)<.83793895666549260
$$
while the larger eigenvalue of $B$ is in $(.83871798973365086,.83871798973365087)$.

By R3397 the differential variance on every reference unit vector is below $Q=4\cdot10^{-8}$ ppb, so
$$
 P_a\ge (1-a)\eta+a\operatorname{tr}(EB)-a(1-a)Q.
$$
The lower bound exceeds $.94334750$ up to $.15$ and $.94260342$ up to $.156$. Now interpolate between $a$ and $1$ with fraction $v=(b-a)/(1-a)$. Polarization gives
$$
 P_b\le P_a-v(P_a-P_1)+v(1-v)(1-a)^2Q.
$$
Substitution of the two lower bounds and R3397's upper bound proves the claims. The two tested times precede the attenuation strip in the shorter version.

Report SHA-256

    623607412d91f67148252a31e13cb91a8c3b4f14656bbf436b0283502b2cb523
