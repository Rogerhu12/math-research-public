# R1522 — Exact full-E(3) pole witnesses and their actual near-path costs

**已证明。** The exact minimax formulas below concern the stated marked subsets. They give lower bounds for the material quotient of any whole body containing those labels. An upper bound for a subset witness is not an upper bound for all other material marks or intermediate times.

## 1. Antipodal polar pair with a fixed labeled equator

Fix $R,H,d>0$. The equator consists of the actual labels
$$
x(q)=R(\cos q,\sin q,0),
$$
fixed pointwise between the two states. The initial poles are $\pm a$, $a=(d,0,H)$, and the final poles are $\pm b$, $b=(-d,0,H)$. Let $\delta_A$ be the infimum, over $Q\in O(3)$ and translations $t$, of the maximum discrepancy on this entire marked set.

All initial and final labels occur in antipodal pairs. For every error vector $v$,
$\max\{|v+t|,|-v+t|\}\geq|v|$. Translation zero is therefore optimal for each fixed $Q$.

For a proper rotation of angle $\alpha\in[0,\pi]$, the exact equator error is
$$
\sup_q |Qx(q)-x(q)|=2R\sin(\alpha/2).
$$
Indeed the rotation displacement is $2\sin(\alpha/2)$ times distance from its axis. The equatorial plane intersects the plane perpendicular to that axis in a line, so its unit circle attains the operator norm.

Write $B=\sqrt{d^2+H^2}$ and $\gamma=2\arctan(d/H)$. The angle between $a$ and $b$ is $\gamma$, whereas a rotation of angle $\alpha$ moves any unit vector through at most $\alpha$. Hence its polar error is at least
$2B\sin((\gamma-\alpha)_+/2)$. Rotation about the $y$ axis toward $b$ attains this bound. Balancing the two errors gives
$$
(R+H)\sin(\alpha/2)=d\cos(\alpha/2),\qquad
\delta_{SO(3)}=\frac{2Rd}{\sqrt{(R+H)^2+d^2}}.
$$

Improper motions require a separate calculation. Let $J=\operatorname{diag}(1,1,-1)$ and write $Q=OJ$, $O\in SO(3)$. The map $J$ fixes the entire equator and sends $a$ to $-b$. If $O$ has angle $\alpha$, its equator error is again $2R\sin(\alpha/2)$ and its polar error is at least $2B\cos(\alpha/2)$. Both are attained by the appropriate rotation about $y$. Thus
$$
\delta_{\det Q=-1}=\frac{2RB}{\sqrt{R^2+B^2}}.
$$
This is strictly larger than the proper value for $H>0$. After squaring and clearing positive denominators, the difference has numerator
$$
H^2(R^2+B^2)+2RHB^2>0.
$$
The formulas agree when $H=0$. Consequently the exact full-E(3) marked cost is
$$
\boxed{\delta_A=\frac{2Rd}{\sqrt{(R+H)^2+d^2}}.}
$$
No restriction to axis-aligned reflections has been imposed.

## 2. Both initial poles have the same horizontal offset

Now assume $0<d<R$. The initial poles are $a_\pm=(d,0,\pm H)$ and the final poles are $b_\pm=(-d,0,\pm H)$; the equator labels are still fixed.

If a Euclidean registration has maximum marked error at most $e$, it has error at most $e$ on the arithmetic mean of the two poles. The mean moves from $c_0=(d,0,0)$ to $c_1=(-d,0,0)$. Its distance to the actual fixed equator label $A=(R,0,0)$ changes from $R-d$ to $R+d$. Distance invariance and the triangle inequality give $2d\leq2e$. Conversely, registering the initial configuration by the translation $-d e_x$ gives error exactly $d$ on both poles and every equator label. Therefore
$$
\boxed{\delta_B=d.}
$$
This proof includes all improper registrations and all translations. For a whole body, only the lower bound $\delta_{\rm mat}\geq d$ follows automatically; other material points may increase the quotient.

## 3. The same physical labels impose an intrinsic short-path inequality

Suppose the upper initial pole is $p_0=(d,0,H)$ and its later position is $p_1=(-d,0,H)$. A particular material cuff point is fixed at $C=(r,0,z_r)$, where
$$
0<d<r\leq R,\qquad H\geq z_r\geq0,\qquad h=H-z_r.
$$
Assume the initial surface contains an actual curve from $p_0$ to $C$ in the vertical $xz$ plane whose $x$ coordinate increases and whose $z$ coordinate decreases monotonically. Its length is at most
$$
L_-=r-d+h.
$$
The later intrinsic distance between the same material labels is at least their actual Euclidean chord
$$
L_+=\sqrt{(r+d)^2+h^2}.
$$
One exact common metric therefore requires
$$
L_+\leq L_-,\qquad
\boxed{h\geq \frac{2rd}{r-d}.}
$$

