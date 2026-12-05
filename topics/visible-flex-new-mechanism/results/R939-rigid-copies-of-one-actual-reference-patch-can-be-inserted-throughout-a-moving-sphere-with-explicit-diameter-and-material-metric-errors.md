# Rigid copies of an actual reference patch throughout a moving material sphere

Let \(Y_t:M\to\mathbb R^3\) be a continuous family of \(C^2\) immersions, continuous in the spatial \(C^2\) topology, for \(t\in[0,1]\). Let \(X_*:M\to\mathbb R^3\) be one fixed reference immersion with metric \(G\). Let \(\Phi_t:M\to M\) be a continuous family of \(C^2\) material coordinate diffeomorphisms. The desired tensor in the input coordinates is \(g_t=\Phi_t^*G\), and it is induced literally by the known coordinate map \(Z_t=X_*\circ\Phi_t\). All comparisons below take place with that single \(G\). The construction gives an exact patch and quantitative endpoint protection. The geometric and metric conditions for the remaining transition are separate.

Choose a material point \(q_c\), a spatial cutoff \(0\leq\chi\leq1\) supported in a coordinate disk and identically one near \(q_c\), and a continuous family of proper rotations \(R_t\). Fix positive continuous thresholds \(0<d_1(t)<d_2(t)\). Define
\[
 A_t(q)=R_t[Z_t(q)-Z_t(q_c)]+Y_t(q_c),\qquad D_t=A_t-Y_t.
\]
Let \(\eta_t(v)\) be a \(C^2\) function of \(v\), between zero and one, equal to one through \(d_1(t)^2\) and zero from \(d_2(t)^2\) onwards. A quintic transition with zero first and second endpoint derivatives suffices. Put
\[
 a_t(q)=\chi(q)\eta_t(|D_t(q)|^2),\qquad
 \widehat Y_t(q)=Y_t(q)+a_t(q)D_t(q).
\]

**Proposition.** There is one open material neighborhood of \(q_c\), independent of time, on which \(\widehat Y_t=A_t\) and \(d\widehat Y_t^T d\widehat Y_t=g_t\) at every time. On the remaining surface the new images move by at most \(d_2(t)\) from the corresponding old material points. All regions disjoint from the support retain their original maps. For disjoint supported disks the construction may be carried out on any finite number of patches, with the largest of their displacement bounds at each time.

Indeed, \(D_t(q_c)=0\) for all \(t\), and uniform continuity on the compact time interval gives one open disk on which \(|D_t|<\min_t d_1(t)\) and \(\chi=1\). Rigid motions preserve the complete first fundamental form there. The two principal curvatures agree there with those of the fixed physical reference at the corresponding material labels, up to a simultaneous change of normal orientation. Both ordered normal-ball tests for pairs within this core likewise transfer under the same rigid motion, at any radius for which they hold on the reference patch. In the remainder the displacement is \(a_tD_t\) and its support has \(|D_t|\leq d_2(t)\). At an anchor time at which \(Y_{t_*}=Z_{t_*}\) and \(R_{t_*}=I\), the entire surface retains the original anchor. An everywhere positive metric lower bound on the sleeves gives immersion. Injectivity and the requested normal tube require additional geometric estimates.

## Exact tensor and both spatial derivatives in the sleeve

Fix a time and local coordinates, write \(P=dY, Q=R\,dZ, E=(1-a)P+aQ\), and regard \(b=da\) as a column. Then
\[
\begin{split}
(d\widehat Y)^T d\widehat Y-g_t={}&(1-a)(P^TP-g_t)-a(1-a)(P-Q)^T(P-Q)\\
  &+E^T D b^T+bD^TE+|D|^2bb^T .
\end{split}
\]
This follows by expanding \(d\widehat Y=E+Db^T\) and using \(Q^TQ=g_t\). The last terms quantify the change due to the spatial variation of the cutoff. The second spatial derivatives used for curvature and ordered ball tests are
\[
 \widehat Y_{ij}=(1-a)Y_{ij}+a A_{ij}
     +a_i(A_j-Y_j)+a_j(A_i-Y_i)+a_{ij}D.
\]
Every term is evaluated from the original two immersions and the two spatial derivatives of the material map. In particular \(Z_{ij}=X_{*,kl}\Phi_i^k\Phi_j^l+X_{*,k}\Phi_{ij}^k\). Summing disjoint patch corrections leaves these formulas valid on every affected disk. Taking a fraction of the correction replaces \(a\) everywhere by that same fraction times \(a\); a partial correction generally retains nonzero central strain.

