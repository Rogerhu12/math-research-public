# Two independent mirror turns can generate one common radius and both complete Cartesian axis jets

**Proved construction conditional on a pair of closed endpoint equations and a linear radius problem.** This construction prescribes one rotational reference and a Cartesian position with that first fundamental form and the required two principal curvatures on both complete mirror meridians. The metric and the rolling conditions between the mirrors remain to be attained. The length and signed endpoint conditions in *The curvature of a fixed circle metric restricts the two physical mirror meridians before spatial fitting* give independent preliminary tests. The single-switch obstruction in *A single early curvature switch in the fixed quintic clock excludes the returned short mirror arc* explains why position and the intrinsic reference must participate together.

## Physical curves first, one radius second

Fix an arclength $L>0$. On mirror $i=0,1$ use signed radial and vertical coordinates in its fixed spatial plane. Choose a smooth signed turning rate $f_i$, with no relation between its sign and the other rate. Put
$$
 \alpha_i(s)=\alpha_{i,0}+\int_0^s f_i,\quad
 T_i=(\sin\alpha_i,\cos\alpha_i),\quad U_i=(\cos\alpha_i,-\sin\alpha_i),\quad
 \gamma_i(s)=x_{i,0}+\int_0^s T_i .
$$
Impose the terminal angle (including its winding), the two components of $\gamma_i(L)=x_{i,L}$, and the signed endpoint rates of both hard physical meridians. These are actual conditions on $f_i$. In particular an approximate match to the planar poses is a measurable remaining defect.

With the two curves fixed, set
$$
 p''=z f_0f_1,\qquad
 p(s)=p_0+v_0s+\int_0^s(s-t)z(t)f_0(t)f_1(t)\,dt. \tag{1}
$$
The terminal conditions on $p,p'$ are two linear moments of $z$. The two conditions on the endpoint values of $p''$ are linear as well. Impose $p>0$, $|f_i|\le B$ and $|z f_i|\le Bp$ for both indices. For the physical factor $U_i$ the required parallel curvature vector is $-z f_{1-i}U_i/p$, and the meridional curvature vector is $f_iU_i$. Their signed product is $-p''/p$ for either orientation of the surface normal. The continuous formula for the parallel curvature remains defined at every zero of $f_i$. There is an additional necessary condition from the entire positive-curvature parallel. Write $N_i=\epsilon_i U_i$ for the two normals induced by the same oriented sphere. If $K>0$, the second form is definite with one sign on the whole connected circle. Its meridional curvatures $\epsilon_i f_i$ at the two mirrors must have the same sign. Equivalently, the combination $\epsilon_0\epsilon_1 f_0f_1<0$ and $\epsilon_0\epsilon_1 z>0$ is forbidden anywhere. For fixed rates this imposes a one-sided bound on $z$ wherever their signed product is negative. Subdivision with rational Bernstein bounds on both factors supplies a whole-interval sufficient certificate for this test. The two mirrors can reverse at different locations. The factorized form (1) is a sufficient choice and can impose additional vanishing when both rates vanish at once.

For continuous piecewise polynomial rates and shape functions, integrating and multiplying the Bernstein polynomials on each interval gives the moment equations without quadrature. For fixed $f_i$, all coefficients of $p$ and $Bp\pm zf_i$ are affine in the coefficients of $z$. Strictly positive Bernstein coefficients after subdivision suffice for the inequalities on the complete interval. If a hard radius and slope are uncertain the linear moment conditions must still hold at the actual endpoint values; robustness of an inequality over a box alone does not pay an endpoint equality.

## Complete jets in one material system

Write $e_i$ for the fixed signed horizontal unit vector perpendicular to the $i$th mirror plane, oriented as the hard $X_u$. For $g=ds^2+p^2du^2$ prescribe the following six jet entries on the entire meridian $u=u_i$:
$$
 X=\gamma_i,\quad X_s=T_i,\quad X_u=p e_i,\quad
 X_{ss}=f_iU_i,\quad X_{su}=p'e_i,\quad
 X_{uu}=-pp'T_i-p zf_{1-i}U_i. \tag{2}
$$
The Levi-Civita acceleration of the $u$ coordinate is $-pp'T_i$. Thus (2) gives the stated first and second forms, with a vanishing mixed second form and a regular tangent plane. At both hard ends impose all the physical jets in (2). In particular the last scalar condition along $U_i$ gives the actual parallel curvature trace even if $f_i=0$. When $p$ and its endpoint value are fixed by (1) and its moment equations this is another linear endpoint condition on $z$. The formulas concern one physical unit radial label $s$. If $s'=\lambda(t)>0$, pull the entries back by the full chain rule, including $X_{tt}=\lambda^2X_{ss}+\lambda'X_s$.

