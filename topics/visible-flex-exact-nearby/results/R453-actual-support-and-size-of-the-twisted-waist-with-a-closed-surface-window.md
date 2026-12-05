# R453. Actual support and size of the twisted waist, with a closed-surface geometric window

The nonplanar waist and its two-sided flat collar constructed in [R448](R448-a-genuine-nonplanar-twisted-waist-and-full-spectrum-terminal-elimination.md) satisfy the following additional **actual** bounds, about their own center \(O=(0,0,h)\):
\[
 -N\cdot(F-O)>.8967,\qquad |F-O|<2.811.
\]
Here \(N=U\times V\) is the inward convention of R448, \(w=12/5\), and \(|s|\le.03w=.072\). No new Gauss equation, shooting condition, or continuation is assumed in these two estimates. The inequalities concern the complete collar.

The last section records how the already proved R342 support lemma would convert a complete closed immersion in a wider geometric window into every required global inequality. Its missing hypothesis is the actual complete immersion; the present result does not provide that immersion or its flat polar patches.

## 1. A bound for a convex fourfold parallel

Let \(p(\theta)\) be the horizontal projection of an embedded material parallel with \(F_\theta=wV\), and suppose the projected parallel is strictly convex, centered at the origin, and invariant under rotation through \(\pi/2\). Write
\[
 a=U_z>0,\quad q=V_z,\quad n=N_z,\quad d=\sqrt{1-q^2}.
\]
Let \(t\) be the horizontal unit tangent and \(\nu\) its inward horizontal unit normal. Orthogonality of the Darboux frame gives
\[
 N_h=\frac{a}{d}\nu-\frac{nq}{d}t,\qquad
 a^2+q^2+n^2=1.                                      \tag{1}
\]

At a point \(p=\rho e_\rho\), the four rotated copies \(p,R_{\pi/2}p,-p,-R_{\pi/2}p\) all lie inside the projected convex domain. Applying its supporting line at \(p\) to these four points shows
\[
 -\nu\cdot e_\rho\ge1/\sqrt2,\qquad
 |t\cdot e_\rho|\le-\nu\cdot e_\rho.
\]
Since \(|nq|\le(1-a^2)/2\), any constant \(a_0\le a\) with
\(a_0-(1-a_0^2)/2>0\) yields
\[
 -N\cdot e_\rho\ge
 \frac{a_0-(1-a_0^2)/2}{\sqrt2}.                       \tag{2}
\]
The division by \(d\le1\) can only improve this positive lower bound.

Let \(P\) and \(R\) be the perimeter and maximum radius of the projected domain. Its containment in the radius-\(R\) disk gives \(P\le2\pi R\). The convex hull of the four rotations of a point of maximum radius is a square with inradius \(R/\sqrt2\). Therefore every boundary radius obeys
\[
 \rho\ge R/\sqrt2\ge P/(2\pi\sqrt2).
\]
Also \(d\ge a\ge a_0\), so \(P=\int_0^{2\pi}wd\,d\theta\ge2\pi w a_0\). Combining these estimates with (2) proves the useful horizontal support inequality
\[
 -N_h\cdot p\ge
 \frac{w a_0}{2}\left(a_0-\frac{1-a_0^2}{2}\right).     \tag{3}
\]
All statements use the whole projected curve. No sampled polar radius or sampled normal direction is substituted.

For an upper size bound, monotonicity of planar convex perimeter and the same inscribed square give \(P\ge4\sqrt2 R\). Thus
\[
 R\le \frac{P}{4\sqrt2}\le\frac{\pi w}{2\sqrt2}.        \tag{4}
\]

## 2. Apply the bound to the genuine R448 waist

At the actual waist,
\[
 c=\cos4\theta,\quad
 U_z=\sqrt{.99}+\gamma c^2,\quad
 V_z=-.1\sin4\theta,\quad
 N_z=-cD,
\]
where \(-.085<\gamma<-.06\) is the true angular-period root and \(D>0\). Its height is
\[
 z-h=\frac{w}{40}c.
\]
The R448 angular development proves that the horizontal curve is strictly convex and has the required fourfold symmetry. Since \(U_z>.909\), (3) gives
\[
 -N_h\cdot p>
 \frac{2.4(.909)}2
 \left(.909-\frac{1-.909^2}{2}\right)
 =.8967908574.
\]
The remaining vertical term has a favorable sign:
\[
 -N_z(z-h)=\frac{w}{40}D c^2\ge0.
\]
Consequently the full centered support on the waist exceeds .8967908574.

On the actual flat collar, use the exact ruling description
\[
 F(s,\theta)=\Gamma(\alpha)+s\{U(\alpha)-v(\alpha)V(\alpha)\},
 \qquad
 \theta=\alpha-\frac{s}{w}v(\alpha),\quad
 v=P/Q.
\]
The normal is the same \(N(\alpha)\) along each ruling, and the ruling vector is perpendicular to it. Hence the centered support is **constant on each ruling**. The same strict .8967 lower bound holds on the entire two-sided collar, including its actual nonsymmetric spatial points.