The rotations need no global time regularity theorem for an optimal rigid fit. For instance, choose proper rotations at finitely many time nodes, include \(R_{t_*}=I\) at the anchor, and on each interval use \(R_i\exp(p(x)\log(R_i^TR_{i+1}))\) with \(p(x)=10x^3-15x^4+6x^5\). At relative angle \(\pi\) choose either fixed axis for that interval. Both time derivatives of the interpolated rotation vanish at each node, so these pieces define a \(C^2\) rotation path. The centre in the formula for \(A\) is always the true material centre at the current time.

## Endpoint applications

If the old diameter bounds are \(D_0\leq U_0\) and \(D_1\geq L_1\), the new bounds are \(D_0\leq U_0+2d_2(0)\) and \(D_1\geq L_1-2d_2(1)\). Hence the distance between the two *unmarked* images modulo all Euclidean isometries is at least
\[
 (L_1-U_0)/2-d_2(0)-d_2(1)
\]
when this expression is positive. Every material witness on untouched patches keeps its displacement estimate in the common coordinates. In particular a two-pole chord witness is unchanged if both pole neighborhoods are disjoint from the modifications and the material maps fix the poles.

For the specific eight-layout family of [47512115727](../notes/2026-12-05-47512115727-two-finite-physical-and-material-updates-reduce-the-fixed-spindle-metric-error-and-an-eighth-layout-exposes-a-curvature-peak.md), taking \(d_2(0)=.0025\), \(d_2(1)=.05\) gives \(D_0<7.156795023\), unmarked-image displacement \(>.468791441\), and the same two-pole material lower bound \(2.288903162\) whenever the supports avoid the two true poles. These endpoint implications have no normal-tube hypothesis. They do not clear the eighth measured focal peak or the error outside the inserted patches.

## A congruent reference patch need not be a permanent constraint

On a real-analytic reference coordinate disk one can also insert a genuinely varying second fundamental form at the same complete metric. Choose a point and analytic coordinates \((s,u)\) with \(A_*=II_{uu}\ne0\) on a small segment of \(s=0\). Let \(B_*=II_{su}\) there. On that segment prescribe \(A_t=(1+\alpha(t))A_*\) and \(B_t=B_*\), with a small analytic time amplitude satisfying \(\alpha(t_*)=0\). Put \(C=II_{ss}=(K\det G+B_t^2)/A_t\) by Gauss' equation. The two Codazzi equations solve for \(\partial_s A\) and \(\partial_s B\), with right sides analytic in the coordinates, \(A,B\) and their first \(u\) derivatives, as long as \(A\ne0\). The analytic Cauchy theorem, applied with time as an analytic parameter and then restricted by compactness, gives a common open rectangle of actual solutions for all times. The Gauss and Weingarten frame equations on this simply connected rectangle recover an immersion \(X_{*,t}\) with the prescribed two forms. Choose its initial position and oriented frame to match the reference at the chosen point. At the anchor time uniqueness gives the reference patch. When \(\alpha(t)\ne0\) the new second fundamental form at the marked point differs from the original one, so the two registered maps cannot differ by a rigid motion. A continuous reversal of normal is excluded by the chosen frame.

In the construction above one may now use \(Z_t=X_{*,t}\circ\Phi_t\) on the support, provided all these transported labels remain inside the common rectangle. Choose the support around an interior label with that property. The same proof gives one exact, generally noncongruent, open patch and the same endpoint bounds. Curvature and normal-ball bounds of the original reference do not transfer by congruence in this variant. Uniform bounds on a smaller patch follow instead by continuity whenever the reference has strict local curvature and graph margins and the Cauchy data are sufficiently close. This existence statement does not provide a numerical patch width for the current spherical movie. For a rigidly copied patch in a finite update, future changes may release the whole patch to avoid introducing a permanent noncharacteristic congruence constraint.
