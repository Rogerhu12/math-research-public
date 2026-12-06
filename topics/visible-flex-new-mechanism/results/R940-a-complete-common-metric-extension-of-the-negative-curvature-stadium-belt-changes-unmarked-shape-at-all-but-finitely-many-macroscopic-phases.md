# A complete common-metric extension of the negative-curvature stadium belt must change its unmarked shape at almost every macroscopic phase

**Status: proved.** This is a conditional completion lemma: it removes the need for an artificial asymmetric marker once an actual closed common-metric extension of the specified belt has been constructed. It does **not** construct that extension or transfer the metric of the geometrically closed caps to it.

Session Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-06 18:44 UTC.

## 1. Precise statement

Let $(M,g)$ be a connected compact surface without boundary. Assume that it contains an open annular collar
$$
B=(-W,W)\times(\mathbb R/L\mathbb Z),\qquad
g=dv^2+\cosh^2(dv)\,ds^2,\qquad W,d>0.
$$
Write $C=\{v=0\}$. The metric is smooth on this specified collar. Outside it we need only the intrinsic length metric arising from the closed $C^2$ embeddings below.

Suppose $F_\tau:M\to\mathbb R^3$, $0\le\tau\le.95$, is a $C^2$-continuous family of $C^2$ embeddings inducing **this one exact metric** $g$. On the retained waist, suppose $F_\tau(C)$ is the actual strictly convex planar curve whose radius of curvature in tangent-angle coordinates is
$$
\mathcal R_\tau(\theta)
=1+22\big[(1-\tau)\cos^{64}\theta+\tau\sin^{64}\theta\big].
$$
The fixed material labels on $C$ are the common arclength labels of the construction in [the complete negative-curvature belt](R940-a-complete-periodic-belt-of-constant-negative-curvature-carries-a-large-marked-and-unmarked-motion-between-two-opposed-stadium-axes.md).

Then there are only **finitely many** parameters $\tau\in(1/2,.95]$ for which the complete images $F_\tau(M)$ and $F_0(M)$ are congruent under an arbitrary Euclidean rigid motion, including reflections. In particular, on every nonempty open subinterval of $(1/2,.95)$ the whole-surface unmarked Hausdorff quotient $\delta_E(\tau)$ is strictly positive except at finitely many parameters.

If also
$$
D_0=\operatorname{diam}F_0(M)<9.252,
$$
then some parameter $\tau\in(.91,.95)$ satisfies, on the **same complete surface at the same time**,
$$
\delta_{\rm mat}(\tau)>.3D_0,\qquad \delta_E(\tau)>0.
$$
In fact every parameter of this open interval except a finite set has both properties.

The hypotheses are independent of the choice of the two completing caps. In particular, we do not use the terminal diameter of the earlier geometrically closed but not yet common-metric reference.

## 2. The waist is the only closed geodesic contained in its open collar

A geodesic in the displayed smooth metric, parametrized by unit speed $\ell$, satisfies
$$
v''=P(v)P'(v)(s')^2,\qquad
(v')^2+P(v)^2(s')^2=1,\qquad P(v)=\cosh(dv).
$$
Consider any closed nonconstant geodesic whose entire image lies in $B$. At a positive maximum of $v$, one has $v'=0$, so the unit-speed equation gives $(s')^2=P^{-2}$ and hence
$$v''=P'/P=d\tanh(dv)>0,$$
contradicting the second derivative test. At a negative minimum the reverse contradiction holds. Therefore $v=0$ identically. Its unparametrized image is $C$.

This argument is local to the explicit smooth collar. It does not require a theorem asserting that all geodesics of an arbitrary globally low-regularity metric have a smooth flow.

The intrinsic distance from $C$ to $M\setminus B$ is at least $W$: any escaping path has a first intersection with $v=\pm W$, and its initial segment has length at least $\int|dv|\ge W$. Short enough arcs of $C$ are minimizing in the full intrinsic length metric, since a competing sufficiently short curve cannot leave this collar.

## 3. A compact isometry group has only finitely many waist images

Let $\mathcal G$ be the group of surjective isometries of the compact intrinsic metric space $(M,d_g)$, with the uniform metric
$$
d_\infty(a,b)=\max_{x\in M}d_g(a(x),b(x)).
$$
This group is compact. Indeed all its members and their inverses are $1$-Lipschitz. Arzelà–Ascoli gives uniformly convergent subsequences of both; the two limits remain mutual inverses and preserve distances. This proves compactness directly, without imposing extra differentiability on $g$ outside $B$.

