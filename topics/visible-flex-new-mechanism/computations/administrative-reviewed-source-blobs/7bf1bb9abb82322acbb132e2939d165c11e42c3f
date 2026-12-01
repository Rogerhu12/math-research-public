# All-time rational metric and reach certificates with an exactly frozen initial surface

The positive rational endpoint construction and its divided-difference atlas are in [the two-endpoint proof](R940B1-two-freely-moving-rational-endpoints-with-a-whole-image-chord-and-width-certificate.md). Here the time variable stays in the same certificate as the material variables. The result supplies a continuous-domain test for a rational physical family and exact operations that enlarge its position space while leaving its selected initial surface unchanged. It neither constructs an isometric family nor asserts convergence of a nonlinear solver.

## One physical position and one fixed initial metric

Let \(p\in S^2\), let \(\phi_i(p)>0\) be a finite rational partition of unity, and let
\[
 B_j^n(t)=\binom njt^j(1-t)^{n-j},\quad
 q(t)=\sum_{j=0}^n w_j B_j^n(t),\quad
 \theta_j(t)=w_jB_j^n(t)/q(t),\qquad w_j>0 .
\]
Use exact rational coefficients for the stored controls and weights. The common physical position is
\[
 X_t(p)=\sum_i\phi_i(p)\sum_{j=0}^n\theta_j(t)P_{ij},
 \qquad P_{ij}\in\mathbb R^3.                                      \tag{1}
\]
More generally the proof applies to any one globally defined rational \(X_t(p)\) whose denominators have a strictly positive certified lower bound. Formula (1) makes that requirement explicit. All positions, tangents, second derivatives and ordered chords below are derivatives or values of (1), including at transition points and both time endpoints.

Choose the actual \(X_0\) once and set \(g_0=dX_0^TdX_0\). Its positive definiteness is part of the certificate. This is a new target if the received experiment used another \(g\); no result for that older target transfers by changing its name. After this choice, all refinements in the last section preserve this same \(X_0\) exactly.

In a material chart set \(J_t=(X_{t,1},X_{t,2})\), \(G_t=J_t^TJ_t\) and \(N_t=X_{t,1}\times X_{t,2}\). For a fixed rational \(0<\varepsilon<1\), certify on the whole chart and all \(t\in[0,1]\)
\[
 (1-\varepsilon)G_0\prec G_t\prec(1+\varepsilon)G_0.                 \tag{2}
\]
Each of the two symmetric differences is positive definite exactly when its first diagonal entry and determinant are positive. All these functions are rational. Positive denominators can be cleared before a polynomial positivity test. Condition (2) implies the coordinate-invariant relative Gram operator bound \(\varepsilon\). In particular, for any two tangent vectors \(u,v\),
\[
 |u^T(G_t-G_0)v|\le
 \varepsilon\sqrt{(u^TG_0u)(v^TG_0v)} .
\]
It therefore controls both diagonal Gram entries and the mixed one with their metric normalization. Checking three diagonal directions at finitely many labels would not establish (2).

## One compact atlas for every ordered pair and every time

Use the two stereographic charts of the unit material sphere. The closed coordinate disks \(|x|\le1\) cover it; the same chart extends to \(|x|\le\sqrt3\). If a source material point is in its chosen closed hemisphere and a target has material chord distance at most \(1/2\), the target lies in this extended chart: its signed height is at least \(-1/2\).

For each such pair write its coordinate difference as \(hv\), with
\[
 0\le h\le3,\qquad
 v\in\{(1,k),(-1,k),(k,1),(k,-1): -1\le k\le1\}.
\]
For a distinct pair take \(h\) to be the largest absolute coordinate difference. The upper bound follows from \(1+\sqrt3<3\). Restrict each compact domain by \(|x|\le1\), \(|x+hv|\le\sqrt3\) and material chord distance at most \(1/2\). Include \(h=0\) with the regular limits below. The remaining ordered pairs have material chord distance at least \(1/2\) and are covered by the two closed unit disks for the source and target separately. These near and far domains cover all pairs; their conditions are polynomial inequalities after positive stereographic denominators are cleared.