More generally, if the two actual metrics satisfy $(1-\epsilon)g\leq I_i\leq(1+\epsilon)g$ for one fixed $g$, distance comparison gives
$$
\boxed{\epsilon\geq
\max\left\{0,\frac{L_+^2-L_-^2}{L_+^2+L_-^2}\right\}.}
$$
Only one genuine initial path is needed; it need not be a shortest path. Making a chosen path longer does not remove a different available short path.

These are fixed-label statements. They survive coordinate changes preserving the identified pole and cuff labels. They do not apply to arbitrary independent endpoint correspondences which identify the pole with a different material point.

## 4. Consequences for the two proposed twenty-percent witnesses

Let $D_0$ be the actual initial diameter of the complete body. The equator and the two poles imply $D_0\geq2R$ and $D_0\geq2H$. Put $a=d/r\in(0,1)$.

For the antipodal witness, exact isometry and the short path give
$$
\frac{\delta_A}{D_0}
\leq\frac{a}{\sqrt{((1+a)/(1-a))^2+a^2}}
\leq\frac1{\sqrt{18+12\sqrt2}}<.1692.
$$
For the last inequality, set $u=a(1-a)/(1+a)$. Its maximum is $3-2\sqrt2$, attained at $a=\sqrt2-1$, and the displayed fraction is $u/\sqrt{1+u^2}$.

If this particular antipodal witness is at least $.2D_0$, the equator diameter instead forces $H\leq\sqrt{24}\,d-R$. Hence $0\leq h/r\leq\sqrt{24}\,a-1$. With $c=\sqrt{24}$,
$$
\frac{L_-^2}{L_+^2}
\leq\frac{2(c-1)^2}{(c+1)^2}.
$$
Here the ratio increases with $h/r$ throughout the stated feasible range. At its upper endpoint it equals
$(c-1)^2/[2a^{-2}-2(c-1)a^{-1}+25]$; completing the square gives the bound. Thus the actual same-label metric comparison requires
$$
\boxed{\epsilon\geq\frac{-25+6\sqrt{24}}{75-2\sqrt{24}}>.0673.}
$$

For the same-offset witness, exact isometry gives
$$
\frac{\delta_B}{D_0}
\leq\frac{a}{2\max\{1,2a/(1-a)\}}\leq\frac16.
$$
The two pieces meet at $a=1/3$.

If instead $\delta_B=d\geq.2D_0$, then $a\geq.4$ and $h/r\leq2.5a$. Consequently
$$
\frac{L_-^2}{L_+^2}
\leq\frac{(1+1.5a)^2}{1+2a+7.25a^2}
\leq\frac{32}{37}.
$$
The ratio increases with $h/r$ up to its stated upper bound and the last expression decreases for $a\geq.4$; its derivative has the sign of $1-11.5a$. The corresponding necessary metric error is
$$
\boxed{\epsilon\geq\frac5{69}>.0724.}
$$

For completeness, the derivative in $x=h/r$ of the squared length ratio has sign
$
(1+a)^2-(1-a)x.
$
At the two relevant upper bounds this is bounded below, respectively, by
$2+(1-c)a+(1+c)a^2$ and $1-.5a+3.5a^2$. Both quadratics are positive; the first has discriminant $17-10\sqrt{24}<0$ and the second has negative discriminant. This proves both monotonicity statements used above.

These are costs of the specified witnesses and the actual monotone initial short path. They are not general upper bounds for a non-monotone or spatial cap, for other material witnesses, or for arbitrary intermediate motions.

## 5. Use in the ongoing work

The shifted-circle graph input has a near-axis monotone path, so changing its angular clock cannot make its chosen polar witness pay twenty percent at a ppm common metric. A new physical transition must genuinely change that geometry or use a different witness; merely selecting a longer meridian is insufficient.

The newer column and spatial-transition inputs explicitly change the old path geometry. Their full angular shortest-path tests, metric equations, curvature and normal tube must still be paid on the actual new closed surface. The exact formulas here provide input tests, not a completion claim. No numerical calculation or earlier failed budget was rerun for this proof.