These axis data actually extend to a single $C^2$ position with the full existing hard ends. To see this, on a fundamental quadrant take the union of its two meridians and the two hard strips outside the freed interval. On each axis the derivative of $\gamma_i$ is $T_i$, its second derivative is $f_iU_i$, and the derivative of $p e_i$ is $p'e_i$. Thus (2) defines a Whitney two-jet on that axis. The hard strips already carry the jets of their one prescribed position. At each transverse intersection all entries agree by the explicit endpoint check. The Whitney compatibility inequalities across pieces follow by Taylor expansion from the corner: the distance between a point of the axis and a point of the adjoining exterior strip bounds the sum of their distances to the corner up to a uniform factor in these product coordinates. If both points lie on the same piece use its own Whitney estimates. Apply the $C^2$ Whitney extension theorem to the Cartesian components on the periodic material annulus, using coordinate patches and a partition of unity. Equivalently prescribe all four reflected meridians and average the extension under the finite reflection group. The prescribed jets are equivariant, so averaging retains them. The original two hard strips are retained pointwise. Regularity on the compact union follows from its prescribed positive Gram matrices and persists in some neighborhood of that union.

There is a direct formula when the donor and an initial bridge $Y$ have twice differentiable angular jet traces along each open axis and bounded extra derivatives at the ends. In a small angular interval write $v=u-u_i$ and let $a,b,c$ be the differences between the desired and initial $X,X_u,X_{uu}$ along the axis. Add
$$
 \chi\big(v/\delta(s)\big)\big(a(s)+v b(s)+\tfrac12v^2c(s)\big)
$$
to $Y$, with $\chi$ a smooth even cutoff equal to one near zero. Use disjoint reflected angular intervals and take $\delta(s)=h s(L-s)/L^2$ with $0<h<\pi/2$. The support of each summand shrinks to its corner at a hard end. There $a=o(s^2),a'=o(s),a''=o(1)$, $b=o(s),b'=o(1)$ and $c=o(1)$ in the distance $s$ to the end. With bounded $b'',c',c''$, differentiating the summand up to order two yields zero limits across the end. The same construction holds at $L$. This gives a single explicit trial whose six derivatives everywhere in the free region come from its one position. Away from the constrained axes the full metric, curvature and nonlocal normal chords of this trial require independent control.

## Exact repair of a measured two-component displacement

There is a finite test for completing the endpoint conditions on either mirror when a registered curve nearly closes. Choose two smooth functions $\phi=(\phi_1,\phi_2)$ supported strictly inside the free meridian. Change $\alpha$ to $\alpha+\eta\cdot\phi$ and measure
$$
 F(\eta)=x_0+\int_0^L v(\alpha+\eta\cdot\phi)\,ds-x_L,\qquad
 J=DF(0)=\int_0^L v'(\alpha)\phi^{\mathsf T}\,ds .
$$
Both end tangent angles and both signed end curvatures stay fixed. The norm of any second directional derivative of $F$ is bounded by $M=\int_0^L|\phi|^2ds$ for unit parameter directions. Suppose verified bounds give $\|F(0)\|\le e$, $\sigma_{\min}(J)\ge a>0$ and $2Me/a^2<1$. If $e>0$ set $R=2e/a$. The map $\eta\mapsto\eta-J^{-1}F(\eta)$ sends the closed radius-$R$ ball into itself because its value has norm at most $(e+MR^2/2)/a<R$. Its Lipschitz constant there is at most $MR/a<1$. It has a fixed point, yielding the exact physical terminal position. For $e=0$ choose $\eta=0$. The two independent mirrors can use different disjoint pairs of angular perturbations; their absolute turning-rate changes are bounded by $R\sup|\phi'|$.

Once both corrections are fixed, exactly recover the terminal values of $p,p'$ in (1) by two interior fields $\psi_j$ added to $z$. For row one use the moments of $(L-s)f_0f_1\psi_j$ and for row two the moments of $f_0f_1\psi_j$. If the resulting real $2\times2$ matrix is invertible, solving this one linear system recovers both terminal equalities, leaves $p''$ at both ends unchanged and preserves the specified parallel curvature there. Uniform interval bounds for the matrix and right-hand side give bounds on the two new coefficients over both angle-correction balls. Positivity of $p$, the absolute curvature inequalities and the whole-positive-parallel sign condition must be checked on the corrected coefficient boxes, including cells with a possible zero. For polynomial inputs the resulting radius products and integrals are still polynomial in meridian arclength on each span. This yields a route from rigorous enclosures of the trigonometric displacements and their $2\times2$ linearizations to two exactly registered axis jets. Two floating quadrature orders alone supply no such enclosure.