In a near chart define the exact regularized differences
\[
 U_t=\frac{X_t(x+hv)-X_t(x)}h,\qquad
 W_t=\frac{X_t(x+hv)-X_t(x)-h\,dX_t(x)v}{h^2}.                    \tag{3}
\]
The values at zero are \(U_t=dX_t(x)v\) and
\(W_t=\tfrac12d^2X_t(x)[v,v]\). The product and reciprocal divided-difference identities proved in the endpoint atlas apply with \(t\) as an additional common variable. They express (3) as rational functions on the entire compact domain without division by \(h\). In particular, they do not replace a short chord by an unrelated second-derivative sample. The same time enters both ends and both difference operands.

Let \(r>0\) be a fixed rational radius. Certify \(|N_t|^2>0\) on both source charts. On every near domain certify
\[
 |N_t|^2|U_t|^4-4r^2(N_t\cdot W_t)^2>0.                         \tag{4}
\]
On every far domain, with \(\Delta_t=X_t(q)-X_t(p)\), certify
\[
 |N_t|^2|\Delta_t|^4-4r^2(N_t\cdot\Delta_t)^2>0.                 \tag{5}
\]
Both are simultaneous statements in time and material. Since \(N_t\cdot dX_t(x)v=0\), the squared normal-ball test factors exactly as \(h^4\) times the left side of (4). Thus (4) implies for distinct near points, and (5) for far points,
\[
 2r\,|n_t(p)\cdot(X_t(q)-X_t(p))|
       < |X_t(q)-X_t(p)|^2,\qquad n_t=N_t/|N_t| .                \tag{6}
\]
The squared test loses no sign information because its left factor before squaring is nonnegative. In fact (4) and (5) force the relevant difference to be nonzero. Hence all \(X_t\) are injective immersions and, by compactness, embeddings.

For completeness, (6) is sufficient for reach at least \(r\). If a point at distance \(d<r\) had two nearest surface points \(p\ne q\), the nearest-point condition would give \(z-X_t(p)=\pm d\,n_t(p)\). Equality of its two distances gives
\(|\Delta_t|^2=2(z-X_t(p))\cdot\Delta_t\), contradicting (6). A nearest point exists by compactness. This proves uniqueness throughout the open \(r\)-tube. Formula (1), with positive denominators on a compact time interval, also gives continuity in the \(C^2\) topology. This argument checks all times, not only a motion interpolated between separately certified endpoints.

## Finite certificates and the meaning of strict margins

Apply exact rational Bernstein subdivision, or outward rational interval subdivision, to all the polynomial tests above and to the polynomial domain inequalities. Discard a box only when a domain inequality proves it disjoint from the specified domain. Accept a box only when all required strict signs follow on its entire intersection; accepting on the entire box is a sufficient implementation. Budget exhaustion is an undecided result.

If every member of the actual rational family is an embedding, the family has a positive immersion margin, satisfies (2) with a strict uniform margin, and has minimum all-time reach strictly greater than \(r\), this procedure terminates after finitely many subdivisions. The normal-ball criterion in the endpoint proof gives strict (4) and (5); the near limit has nonzero tangent \(U_t\), and the far chord stays nonzero by compactness and injectivity. Their continuous extensions are therefore positive on the respective compact domains. Each domain point has a neighborhood where all its tests are positive. Every point of the bounding box outside a domain violates at least one defining closed inequality strictly. These neighborhoods give a finite cover of the bounding box; a sufficiently fine uniform subdivision either proves the signs or proves exclusion. The same argument applies to (2) and immersion. Equality at a required margin is not covered by this finite-termination assertion.

