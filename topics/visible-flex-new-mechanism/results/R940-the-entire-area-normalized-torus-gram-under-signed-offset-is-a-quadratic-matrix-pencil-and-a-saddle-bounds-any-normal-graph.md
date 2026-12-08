# The entire area-normalized torus Gram under signed offset is a quadratic matrix pencil

Fix one smooth part of a regular registered torus $X$ with outward normal $n$, first form $G$, second form $B$ in the convention $dn=-S\,dX$, and $C=BG^{-1}B$. For a spatially constant signed distance $d$ inside the true normal tube, the exact new first form is $G-2dB+d^2C$. If the required area is $A_*$, and the raw geometry has area $A$ and $M_2=\int\mathrm{tr}(G^{-1}B)\,dA$, Gauss–Bonnet gives the full normalized form
$$
 G_d^{\rm norm}=\frac{A_*}{A-dM_2}(G-2dB+d^2 C).
$$
This formula includes arbitrary positive initial material bases, shear, and nonprincipal target axes. Here $G,B,C$ must all be transformed by the full same material Jacobian. Total area and the signed mean-curvature integral are invariant under re-registration.

For a fixed positive target $H$ and tolerance $0\le\epsilon<1$, the two Loewner tests are exactly
$$
 A_*(G-2dB+d^2C)-(1-\epsilon)(A-dM_2)H\succeq0,\qquad
 (1+\epsilon)(A-dM_2)H-A_*(G-2dB+d^2C)\succeq0 .
$$
The denominator is positive on the regular interval. Test both diagonal entries and the determinant of each symmetric two by two matrix. They have degrees at most two and four. Thus at finitely many specified material points and one time the full feasible signed-distance set is a finite union of closed intervals and isolated points inside any compact regular signed-distance window. With exact input coefficients one can isolate the real roots, testing all open components and roots, including identically zero polynomials. A pointwise choice of offsets at unrelated times supplies no continuous selection by itself. The [actual whole-movie program](../scripts/r940_select_a_continuous_signed_offset_on_the_actual_joint_torus_with_the_full_area_normalized_quadratic_gram_pencil.py) uses nine knots with explicitly affine interpolation and jointly prices intermediate times. Its independent numerical grids do not exhaust all continuous positions or times.

There is a convex relaxation without loss for testing the convex hull of one normalized parallel family. For $l\le d\le u$, write $m_0=s^2,m_1=s^2d,m_2=s^2d^2$. Its conic hull is exactly
$$
 \begin{pmatrix}m_0&m_1\\m_1&m_2\end{pmatrix}\succeq0,\qquad
 m_2\le(l+u)m_1-lu m_0.
$$
For $m_0>0$, the normalized mean belongs to $[l,u]$ and the variance ranges from zero to $(u-m_1/m_0)(m_1/m_0-l)$. Mix the mass at the mean with the two endpoint masses having the same mean to attain every value in that interval. If $m_0=0$, all three entries vanish. Intersect this cone with $A m_0-M_2m_1=A_*$. A representing measure $d\mu(d)$ on $[l,u]$ then gives a probability measure $(A-dM_2)d\mu/A_*$ on the normalized actual offsets. This proves that the intersection is the convex hull of the correctly area-normalized family. Its image in the sampled/full metric field is the linear expression $m_0G-2m_1B+m_2C$. A true single offset still requires $m_0m_2=m_1^2$.

## A necessary point test allowing a nonconstant normal displacement

For a differentiable scalar displacement $f(p)$ with the same material registration, the literal graph $X+fn$ has first form
$$
 G_f=G-2fB+f^2C+df\otimes df .
$$
At an exact prescribed $H$ the difference $H-G+2fB-f^2C$ must be rank at most one and positive semidefinite. Its determinant is a quartic polynomial in the value $f(p)$, with possible degeneracies. At a simple root where the coefficient fields are differentiable, implicit differentiation gives the only possible material gradient of that branch. Its square must equal the same matrix. Singular roots and identically zero determinants require separate analysis. The formula is a first-derivative necessity even where a proposed graph has only $C^1$ regularity. Making $f$ nonconstant on a $C^2$ raw base does not automatically give a $C^2$ graph as a material map or a $C^2$ level surface.

There is a scalar certificate at any saddle, independent of how large $f$ or its gradient is. In the $G$-orthonormal principal frame, let $k_1<0<k_2$ and let $h_1,h_2$ be the two target diagonal entries there. The inequality $G_f\preceq(1+\epsilon)H$ implies
$$
 |1-k_i f|\le\sqrt{1+\epsilon}\,\sqrt{h_i}\quad(i=1,2).
$$
Multiply the two identities for $1-k_i f$ by the positive weights $k_2$ and $-k_1$ and add. The displacement cancels, giving
$$
 1+\epsilon\ \ge\ \left(\frac{k_2-k_1}{k_2\sqrt{h_1}-k_1\sqrt{h_2}}\right)^2 .
$$
The two diagonal upper tests alone attain this minimum when the positive ratios $(1-k_i f)/\sqrt{h_i}$ agree. Full upper shear and the lower metric bound can strengthen it. If one normal curvature vanishes, its direction instead immediately gives $(1+\epsilon)h_i\ge1$. These tests concern fixed $H$ and the specified full material differential. Changing the material Jacobian, changing the world surface, or releasing the fixed target changes the input.

### Nine time knots on the retained physical surface

The physical input is the retained four-step surface with its original registration. A second signed normal offset was allowed at each of nine time knots. The cap on its magnitude was $11127/500000$ in the unscaled coordinates. The recovered lower bound for the reach of the unscaled antecedent was strictly greater than this cap. The calculation included the consequent area normalization in every entry of the metric tensor. The common tensor field used for comparison was fixed before selecting the offsets.

The selected trial had offsets $0,0,-0.011127,-0.003709,-0.003709,-0.003709,0.007418,0.007418,0$. On the independent 65-time grid its largest absolute relative log eigenvalue stayed at $0.21413118295$, at the terminal time. The largest relative Gram error stayed at $0.23878515163$. The smallest sampled radius changed from $0.9563392427$ to $0.9543690710$ and the marked half chord difference stayed at $2.9539742451$. The trial was discarded. For this choice of fixed initial registration and common field, the initial surface alone gives the sampled log cost $0.12661144327$ and relative cost $0.13272206927$. Moving the terminal offset or changing the registration requires a separate calculation.

The source was submitted at `41426857`. Run `48148689022`, job `147769603060`, produced artifact `16211505508` (88322 bytes, SHA-256 `2f816d83e39a4bc2d886fb736396e2467fde761ce73b2d4b0dedac3c110b5eac`). The artifact contains the complete nine-knot return and the independent per-time values. These are finite evaluations. The prior all-time reach and endpoint macro certificates refer to the original certified parent.
