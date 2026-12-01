# Finite boundary fluxes for choosing two physical cap poses on a nonrotational material

Consider a material annulus $A$ cut out of the fixed surface, with a positive $C^1$ metric $g$ and piecewise smooth boundary. Fix the registration of both circles. On them the physical traces are two given closed curves $x_0(p),x_1(p)$, each followed by its own proper rigid motion $R_i x_i+t_i$. The boundary orientation is the increasing $p$ direction on circle 1 and the opposite direction on circle 0. In this statement $R_i$ are actual spatial controls. The separate rigid fit in the definition of material displacement ranges over all of $O(3)$.

[R755](R755-vector-area-harmonic-energy-and-all-pose-budget.md) derived the full vector-area budget and center ellipsoid for a radial metric and circular traces. [R844](R844-complete-boundary-spectrum-for-the-actual-material-capacity-and-horizontal-position.md) and [R934](R934-dirichlet-energy-of-the-two-full-marked-boundaries.md) treated marked boundary spectra. The construction below uses arbitrary measured three-dimensional traces on an arbitrary fixed annular metric. It avoids solving for an exact conformal angle or asserting that a finite harmonic energy with prescribed boundary values bounds the minimum from below.

## A finite matrix controlled by boundary traces

Take one smooth closed one-form $d\chi$ of winding one, normalized by $\int_{\{i\}\times S^1} d\chi=1$ in the increasing boundary direction. One may take $\chi=p/(2\pi)$ locally in an angular chart. Take periodic single-valued smooth functions $\psi_j$ and put $\alpha_0=d\chi$, $\alpha_j=d\psi_j$. Assume that the chosen forms are linearly independent in $L^2_g$. Define

$$
G_{ij}=\int_A\langle\alpha_i,\alpha_j\rangle_g\,dA_g,
\qquad
J_j=\int_{\partial A}Y\alpha_j,
\qquad
M(Y)=\int_A dY\,g^{-1}dY^T\,dA_g .
$$

These formulas also apply to continuous piecewise differentiable single-valued potentials with matching traces across the pieces, and to a winding-one potential whose jumps across a chosen angular cut are a constant. For any spatial vector $v$, Stokes gives $v\cdot J_j=\int_A d(v\cdot Y)\wedge\alpha_j$. This is the metric $L^2$ pairing with $-*\alpha_j$ for the conventional positively oriented Hodge star. The rotated forms have the same Gram matrix $G$. Orthogonal projection in the Hilbert space of one-forms gives

$$
M(Y)\succeq JG^{-1}J^T .                                                  \tag{1}
$$

The sign convention for the common star drops out of (1). Enlarging the space of forms can only raise the right-hand side in Loewner order. The finite bound uses only the material metric in $G$, and only the two physical boundary traces in $J$. Periodic test forms with zero boundary tangential trace have $J_j=0$ but can improve (1) by reducing the energy needed for the other test forms' orthogonal representatives.

Write $G=\begin{pmatrix}G_{00}&k^T\\ k&G_p\end{pmatrix}$ and $J=[J_0,J_p]$. Put

$$
h=G_p^{-1}k,\quad q=G_{00}-k^T h>0,\quad
C=J_pG_p^{-1}J_p^T,\quad v=J_0-J_ph .
$$

For an empty periodic family take $q=G_{00},C=0,v=J_0$. Block elimination gives $JG^{-1}J^T=C+vv^T/q$. The boundary integrals of all the periodic differentials vanish on each separate circle. Therefore $J_p$, and hence $C$, are independent of both translations. For the coordinate $\chi_* = \chi-\sum h_j\psi_j$, set $m_i=\int_{S^1}x_i\,d\chi_*$. Each integral uses the increasing circle direction. The weights have total mass one and may be signed. Consequently

$$
v=(R_1m_1+t_1)-(R_0m_0+t_0).                                             \tag{2}
$$

Both $m_i$ refer to the same winding and the same angular period. Altering a marked boundary parameter without pulling back its test forms changes the calculation.

## Permitted center differences and a prescribed material chord

Let $a=\operatorname{area}_g(A)$ and $B=\tfrac12\int_{\partial A}Y\times dY$. The two closed curves make $B$ independent of both translations. For a regular $Y$ with $dY^TdY\preceq s g$, $s=1+\eta$, let $n$ be its oriented normal and $j=dA_Y/dA_g$. Then $j\le s$, $dYg^{-1}dY^T\preceq s(I-nn^T)$, and $B=\int_A jn\,dA_g$. Scalar Cauchy–Schwarz applied to each spatial component against an arbitrary fixed vector gives the R755 budget $M(Y)\preceq saI-BB^T/(sa)$. With

$$
H=saI-BB^T/(sa)-C,
$$

(1) and (2) require $H\succeq0$, $v\in\operatorname{ran}H$, and $v^T H^\dagger v\le q$. Conversely these three statements exactly characterize the translations allowed by this finite matrix inequality. If $H$ is singular the same formula applies in its range. The allowed set is the compact ellipsoid $\mathcal E=\{\sqrt q H^{1/2}z: |z|\le1\}$. Its support in direction $e$ is $\sqrt{q\, e^THe}$.

Take material markers in two rigid cap pieces, with local physical points $P_0,P_1$. They can lie inside their caps. Let $b=R_1(P_1-m_1)-R_0(P_0-m_0)$, so that their physical chord is $b+v$. Among all center translations allowed by the finite matrix budget, the lengths form the entire interval $[l_-,l_+]$, where

$$
l_+=\max_{|e|=1}\{e\cdot b+\sqrt{qe^THe}\},\qquad
l_-=\max_{|e|\le1}\{e\cdot b-\sqrt{qe^THe}\}.                          \tag{3}
$$

The first formula follows by taking the maximum of the linear support formula for length over two compact sets. For the second let $w$ be the nearest point to zero in $b+\mathcal E$. If $w=0$, every value in the maximum is nonpositive and $e=0$ gives zero. Otherwise $e=w/|w|$ satisfies $e\cdot x\ge |w|$ on this convex set by the nearest-point condition. This proves equality with $l_-$; the reverse inequality holds for every $|e|\le1$. Connectedness supplies every intermediate length. Any terminal pose can be translated to realize each allowed center vector in (2). This is a statement about the boundary model and its finite necessary inequality.

If the initial distance of the same two labels is $l_0$, any terminal distance $l$ gives $\delta_{\rm mat}\ge|l-l_0|/2$ by the reverse triangle inequality, for both components of $O(3)$. Thus (3) provides cap poses for a large-chord construction whenever an allowed endpoint length makes $|l-l_0|$ large enough. To certify a fraction of the true initial diameter one must use that diameter or a proved upper bound in this sufficient test. Exclusion of both extreme lengths for this one labelled pair only excludes that pair as the proposed witness.

## Using the physical field

At each actual time, take the original fixed metric and the true boundary traces at that time. For a chart change, pull the metric and the material curves back together, or integrate over the actual preimage annulus. A fixed finite angular rule and a mass matrix computed by floating quadrature can select a trial. The asserted inequality for every candidate requires enclosures of the actual integrals and a positive inverse bound for $G$ before such computations can certify exclusion.

One can choose any $e$ with $e^THe>0$ and use the explicit boundary-vector proposal $v=\pm\sqrt q\,He/\sqrt{e^THe}$. The two finite rigid poses, the connecting whole-surface field, its three metric entries, both principal curvatures, every ordered normal-ball test, and its full material correspondence must be evaluated together. The end poses alone do not provide a regular annulus spanning them. The interior Cartesian degrees of freedom remain available if a rigid-cap choice obstructs continuation.
