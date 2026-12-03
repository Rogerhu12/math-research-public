# The complete spatial annulus determines its own fixed rotational metric from two tangent averages

**已证明（静态原标、全环、确切两端）。** Consider the remaining annulus between the true relieved negative shoulder and the registered positive disk. For one regular $C^2$ world position $X(t,u)$, use the original material angle $u$ of period $2\pi$ at every height. Write $\langle f\rangle=(2\pi)^{-1}\int_0^{2\pi}f\,du$ and put
$$
 T=X_t,\quad U=X_u,\quad E=T\cdot T,\quad F=T\cdot U,\quad J=U\cdot U,\qquad
 A(t)=\langle E\rangle,\quad G(t)=\langle J\rangle.
$$
The registered two mirrors give $F(t,-u)=-F(t,u)$. The following construction is also valid as a diagnostic without that symmetry if the full uncentered $F$ is tested. Define
$$
 s(t)=s(0)+\int_0^t\sqrt{A(v)}\,dv,\qquad
 p(s(t))=\sqrt{G(t)}.
$$
There is a genuine rotational metric $ds^2+p(s)^2du^2$. Its relative error on this entire position is **exactly** the supremum of the operator norm of
$$
 \begin{pmatrix}
 E/A-1&F/\sqrt{AG}\\
 F/\sqrt{AG}&J/G-1
 \end{pmatrix}.
$$
In particular the single annulus is isometric to a rotational metric in this original angle and some meridional length parameter if and only if $E=A,\ F=0,\ J=G$ everywhere. Its common material length is $\int\sqrt A\,dt$. This selects one complete metric from a single map without any adjustable value at an angular sample.

## The reference is genuinely $C^2$

Compact regularity gives $A,G>0$. We have $A'=2\langle T\cdot X_{tt}\rangle$, $G'=2\langle U\cdot X_{tu}\rangle$ and
$$
 G''=2\left\langle |X_{tu}|^2-X_{uu}\cdot X_{tt}\right\rangle .
$$
For smooth positions integrate the $X_u\cdot\partial_u X_{tt}$ term by parts around the full periodic circle. For $C^2$ positions mollify locally in $t,u$ with periodic angle and pass uniformly in all displayed terms, or pass distributionally on the open strip and use the continuous right side. Continuity up to either endpoint gives the one-sided identity there. Thus $t(s)$ is $C^2$, $p(s)$ is $C^2$, and all of the intrinsic curvature
$$
 -p_{ss}/p=-G''/(2AG)+(G')^2/(4AG^2)+A'G'/(4A^2G)
$$
can be read from the same original position two-jet.

Let each end be physically clamped to the full $X,X_t,X_u,X_{tt},X_{tu},X_{uu}$ of its known donor, with $t$ measured there in its outward continuation of meridian arclength. The donor has $A=1,\ A'=0$, $G=p^2$, while $G',G''$ agree by the same two-jet identities. Hence $s_t=1,\ s_{tt}=0$ at both rims and its new $p,p_s,p_{ss}$ exactly extend the donor metric across each end. An affine scaling of the trial coordinate is accounted for before this evaluation. A vertical translation of the entire received disk also translates its bridge endpoint position; it does not change the disk's metric or second form.

If some other diagonal rotational reference $D(t)>0$ satisfies $(1-\varepsilon)D\le dX^\top dX\le(1+\varepsilon)D$ for all angles, its diagonal entries separately obey the averaged inequalities. Consequently the displayed relative norm for the constructed reference is at most $2\varepsilon/(1-\varepsilon)$. In the mirror setting the full mean of the Gram itself is diagonal. This comparison gives a necessary small-error test even when a different common profile would give a better finite tolerance. A varying family of trial maps defines a varying family of averaged metrics. To claim refinement of one fixed target, retain its complete chosen functions and original labels for all later tests. Updates of the averaged reference belong to the initial search. They do not replace the subsequent refinement against the one fixed complete metric required in the topic README.

## Convex steps in the actual Cartesian columns

Fix one material $t,u$ and one ray $z=(z_t,z_u)\ne0$. Use the physical three-vector
$$
 B_X z=z_tT(t,u)+z_uU(t,u)
$$
and use the two separate copies of normalized angular $L^2(S^1;\mathbb R^3)$ to form
$$
 C_X z=(z_tT(t,\cdot),z_uU(t,\cdot)).
$$
Its squared norm is exactly $z_t^2A+z_u^2G$. Both operators are affine-linear in affine Cartesian controls, including a common cap placement when the true endpoint lift includes it. Given an existing regular position $X_0$, define unit vectors in their respective spaces $e_B=B_{X_0}z/|B_{X_0}z|$ and $e_C=C_{X_0}z/\|C_{X_0}z\|$. For fixed $a=\sqrt{1-\varepsilon}, b=\sqrt{1+\varepsilon}$ impose
$$
 |B_X z|\le b\langle e_C,C_X z\rangle,\qquad
 a\|C_X z\|\le e_B\cdot B_X z .
$$
Each is a convex second-order cone in the updated actual position controls. The two cones imply the true two-sided common-metric bounds on this ray. They agree with the true margins at $X_0$ and lose only a quadratic quantity, uniformly on the ray circle for a sufficiently small operator-norm step. Indeed for $W=B,C$ and unit $z$, writing $m=\sigma_{\min}(W_0)$ and $d=\|W-W_0\|<m$, the norm-minus-tangent discrepancy is at most $d^2/[2(m-d)]$ by resolving the increment into its components parallel and perpendicular to $W_0z$. The angular support in the upper constraint is the scalar
$$
 \frac{z_t^2\langle T_0\cdot T\rangle+z_u^2\langle U_0\cdot U\rangle}
 {\sqrt{z_t^2A_0+z_u^2G_0}}.
$$
Thus there is no need to introduce independent clock variables in the convex step. With positive quadrature the same construction is exact for the discrete averages. In either setting the full ray test reduces to two homogeneous binary quartics and the signs before squaring, using the two Gram and two mixed Gram matrices of the physical and averaged columns. Finite quadrature, finitely many material stations, and between-station bounds remain distinct.

The true spindle and the relieved waist already supply fixed hard pieces with room for their separate normal tubes. The intervening position, agreement with the exact shoulder outlet, positive signed immersion, diameter, and cross-piece normal injectivity still have to be established for the same closed object. The average identities provide the genuine metric part of that task and a way to choose its profile once actual end data are available.

[The thick relieved shoulder and pinned spindle](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md) · [Two changing tangent operators and the finite quartic test](R938-two-moving-tangent-columns-have-a-first-order-accurate-finite-common-metric-test.md)