If $d_\infty(a,\mathrm{id})<W$, then $a(C)$ lies entirely in $B$. Isometries preserve locally minimizing curves. Thus $a(C)$ is a closed geodesic in the smooth collar, and Section 2 shows
$$a(C)=C.$$
Consequently the stabilizer of $C$ contains an open neighborhood of the identity.

For an elementary finite-cover version, choose a finite cover of the compact group $\mathcal G$ by uniform balls of radius less than $W/2$. If $a,b$ belong to the same ball, then
$$
d_\infty(b^{-1}a,\mathrm{id})=d_\infty(a,b)<W,
$$
so $a(C)=b(C)$. Hence the complete orbit of the waist consists of only finitely many curves:
$$
\{a(C):a\in\mathcal G\}=\{C_1,\ldots,C_N\}.
$$
We do not claim finiteness of all closed geodesics on $M$; only this isometry orbit is used.

## 4. Whole-image congruence forces one of finitely many spatial waist curvatures

If a rigid motion $T$ satisfies $T(F_\tau(M))=F_0(M)$, the map
$$
a_\tau=F_0^{-1}\circ T\circ F_\tau
$$
is a surjective isometry of $(M,g)$ and therefore of $(M,d_g)$. It follows that
$$
T(F_\tau(C))=F_0(C_i)
$$
for some $i\in\{1,\ldots,N\}$.

Each curve $C_i$ is the image of $C$ under an intrinsic isometry. To avoid any global regularity issue, choose an index that actually occurs in the preceding congruence: then its embedded image $F_0(C_i)$ is a rigid image of the smooth curve $F_\tau(C)$, so it is smooth and has a well-defined minimum of unsigned spatial curvature. Discard indices that never occur, and denote these finitely many minimum curvatures by $m_i$.

For $\tau>1/2$,
$$
(1-\tau)\cos^{64}\theta+\tau\sin^{64}\theta
\le \tau(\cos^{64}\theta+\sin^{64}\theta)\le\tau.
$$
Equality occurs at a vertical tangent angle. Thus
$$
\max_\theta\mathcal R_\tau(\theta)=1+22\tau,\qquad
\min_{F_\tau(C)}\kappa=\frac1{1+22\tau}.
$$
The last quantity is strictly decreasing on $(1/2,.95]$ and is invariant under every Euclidean congruence. A whole-image congruence can therefore occur only at a solution of one of the finitely many equations
$$\frac1{1+22\tau}=m_i.$$
There is at most one solution for each $i$. This proves the finiteness assertion.

For compact nonempty subsets of Euclidean space, zero Hausdorff distance modulo rigid motions is equivalent to actual congruence. To check attainment, take rigid motions whose Hausdorff error tends to zero. Their orthogonal parts have a convergent subsequence. Their translations are bounded, by applying the error bound to any one point of the first compact set. A further subsequence converges to a rigid motion with zero error. Thus all the remaining parameters have strictly positive $\delta_E$, not merely absence of a selected alignment.

## 5. The material and unmarked inequalities hold simultaneously

Put
$$
I=\int_0^{\pi/2}\cos^{65}\theta\,d\theta=\frac{64!!}{65!!},
\qquad A=1+22I,\qquad B=1+\frac{22}{65},
\qquad \Delta=A-B>3.06840909.
$$
Reflection symmetry and the fixed quadrant arclength identify four actual material marks on the waist. Up to one fixed initial coordinate rotation, the first antipodal pair has distance $2A$ initially and $2(A-\tau\Delta)$ at phase $\tau$.

If a rigid alignment places each of these two material points within error $e$ of its initial point, the difference of their pairwise distances is at most $2e$. Therefore
$$
e\ge\tau\Delta.
$$
This argument permits all translations and all of $O(3)$, and uses the original fixed material labels. Taking the supremum over the complete material surface and then the infimum over alignments gives
$$\delta_{\rm mat}(\tau)\ge\tau\Delta.$$
For $\tau>.91$,
$$
\delta_{\rm mat}(\tau)>.91(3.06840909)
=2.7922522719>2.7756=.3(9.252)>.3D_0.
$$
Section 4 leaves only finitely many possible zero-$\delta_E$ parameters in the nonempty interval $(.91,.95)$. Choosing any other parameter proves both inequalities together. The time change $\tau=.95t$ puts the family on the README interval $t\in[0,1]$ without altering any of these statements.

## 6. Exact scope for ongoing completion

