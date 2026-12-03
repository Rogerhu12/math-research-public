# A near chord and a distant meridian between two hard latitudes bound the common metric error

Let a closed $C^2$ embedded sphere of reach at least $r>0$ carry two specified material latitudes $L,R$. Denote their spatial images by $\Gamma_L,\Gamma_R$. Suppose its actual first fundamental form $I$ satisfies
$$
 (1-\epsilon)g\preceq I\preceq(1+\epsilon)g,\qquad 0\le\epsilon<1,
 \tag{1}
$$
where $g$ is an invariant reference metric extending over the sphere with its two regular poles. The usual angular coordinate has period $2\pi$. In its open latitude annulus allow a radial angular shear and speed, so
$$
 g=E(t)\,dt^2+2F(t)\,dt\,du+G(t)\,du^2,\quad
 d\rho=\sqrt{E-F^2/G}\,dt,\qquad d\theta=du+(F/G)\,dt .
$$
Thus $\rho$ is globally 1-Lipschitz in $g$, and $\theta=\mathrm{constant}$ meridians pair the two circles with one common length $W=\rho_R-\rho_L>0$. In the original coordinate the correspondence is the shift $\zeta=-\int_L^R F/G\,dt$. In particular $\zeta=0$ in a common reflected orthogonal material chart. The complete metric comparison in (1) is needed for the lower bound on paths allowed to leave the candidate bridge.

Put $F_r(d)=2r\arcsin(d/(2r))$ for $0\le d<2r$. Take **any** near pair $x\in\Gamma_L,y\in\Gamma_R$ with $d=|x-y|<2r$. For **every corresponding meridian pair** the length of the world chord satisfies
$$
 \sup_u|X_L(u)-X_R(u+\zeta)|
 \ \le\sqrt{1+\epsilon}\,W
 \ \le\sqrt{\frac{1+\epsilon}{1-\epsilon}}\,F_r(d).
 \tag{2}
$$
On the left one may always use the Hausdorff distance $d_H(\Gamma_L,\Gamma_R)$, dispensing with all registration. On the right one can take the closest chord, without any angular matching. Hence any independently certified lower bound $H$ for the left side and upper bound $d_+<2r$ for a near chord give
$$
 \epsilon\ge
 \max\left(0,\frac{H^2-F_r(d_+)^2}{H^2+F_r(d_+)^2}\right)
 \tag{3}
$$
when the denominator is positive. A strict positive value applies to every choice of the intervening metric coefficients and every spatial bridge joining the same two marked ends under the hypotheses. It is already a lower bound on a zeroth-order *metric* error, for which limits of second derivatives are unnecessary.