The initial diameter must belong to this same \(X_0\). Its control hull gives one valid upper bound. A sharper one follows by subdividing the two complete initial material images and enclosing \(|X_0(p)-X_0(q)|^2\) for every pair of cells. The maximum of these outward bounds converges to \(D^2\) by uniform continuity. A true initial chord gives a separate lower bound. If the actual minimum reach is strictly greater than \(D/10\), sufficiently fine diameter bounds allow a rational choice
\[
 D\le \overline D<10r<10\inf_t\operatorname{reach}(X_t(S^2)).
\]
The finite tests can then certify \(r\), which is stronger than the requested \(D/10\). A failed test at \(\overline D/10\) alone does not exclude the target radius based on the true \(D\). Diameter-bound refinement changes a certificate, not a physical surface.

Material and unlabelled image amplitude remain separate tests. For example, if a directed chord on a true later image is at least
\((1+2a)\overline D\), the two-endpoint argument gives both
\(\delta_{\rm mat}\ge a\overline D\) and \(\delta_E\ge a\overline D\), under the full \(O(3)\) registration. Alternatively one may use the registered two-handed material certificate and an independent [whole-image partner graph](R938-a-distance-graph-of-unlabelled-landmarks-on-two-complete-physical-images.md). Neither an endpoint amplitude certificate nor a finite list of contact samples replaces (2), (4) and (5).

## Exact spatial and temporal refinement while fixing the metric

A positive spatial split \(\phi_i=\sum_a\phi_i\psi_a\), \(\sum_a\psi_a=1\), with every child copying every current \(P_{ij}\), preserves the entire position (1), all its material derivatives and every time value exactly. It is the existing spatial refinement applied to all temporal controls together.

For time degree elevation, elevate the homogeneous Bernstein numerator controls \(w_jP_{ij}\) and the denominator controls \(w_j\) by the same identity. At degree \(n+1\), for \(1\le j\le n\), set
\[
 \widetilde w_j={j\over n+1}w_{j-1}
              +\left(1-{j\over n+1}\right)w_j,\quad
 \widetilde P_{ij}=
 \frac{\frac{j}{n+1}w_{j-1}P_{i,j-1}
       +(1-\frac{j}{n+1})w_jP_{ij}}{\widetilde w_j}.
\]
Keep the two endpoint homogeneous controls. Positivity of the weights persists, \(q\) is unchanged, and the whole rational path is identical. Thus a spatial split or time elevation alone is not an accepted physical update and incurs no new physical gain.

After either enlargement, keep all initial-time controls at their copied values. New noninitial controls may move independently. The initial position and its first form then remain exactly \(X_0,g_0\); time-dependent new fields cannot silently redefine the target. The denominator can remain the same positive \(q\) throughout. If later terminal controls move, their two amplitude certificates must be renewed for those actual controls, or transferred using a proved complete position bound. If they are unchanged, degree elevation does not invalidate an earlier bound for the identical end.

There is no density obstruction at the level of position fields. To see the precise scope, let \(Y_t\) be any family continuous in \(C^2(S^2)\), with \(Y_0=X_0\). Fix one strictly positive parent weight \(\phi_i\). The target displacement \(Y_t-X_t^{\rm parent}\), where \(X_t^{\rm parent}\) is the entire current path whose controls are copied, multiplied by \(q(t)/\phi_i(p)\), is again continuous as a \(C^2\)-valued function of time and vanishes initially. Bernstein approximation in this Banach space approximates it uniformly, with initial coefficient zero. For the finitely many coefficient fields, use the positive rational spherical \(C^2\) approximation from the endpoint proof, with one common spatial partition. Splitting \(\phi_i\) by that partition and elevating the temporal numerator realizes these approximations as changes to actual child position controls while preserving \(X_0\) exactly. This proves density in the stated position topology. It does not prove that any such \(Y_t\) is isometric, that a nonlinear solve converges to it, or that the required macroscopic and reach margins exist for the selected \(g_0\).

Consequently a useful refinement experiment must save the same exact initial field, target, time range and parent state; change genuine noninitial controls; and measure decreasing full-domain Gram error with the corresponding reach and amplitude checks. A new basis alone, a changed reference, an undecided box budget, or a low finite-grid residual is not the required refinement to a single exact solution.