1. This is an exact extension theorem conditional on the existence of the whole common-metric family and its initial diameter bound. It adds no assumption that the final caps retain the previous geometric poses.
2. It does not infer exact geodesic preservation from one $10^{-6}$ metric-error sample. A numerical completion must still keep one $g$ fixed and show the required convergence, or separately establish a positive unmarked separation for its computed full fields.
3. The argument does not apply to a pure material phase shift of one fixed stadium image: in that motion the spatial curvature distribution of the waist is constant. Here the radius-of-curvature function changes with the actual shape parameter $\tau$.
4. It provides strict positivity, not a numerical lower bound for $\delta_E$ of an unspecified future completion. The strong numerical lower bound from the already constructed non-common-metric geometric cap family must not be silently transferred.
5. No new mesh calculation is needed for this lemma. Its geometric input is the complete belt source commit `99eb26b836a1e8e1acc2026953bf70de6a66d34d`, blob `bd8c05633dfba6d46899bd656c6bb3448e8f753a`, run **47682881004**, together with the displayed exact formulas. The cited full-belt proof was read at commit `4a9588a39c208b3990d85133f11126062691fba9`, blob `8b9f920e4d757a9cf6b94d04a339767720c56d30`.

## A small material translation releases the hard Cauchy data while preserving the large displacement

The complete hard annulus has the exact metric
$g=dv^2+\cosh^2(dv)ds^2$, with $s$ taken modulo its fixed perimeter $L$.
For any smooth schedule $\eta(\tau)$ with $\eta(0)=0$, the actual hard family

$$
\widetilde X_\tau(s,v)=X_\tau(s+\eta(\tau),v)
$$

has this same metric, the same spatial image, and the same full boundary two-jets translated in $s$. Its two material derivatives and normal are those of the original solution at the translated station. This introduces a genuine freedom in the Cauchy data for a completion whose free-region metric is held fixed in its original material coordinates. In particular the reflection of the hard material coordinate is conjugated by the translation; it is not automatically a reflection of that fixed free-region metric.

This freedom does not remove the original macroscopic motion. Let $s_z$ and $s_z+L/2$ be the two original weak-axis waist labels. At phase zero their positions are $\pm b e_z$. Before the translation, their positions at phase $\tau$ are

$$
\pm \bigl(b+\tau(A-b)\bigr)e_z,\qquad A-b>3.06840909.
$$

The unit-speed waist curve is centrally symmetric, its tangent at $s_z$ has zero $z$ component, and its curvature is at most one at every phase. Thus
$|\partial_s T_z|\le1$, and integrating twice gives

$$
e_z\cdot\Gamma_\tau(s_z+\eta)
\ge b+\tau(A-b)-\eta^2/2.
$$

This inequality holds for either sign of $\eta$. Central symmetry gives the opposite point at the other translated label. Their actual distance at the later phase is consequently at least
$2(b+\tau(A-b)-\eta^2/2)$. Every Euclidean isometry preserves their initial distance $2b$. The triangle inequality for these two same material labels therefore proves, for any complete surface extension,

$$
\delta_{\rm mat}(\tau)\ge\tau(A-b)-\eta(\tau)^2/2.
$$

Take the concrete schedule

$$
\eta(\tau)=\frac{.32}{.95}\tau,\qquad 0\le\tau\le.95.
$$

At the endpoint this lower bound exceeds $2.8637886354$. Throughout the open interval $(.949,.95)$ it exceeds $2.8607202264$. The actual oblique-cap initial reference has $D_0<9.49559$, so $.3D_0<2.848677$. The same material witnesses therefore still satisfy the topic's macroscopic threshold with a strict margin. If a complete common-metric family with this initial reference and this translated hard annulus is obtained, the theorem above applies unchanged to its waist: the spatial curve $\Gamma_\tau$ is unchanged by the translation, so its minimum curvature is still strictly monotone for $\tau>.5$. All but finitely many phases in $(.949,.95)$ then also have $\delta_{\rm E}>0$.

The initial reference and whole-geometry bounds are in
[the oblique transverse-cylinder construction](R940-an-oblique-transverse-cylinder-closes-the-stronger-stadium-to-a-thick-asymmetric-high-cap-with-small-enough-initial-diameter.md),
commit 3886233ea0b12021eb70464126a1317210557d22.
The present conclusion supplies valid translated hard boundary data and strict material-displacement bounds. The free return and both caps must still be solved on their one fixed metric; a relabeling of the hard annulus by itself is not that solution.