Indeed every world path between the two circles has length at least $\sqrt{1-\epsilon}\,W$. Every $\theta$-meridian from one to the other has world length at most $\sqrt{1+\epsilon}\,W$. The near-chord bound for the intrinsic world distance $d_I(x,y)\le F_r(d)$ is the metric distortion theorem of Boissonnat, Lieutier and Wintraecken. [Theorem 1 and Lemma 3, Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology 3 (2019), 29–58](https://link.springer.com/article/10.1007/s41468-019-00029-8)

Here is a short verification in the present $C^2$ setting. Project the segment from $x$ to $y$ onto the embedded surface. Its nearest point at fraction $t$ is unique and continuous, since the segment lies within distance $d/2<r$ of the surface, and lies within distance $td+\min(td,(1-t)d)\le d$ of $x$. Intrinsic distance from $x$ along these projected points varies continuously. If it reaches $\pi r$, a shortest unit-speed surface geodesic of that length has world curvature at most $1/r$. Integrating its tangent against its middle tangent gives a chord of at least $2r$, contradicting the preceding Euclidean bound. Thus the shortest geodesic from $x$ to $y$ has length $l<\pi r$; the same integration now gives $d\ge2r\sin(l/(2r))$. Equation (2) follows. More generally a near pair in the two *retained collars*, with known reference radial distances $a$ before $L$ and $b$ after $R$, yields $W\le F_r(d)/\sqrt{1-\epsilon}-a-b$.

The invariant-reference hypothesis also follows from some full orbit comparisons. If every circular shift $T_\alpha$ of a given world metric satisfies (1) with the same arbitrary reference $g_0$ in place of $g$, then pull back by $T_{-\alpha}$ and average over the full circle. The invariant $g=\int T_{-\alpha}^*g_0\,d\alpha/(2\pi)$ satisfies (1) with the **same** $\epsilon$. Application to a shorter physical phase interval requires its actual symmetries to supply all of the comparisons used in this argument.

**Position boxes and finite angular ambiguity.** With known $\zeta$, a single matched far chord lower bound and a single near chord upper bound suffice in (3); only four position enclosures are needed. If the registration is free, a fixed far pair alone cannot stand in for a matched one. For example, for any unit $v$,
$$
 d_H(\Gamma_L,\Gamma_R)\ge
 \left|\max_{x\in\Gamma_L}v\cdot x-\max_{y\in\Gamma_R}v\cdot y\right|.
$$
A certified directional support upper bound on one whole circle and a strict point lower bound on the other then suffice. For specified regular rim functions with angular Lipschitz constant $M_R$, sampled shifts $\zeta_j$ of covering radius $\delta$ instead give the independent lower bound
$$
 \inf_\zeta\sup_u |X_L(u)-X_R(u+\zeta)|
 \ \ge\min_j\max_{i}|X_L(u_i)-X_R(u_i+\zeta_j)|-M_R\delta .
$$
Handle both orientation choices if the gluing permits an angular reversal. A position box of Euclidean radius $\delta_i$ contributes at most $\delta_i+\delta_j$ uncertainty to the chord of its two centers. These statements separate a certificate for all admissible registrations from a diagnostic on one finite ray or a selected numerical material clock.

**Several retained latitudes and phases.** Let $C_0,\ldots,C_m$ be ordered reference circles with unknown meridian coordinates $\rho_0<\cdots<\rho_m$, common to the phases tested. Put $q=\sqrt{(1+\epsilon)/(1-\epsilon)}$ and $s_i=\sqrt{1+\epsilon}\,\rho_i$. For $i<j$, every certified matched far chord or registration-independent Hausdorff lower bound yields $s_j-s_i\ge H_{ij}$. Every certified upper bound $d_{ij}<2r$ on one near chord yields $s_i-s_j\ge -qF_r(d_{ij})$. These observations may come from different embeddings of the *same marked reference metric*. Each individual chord is measured within a single spatial embedding. For an unknown gluing shift use a lower bound valid for every admissible registration. The different numerical bridge candidates in this project are distinct objects and may not be combined as phases without a genuine common-metric assertion.

Use the bounds as directed edge weights, an $H$ edge forward and a $-qF$ edge backward. Include the adjacent zero lower bounds if desired. Feasibility of these weak scalar difference constraints is equivalent to every directed cycle having nonpositive total weight: necessity follows by telescoping, and for sufficiency join a super-source to each node by a zero edge and use the maximum path weight as $s_i$. Removing any cycle cannot decrease a path's weight, so it suffices to take simple paths. This relaxation need not produce a strictly increasing coordinate or an embedding. In particular any cycle with $H_*=\sum H>0$ and $F_*=\sum F>0$ gives
$$
 q\ge H_*/F_*,\qquad
 \epsilon\ge\max\left(0,\frac{H_*^2-F_*^2}{H_*^2+F_*^2}\right).
 \tag{4}
$$
A positive cycle with $F_*=0$ is inconsistent for every $q$. The largest cycle ratio is the exact lower bound on $q$ from this finite system, with $q\ge1$. The lower edges $0\to1\to2$ and one near chord from $2$ back to $0$ already test the *sum* of the two separated widths, even if each individual pair leaves its width unbounded above. One can certify a failure simply by listing a single cycle, its position boxes, the outward lower integers for the far edges and upper bounds for the near edges. No claim of optimality of the search is necessary.

The theorem does not assert that previous archived rim arrays enclose the limiting continuous donor. A cross-circle gap of $2r$ or greater gives no upper bound through this test. Its purpose is to decide what two fixed ends permit before building or refining their free bridge. Integral curves within that bridge, cross-piece normal fibers and the full surface requirements must still be checked separately.
