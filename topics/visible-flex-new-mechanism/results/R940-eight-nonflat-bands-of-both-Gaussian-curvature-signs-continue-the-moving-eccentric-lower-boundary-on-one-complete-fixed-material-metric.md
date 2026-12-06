# Eight nonflat bands continue the moving eccentric lower rim through both curvature signs on one fixed metric

This changes the **actual initial lower material**, starting from the [eight flat tongues](R940-eight-independently-bent-planar-tongues-at-the-thin-eccentric-aperture-have-one-exact-metric-and-a-complete-two-sided-lower-tube.md). Each tongue is already bent at time zero and its positive bay edge has additional material inside the previous hole. The eight extensions have genuine regions of positive and negative Gaussian curvature at every time. The whole modified lower piece has one exactly fixed metric. The closing bridge to the upper disk remains free.

The local deformation is the classical molding-surface construction. The preceding [R1199 construction, equations (1)–(3)](../../visible-flex-larger-amplitude/results/R1199-two-exact-moulding-disks-and-a-closed-return-of-constant-transverse-speed-with-a-common-thick-tube.md) already uses curvature proportional to a parameter and transverse normal displacement inversely proportional to that same parameter. Here we apply it only after making room in eight nonconvex material bays. We supply their full material maps, new initial diameter and all signed normal orders. For the classical context, see W. Yang, *On the isometry of surfaces preserving the lines of curvature*, section 3. [Published paper](https://doi.org/10.1017/S0004972700028392)

## One common material metric and finite spatial motion

In a bay use horizontal axes \(e_x,e_y\) and vertical \(e_z\). Let \(C_a(x)\) be the already constructed plane arclength curve in the \(xz\) plane at control \(a\). Its frame satisfies \(T=C'_a,\ T'=a k(x)N,\ N'=-a k(x)T\) with the **same** \(k\) at every time. Each of the eight controls now independently takes values in \([.001,.002]\). Put \(h=2.5\,10^{-7}\), \(d=.004\), \(a_0=.001\), and
\[
 Q(y)=a_0 h\,S((y-.046)/d)\,S((.057-y)/d),\qquad
 v_a(y)=\sqrt{1-(Q'(y)/a)^2}.
\]
Here \(S\) is the same clamped quintic as on the actual tongue. Define \(P_a(y)=y+\int_{.046}^y(v_a(s)-1)\,ds\). Then the new spatial position is
\[
 Y_a(x,y)=C_a(x)+P_a(y)e_y+\frac{Q(y)}a N_a(x).
\]
It agrees with the old developing cylinder for \(y\le.046\) and, beyond \(y=.057\), with a translated copy of that cylinder. Differentiation gives \(Y_x=(1-kQ)T,\ Y_y=v_a e_y+(Q'/a)N\), so
\[
 g=(1-k(x)Q(y))^2\,dx^2+dy^2,\qquad K=\frac{k Q''}{1-kQ}.
\]
Relative to \(v_aN-(Q'/a)e_y\) the two true principal curvatures are \(av_a k/(1-kQ)\) and \(Q''/(av_a)\). At \(x=1.013\) the true \(k=1.875/.004\). The two spatially included points \(y=.047,.049\) have opposite \(Q''\) with magnitude \(a_0 h(45/8)/d^2\). Hence \(|K|>.041\) at both points throughout the joint motion. The formula is used on an open region. Extending this one separated expression around an entire closed transverse loop would need \(P_a'=0\) somewhere on that loop, hence \(|Q'|=a\). Realizability for the smallest admissible \(a\) requires \(|Q'|\le a_0\); thus the same expression cannot close the transverse loop for \(a>a_0\).

## Actual boundary and labels

We retain fixed computational labels of the first lower ring, \(\sigma=r_m-\rho(u)\ge0\). At each of its eight mouths use the same \((x,y_0)\) as before. On the tongue put
\[
 x'=x,\qquad y=y_0+.045\,B((x-1.013)/.0011)\,S((y_0-.002)/.008),
\]
and use the identity elsewhere. Here \(B\) is the compact smooth bump used in the original nonconvex rim. The map \(y_0\mapsto y\) is strictly increasing and all eight patches are disjoint. For \(1.0119<x<1.0141\), the upper side of the old tongue at that \(x\) is the positive branch \(y_0=\rho(.04t)\sin(.04t)\), \(.3<t<.7\). Indeed \(x(t)=[1.020-.010B(t)]\cos(.04t)\) increases on that interval, crosses both endpoint abscissas, stays below the interval to the left, and exceeds it beyond \(t=.7\) up to the side of the bay. A direct derivative bound on \([.3,.7]\) is
\[
 x'(t)\ge .010(2\cdot.3)e^{-.49/.51}\cos(.028)-.04(1.020)\sin(.028)>0.
\]
Thus the selected strip of old material is connected to its tongue. Its upper edge is moved into the empty hole by the full vertical-in-the-material displacement shown above. Its new ordinate is below \(.074\); other parts of the old annulus at this abscissa and beyond the bay start above \(\sqrt{1.020^2-1.0141^2}>.10\). At \(x=1.013\) the new upper ordinate is greater than \(.045+1.010\sin(.012)>.057\), as used for the curvature measurements. The resulting smooth material shape is an annulus. The hole still contains the centred material disk of radius 1.010. Outside the indicated sectors the original labels, static exterior and the old macro-displacement witnesses are retained.

The free boundary in all exported fields is still the row \(\sigma=0\). The material coordinate \(u\) on the new edge is the inherited parameter before the time-independent map above. A single-valued radial graph of the final boundary bearings is unnecessary. The true derivatives \(Y,Y_\sigma,Y_u,Y_{\sigma\sigma},Y_{\sigma u},Y_{uu}\) include the full first and second derivatives of that material map.

## Full rolling bound

Work in the actual horizontal coordinates \((X,Y)\). A filled top graph for the old eight tongues has height at most .00004, gradient below .0043 and Hessian norm below 1.4. On a new bump use the horizontal equations
\[
 X=f(x)+(Q/a)\sin\theta(x),\qquad Y=P_a(y).
\]
Their triangular diagonal derivatives are \((1-kQ)\cos\theta\) and \(v_a\), both positive. Write the new graph as \(G_0(X)+D(X,Y)\) before adding the old transverse cutoffs, where \(G_0\) is the old one-dimensional height curve. Wherever \(D\ne0\), \(.045<Y<.057\). In the original actual tongue below this range, the formula agrees with its entire cylindrical extension. In this new occupied range we use the full \(G_0\) as baseline, including where the *auxiliary* old transverse cutoff may differ from 1. To enforce that agreement in the filled graph, the baseline cutoff must be identically 1 throughout the material occupied by the new wing. Its support can be narrowed only in the remaining hole; see the bounds below.

Choose the filled cylindrical baseline with the \(X\)-cutoff .8 to .95 as in the flat-tongue proof and a transverse cutoff equal to 1 through \(|Y|=.075\), vanishing by \(|Y|=.097\). This wider plateau contains the actual wing. No old material at larger bearing is touched, because \(1.015^2+.097^2<1.0197^2<1.020^2\). Put \(d_1=.002/[1-.002^2/2]\), \(g_0=.00004\), \(c_x=(15/8)/.15,\ c_y=(15/8)/.022\). The absolute \(XX,XY,YY\) Hessian entries of this baseline are bounded respectively by
\[
 ( .002(15/8)/.004)/(1-.002^2/2)^3+2c_x d_1+6g_0/.15^2,\quad
 (d_1+c_xg_0)c_y,\quad 6g_0/.022^2 .
\]
The greater diagonal bound plus the off-diagonal bound is below 1.22. This uses the new plateau throughout, including beyond the support of \(Q\).

For the additional \(D\) use a cutoff in \(X\) equal to one throughout the affected \(1.0119\le x\le1.0141\), tapering from \(X=1.0142\) to 1.0175 and also from zero at .8 to one at .95. The two transitions are disjoint. On the upper cutoff's support \(X^2+Y^2<1.0175^2+.057^2<1.0197^2\). The displacement in \(X\) on any affected point is below \(h(.002)\), so the plateau indeed contains the full moving patch.

For clarity the derivative bounds can be obtained without differentiating angular data or subtracting two numerically sampled surfaces. At fixed \(X\), the inverse \(x\) differs from its baseline value \(x_b\) by at most \(h(.002)/\cos(.002)\). The incremental graph value is bounded by \(h/\cos(.002)\), since the derivative of height at fixed \(X\) under a normal displacement is \(1/\cos\theta\). Writing \(s=Q'/a\), its two derivatives are
\[
 D_X=-\tan\theta(x)+\tan\theta(x_b),\qquad
 D_Y=\frac{s}{v_a\cos\theta(x)}.
\]
Thus \(\|D_X\|_\infty<5.1\,10^{-10}\), \(\|D_Y\|_\infty<.000118\). The perturbed \(XX\) derivative before subtracting the baseline is \(ak(x)/[(1-kQ)\cos^3\theta]\); for the baseline it is \(ak(x_b)/\cos^3\theta(x_b)\). Use \(|ak|\le.9375,\ |ak'|\le750\) and the inverse shift just bounded. The \(XY\) derivative has norm bounded by \(.9375\,|s|(.002)/(v_a(1-kQ)\cos^3\theta)\). Finally differentiating \(s/(v_a\cos\theta)\) in \(Y\) contributes at most \((6h/d^2)/(v_a^4\cos\theta)\) plus \(|s|(.002)|D_{XY}|/v_a\). Their absolute row sums are below .095 before multiplying by the cutoff. The source's exact rational majorants include both products from differentiating the cutoff twice. Combining with the widened baseline gives filled height below .000041, slope below .0063, Hessian norm below 1.61 and horizontal support radius below 1.0197. Hence all pairs on the filled graph satisfy both ordinary signed-ball tests.

For the remaining pairs with the actual old exterior, the displacements used in the preceding lower-body rolling proof still satisfy
\[
 d_0=\ell-1.0197-r\sup|\nabla G|>.018,\quad
 d_0^2>2r_s\eta+\eta^2,\quad d_0^2>2r\|G\|_\infty+r^2\sup|\nabla G|^2,
 \qquad \eta=\|G\|_\infty+r\sup|\nabla G|^2/2.
\]
Also \((\ell-1.0197)^2>\|G\|_\infty^2+2r\|G\|_\infty\). The displaced interior-ball proof on the true closed convex lower body therefore applies unchanged, including the bottom plane and both normal signs. The actual augmented lower material inherits the entire radius-.4997 ordinary normal tube. We do not transfer the old inward quarter or attach it together with these bands.

At the new initial time the bends are nonzero. For each added point and its inward \(r\)-ball, use the old flat-top interior ball at the *same horizontal centre*. This centre is within the old radius-\(\ell\) face, so horizontal shifts have no diameter cost. The vertical centre difference is bounded by
\[
 \eta_0=.000041+\frac r2\left(.002+\frac{15h}{8d}\right)^2 .
\]
The added points themselves are within this much of the original filled convex body. Thus the whole prescribed initial hard diameter, including its necessary interior balls, is bounded by \(4.99291043+2\eta_0<4.9930\). The original hard marked witnesses are untouched and exceed 1.49910153351. For every new physical material point, take as comparison the old plane aperture point at the planar material bearing *after* the fixed wing-coordinate map. The position cost is below .030041. The normal cost is bounded by \(.002+15h/(8d)\). These losses leave more than .0090 in each of the six upper/lower hard orders at every phase.

The source develops nine finite physical frames on the exact fixed lower metric, with arbitrary-time evaluation available. Coordinates in the archived native frame are \((\sigma,u)\). The explicit material coframe has rows \(((1-kQ)x_i,y_i)\), \(i=\sigma,u\); it can be inverted directly before computing the two Gram eigenvalues, avoiding the squared condition number of the elongated material wings. [Position, two jets and directed bounds](../scripts/r940_continue_the_eight_moving_lower_tongues_into_true_positive_and_negative_curvature_bands_on_one_common_metric.py) · [Frozen input](../computations/r940-eight-signed-curvature-normal-offset-strips-of-the-thin-receiving-lid-20261206.json)

## Stored finite physical fields and complete directed bounds

Actions run **47634689172**, job **146034993642**, used source `4fa4eb6833c10b7df29fdf6d8a258d13e40f8103` from commit `7d3de5b43aa364da64f606c7bd9f83684d75643e`. Its archive **15981935118** has **26,797,268 bytes** and SHA256 `d844c8b61b8fc17c51c5449dcbb109ce5d221b9dee6b826dec5470eee81ea69f`. The single first attempted run 47634196044 stopped at its first station. Building the two eigenvalues by first squaring the sheared material coframe lost accuracy there (apparent relative residual $4.40\,10^{-9}$). The successful read normalised the two actual spatial tangents by the unsquared known material coframe, and stored that coframe in every output.

Each of the nine rows contains **37,630** material points on the eight physical wings and their interfaces, for **338,670** actual evaluations. The ordered frames are `eight-signed-curvature-free-edges-and-interiors-00.npz` through `-08.npz`. Each stores the same native coordinates, all six true Cartesian jets, the normals, the reference metric, the material coframe, both principal curvatures, the Gaussian curvature and time. The initial reference comes from this new nonflat lower input. The finite sampled Gaussian-curvature range of every row was $[-.037641124,.041887179]$; the two directed points in the proof above include a negative value below $-.041$ and do not have to be grid points.

| time | largest sampled relative Gram error | sampled maximum absolute principal curvature | uncompressed-member SHA256 |
|---:|---:|---:|---|
| 0 | 7.92588e-13 | 0.468750000 | `97506f688e4f2c22431b795e656262e87335779a1fb9937efb1ffee76d78524c` |
| 0.125 | 7.89813e-13 | 0.560198588 | `d7dfc7e521e7bfc3a41d70813307f3bb609e12864ed292a807e47e18df0a2c5a` |
| 0.25 | 8.34888e-13 | 0.648132859 | `b33dd8a81947c7532e2f24999867448052d61ce46560aaa8529631670c209fd4` |
| 0.375 | 7.52398e-13 | 0.729173547 | `23d31baa53279a5359a1ebb0565185dd819483d5539d44e5d53fb01cf322f3a1` |
| 0.5 | 8.56870e-13 | 0.800206304 | `d63769223a385738b5ddb826ca6efddb85b05453f5c1ddeb4d4cc9f1a9fe7c05` |
| 0.625 | 8.09797e-13 | 0.858501381 | `762b9d066f22564f329a3ae7d7ae93d45415f116ac818019d86d2447f5e2fba3` |
| 0.75 | 8.16791e-13 | 0.901818531 | `ab4d50e725561d3d6a3a4a9a9a444f022b9534d1fe34906fc6958992a4553cce` |
| 0.875 | 1.13798e-12 | 0.928493100 | `7485539d48674a6232ea338328133f453097fa1582cebf536bc38a5b69ec3f7f` |
| 1 | 7.42739e-13 | 0.937500000 | `49fa0e60def5c22c95135db2969d5fdd5338e0d594bec5fb3fa0d61914b37459` |

The exact rational checks give $|K|\ge2109375/51200006$ at the two opposite-sign interior witnesses, initial hard diameter at most $818052246715877/163840000000000$, and six hard cross-order margins at least $57627913/6400000000$. The strict filled-graph Hessian bound is below 1.575901881. These directed estimates apply throughout the continuous time interval; the numerical table provides the actual fields and their precision. For reproducible continuation call `ReceivingBands(config).field(t,sigma,u,include_material_frame=True)` using the saved script and its tab dependency. The material domain and this fixed lower metric cover the complete lower receiving piece. A full middle connection to the moving upper saddle disk remains open.
