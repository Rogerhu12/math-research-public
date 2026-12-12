# R2381. Exact spectral distance for a physical normal displacement and two nonnegative asymptotic loads

Fix a material tangent plane with its prescribed reference inner product $g$. Let $B$ be the signed second form of the current physical position in a $g$-orthonormal frame and $R$ its symmetric strain residual. A normal displacement $f n$ contributes the first-order term $-2fB$. Allow a coefficient $\lambda=-2f$, and on a saddle allow nonnegative loads in the two unit-trace forms $C_\pm$ of [R2373](R2373-intrinsic-smooth-two-wave-loads-across-material-chart-seams.md). For their respective unit kernel vectors $v_\pm$ the exact best spectral error is
$$
 \inf_{\lambda\in\mathbb R,\ p,q\ge0}
 \|R+\lambda B+pC_++qC_-\|_g
 =\max(0,R(v_+,v_+),R(v_-,v_-)).
$$
The optimum has a scalar residual and an explicit physical normal height. With either sign of a nonzero semidefinite $B$, suppressing both waves, the exact minimizing coefficient is $\lambda=-\operatorname{tr}_gR/\operatorname{tr}_gB$. This latter formula applies in particular at every nonflat point of a parabolic curve.

**Proof on a saddle.** Evaluating a proposed residual on $v_\pm$ gives the three lower bounds on the right because $B(v_\pm,v_\pm)=0$ and all wave contributions are nonnegative. Let $\rho$ denote their maximum. Write $\omega=C_+(v_-,v_-)=C_-(v_+,v_+)>0$. In the notation of R2373, $\omega=4\alpha(1-\alpha)$. Set
$$
 p=\frac{\rho-R(v_-,v_-)}{\omega},\qquad
 q=\frac{\rho-R(v_+,v_+)}{\omega}.
$$
Both are nonnegative. The tensor $H=\rho g-R-pC_+-qC_-$ vanishes on both null lines of $B$. In a basis of their two independent vectors both $H$ and $B$ therefore have zero diagonal and $B$ has nonzero off-diagonal entry. Thus $H=\lambda B$ with $\lambda=(H:B)/(B:B)$, using the Hilbert–Schmidt contraction for $g$. This realizes $\rho g$ and proves optimality. The formulas define an unordered pair of weighted squared amplitudes under arbitrary coframe changes. Reversing the physical normal reverses $\lambda$, preserving the displacement $-\lambda n/2$.

**Elliptic and nonflat parabolic points.** Write $T^\circ=T-(\operatorname{tr}_gT)g/2$. In two dimensions $\|T\|_g=|\operatorname{tr}_gT|/2+\|T^\circ\|_g$. For semidefinite $B$, $|\operatorname{tr}_g B|/2\ge\|B^\circ\|_g$. Moving $\lambda$ by $h$ away from trace zero increases the first term by $|h\operatorname{tr}_gB|/2$ and can decrease the second by at most $|h|\|B^\circ\|_g$. This proves the asserted formula, even when $B$ has rank one. If $B=0$ and waves are unavailable, the error is $\|R\|_g$.

**Finite height, regularity and use in physical solves.** For an interval $I$ of allowable normal coefficients, clip the displayed unconstrained minimizer onto $I$. On a saddle, with this clipped $\lambda$, minimize the remaining error by the two-ray trace and off-diagonal rule of R2373 applied to $R+\lambda B$. This is exactly optimal under the constraint. Indeed the value after minimizing over $(p,q)$ is convex in $\lambda$, by joint convexity of the norm and the convex feasible cone. On a semidefinite point clip the trace-canceling coefficient in the same way. Prescribed nonnegative floors on the wave coefficients are handled by first adding the two floor tensors to $R$.

On any closed region strictly inside the saddle set one may instead use
$$
 \rho_\epsilon=\epsilon\log\!\left(1+
  \exp[R(v_+,v_+)/\epsilon]+\exp[R(v_-,v_-)/\epsilon]\right).
$$
Replacing $\rho$ by $\rho_\epsilon$ in the three explicit coefficients gives strictly positive squared wave amplitudes, smooth for smooth geometric data. The residual remains exactly $\rho_\epsilon g$, and $0\le\rho_\epsilon-\rho\le\epsilon\log3$. Squared amplitudes and the actual scalar normal height transform consistently on overlapping charts. Near a parabolic curve, $\omega$ can vanish and the unconstrained height can diverge. A height constraint, a saddle cutoff as in R2373, and a separately evaluated bare or normal-only bound control this region. These are linearized loads. For a genuine normal graph $X+fn$ on a smooth patch with current form $g_X$, its exact Gram tensor is
$$
 g_X-2fB+f^2 B g_X^{-1} B+df\otimes df .
$$
This follows from $dn=-dX\,g_X^{-1}B$ and the unit normal identity. If an independently smoothed transverse unit field is used, its first and second derivatives enter directly in the physical position. Finite two-wave scales likewise require the estimates of [R2242](R2242-a-finite-scale-metric-and-curvature-test-for-double-waves.md).