For its size, (4), \(\pi<22/7\), and \(\sqrt2>1.4142\) imply \(R<2.667\). The height deviation on the waist is at most .06, so
\[
 |\Gamma-O|<\sqrt{2.667^2+.06^2}<2.668.
\]
R448 gives \(|v|\le1.7\); hence
\[
 |s(U-vV)|\le.072\sqrt{1+1.7^2}<.142056.
\]
The complete collar lies in the open ball \(B(O,2.811)\). These are rational comparison estimates on the already exact R448 geometry.

## 3. A sufficient complete geometric window

Here is a direct reuse of [R342, Sections 2--5](R342-a-wide-static-geometric-target-with-a-free-rotational-metric.md), with constants adapted to the new branches. It introduces no claim that a closed solution has been found.

Suppose an actual \(C^2\) immersion \(X:S^2\to\mathbb R^3\) and a smooth material circle action \(P_\alpha\) have all of the following properties.

1. The actual metric \(g_0=X^*e\) is positive, \(C^2\), and invariant under every \(P_\alpha\).
2. On two invariant polar disks, of positive but otherwise arbitrary radius, \(X(q)=(q,Z_-)\) and \(X(q)=(q,Z_+)\), and \(P_\alpha\) is the usual rotation of \(q\). Their height separation exceeds 4.
3. About one point \(O\) on the spatial rotation axis, with a continuous outward normal \(n\),
   \[
   (X-O)\cdot n>.175,\qquad |\kappa_i|<5.553 .
   \]
4. Its complete-image diameter is at most \(5.74\), and its complete, unregistered image distance satisfies
   \[
   d_H\bigl(X(S^2),R_{\pi/4}X(S^2)\bigr)>.2874.
   \]

Then there is a fixed positive \(C^2\) metric \(g\) and a \(C^2\)-continuous exact isometric family \(F_t:(S^2,g)\to\mathbb R^3\) satisfying all requirements of the topic, including
\[
 D\le5.7402,\quad
 \delta_{\rm hold}>.2872,\quad
 \operatorname{reach}F_t(S^2)\ge4/23,\quad
 \operatorname{diam}F_0(H)>4,\quad
 \delta_E>0 .
\]

For precision, choose four disjoint fixed graph bumps in the flat disks as in R342: three noncollinear centers on the upper disk and one on the lower disk. Their curvature parameters are
\[
 k_1=5.6,\quad k_2=5.65,\quad k_3=5.7,\quad k_4=5.75.
\]
Use a common height \(0<\varepsilon<10^{-4}\), radii \(r_j^2=8\varepsilon/k_j\), and profiles
\[
 b_j(q)=\varepsilon(1-|q-p_j|^2/r_j^2)_+^4.
\]
Choose \(\varepsilon\) small enough that their supports are disjoint and the altered centered support stays above .174. This is possible because each unaltered support is strictly above .175 and the four elementary graph slopes tend to zero with \(\varepsilon\). Put opposite vertical signs on the two polar disks, and define
\[
 F_t=R_{\pi t/4}\,X\circ P_{-\pi t/4}
          +\sum_j\eta_j b_j e_z,\qquad
 g=g_0+\sum_j db_j\otimes db_j .
\]
The rotations cancel identically on each flat disk. Thus the bumps and a pair of disjoint closed flat disks avoiding them are fixed pointwise. Those two closed disks form \(H\); they have nonempty interior and vertical separation greater than 4. The metric equality \(F_t^*e=g\) is exact everywhere, with \(C^2\) continuity in \(t\), exactly as in R342.

The R342 support-and-normal-layer lemma applies at every time. It proves actual embeddings and the global nearest-point bound
\[
 \operatorname{reach}F_t(S^2)\ge
 \min\{.174,1/5.75\}=4/23.
\]
The pointwise bump change is below \(10^{-4}\), so the complete Hausdorff and diameter perturbation inequalities give the displayed values of \(D\) and \(\delta_{\rm hold}\). The required margins are
\[
 .05(5.7402)=.28701<.2872,\qquad
 .03(5.7402)=.172206<4/23,\qquad
 .2(5.7402)=1.14804<4.
\]

The background Gaussian curvature is below \(5.553^2\). Each marker has exactly one positive local curvature maximum, equal to its own distinct \(k_j^2>5.553^2\), by the explicit R342 bump formula. Any congruence, including a reflection, must fix these four individually distinguished spatial points. They are noncoplanar, so the congruence is the identity. The positive endpoint image distance excludes that identity. Compactness of the orthogonal group and boundedness of translations in any minimizing sequence then imply \(\delta_E>0\).

## 4. Exact scope of the remaining construction

The actual R448 waist already satisfies the support and radius requirements with substantial margins, and its curvature is below 2.35. Section 3 still requires a **single complete rotational-metric immersion**, a complete-image witness, and two actual flat polar patches. Neither a collection of compatible local bands nor a small discrepancy at a joining circle supplies this object. [R435](R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md) already supplies one rotational metric on a material disk and an exactly horizontal open polar disk in its actual realization. Those single-end properties are paid. What is still missing is their incorporation into one complete closed rotational metric with the second flat polar patch; a successful exact reflected assembly would provide that second patch. The nonlinear bridge and every remaining seam must actually be solved.
