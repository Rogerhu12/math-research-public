# R438. Two strict refinements of the closed R437 torus with the original equatorial annulus

For the complete R395 metric, let \(\mathcal E(P)\) be the supremum of the normalized Gram operator error over all material points and all phases \(0\le h\le\pi/3\). Three actual closed \(C^2\) positions satisfy

\[
\begin{aligned}
.02412799557948 &<\mathcal E(6\mathrm{fd})<.027307094715032 \\
                &<.0344873306969046<\mathcal E(9\mathrm{bb})<.037371380762064\\
                &<.0390878373959701<\mathcal E(7688).
\end{aligned}
\]

The last field in the construction order, \(6\mathrm{fd}\), has its own complete geometry bounds

\[
\operatorname{reach}\ge .369,\quad
D\le 3.684351960730653,\quad
\operatorname{reach}/D>.10015329,\quad
\delta_{\rm mat}/D>.05170515,\quad \delta_E>0 .
\]

All three contain the same marked target and the same two-sided equatorial annulus from R433. The error on the annulus is below \(5.755678\cdot10^{-7}\). The separating lower bound .02412799557948 applies to the complete last torus. The global one-part-per-million requirement remains open.

## Actual fields and the fixed target

| Field | Physical position archive SHA-256 | Role |
| --- | --- | --- |
| 7688 | 76880b5a7c2b59d6688be554a21571e9175e69d041c2e128315f0289bddab499 | R437 torus |
| 9bb | 9bb5937cafd47e9f6de90b47517d97a92b783aa70fca7fd0fde1889b2409aea9 | Twenty accepted constrained physical steps from the R437 control |
| 6fd | 6fd9526efc6ececf25ac4ed7736716e52ba9a0aaf58decf331d4fe918ee637ad | Five further accepted steps using directions from the full Cartesian metric normal equations |

The three changed native charts occupy the lower inner wall, the flat chart and the lower outer wall up to the original binary cut \(v_0=1261007895663739/2251799813685248\). Their reflections give the corresponding upper charts. For each closed field the Cartesian angular coefficients through degree 165 are interpolated in the original chart coordinate by quintic Hermite polynomials. The three meridian jets at the outer cut are taken coefficient by coefficient from the R433 archive 47883f0db8a8f90b9e303420b9a5cfc98cab0d9d58f7a3acf0579a3b6df4f596. It uses the original terminal vertical acceleration correction \(-311/880453727150931968\). The inner reflection and the two flat-seam derivative conventions, including the factors \(25\sqrt2/4,625/8\), are those in R437. They preserve position, both first and all three second derivatives in the common seam coordinates. The material motion is the original bare \(R_h P(v,u-h)\) with the four prescribed material marks added at their original locations. [R437](R437-closed-complement-retaining-the-sub-ppm-equatorial-annulus.md)

The actual 9bb control archive has hash 613d37f63f5a0f258282b41adbe2098bf7892b5155dae020b45b6ffd3b1aa912, with coefficient hash 2a5d25959890f5a6b668888fe13bedbc6c2408a0b5e43caffff5a48cf7e4556a. The last 6fd control archive has hash e32bd9cb34e1dd90154086eb2d1c1c012e2c06a9e0aa76e266cc49721a7a5670 and coefficient hash df99bd227b061ca0231b6a1ffa9b82d343b191eac9f73a7300a2c097fd8c9d08. Rebuilding the finite positions from these controls and the retained opening reproduced their two whole-archive digests. [Physical continuation](../notes/2026-12-01-3f95-r437-next-fixed-metric-closed-refinement.md)

## Complete Gram comparisons

At each radial cell midpoint the directed computation evaluates \(E-e,F,G-g\) with the true fixed target. Interval bounds for their radial derivatives extend the differences over the cell before division by the target. For every fixed radius and every fixed unit material direction, the signed Rayleigh polynomial has angular degree at most 330. Its second derivative in angle is bounded by \(330^2\) times its supremum. Applying this at a maximizer and the nearest of \(n\) equally spaced angles gives the factor \(1-(330\pi/n)^2/2\) in the full-circle upper bound. On the four mark supports the quadratic \(db\otimes db\) cancels from the metric difference. The consumer bounds the remaining vertical cross terms, applies the marked target denominator and uses mark-free points for the lower bounds. Co-rotation and reflection extend the resulting bounds to all phases.

The 9bb check used 3072 angles and 589, 589, 592 closed radial cells on the three charts. Its full upper endpoint is .03737138076206369 and its true lower endpoint .0344873306969047. The receipt is d42c3d40c0534ccd5cf23f9c90dbd685abc314d3f5244bc731f4a28e65e1b821. The 7688 lower endpoint was already paid in R437.

The 6fd check used 2304 angles and four subdivisions per native span with additional true formula cuts. The producer split each of the three charts into four successive groups of the 98 original spans. All 12 bound receipts were collected. The verifier requires identical field, front and consumer hashes, strictly consecutive start/end indices, exact cell width on each group, and all three complete charts. Its 1182 radial cells have total width \(5764607523034235/2251799813685248\). Taking the maximum with the certified R433 upper bound gives .02730709471503148. One actual point exceeds .02412799557948257. The full receipt is e788bf927802171d6fa14091eff98cdb5f619c469069bb7a1bb1a1df50b04838. In particular the two consecutive strict separations exceed .00171645 and .00718023.

## The last physical field's complete normal tube

The first full-circle six-jet pass on 6fd used 1152 angular cells on each of 884 radial cells. Of these, 683 passed all tests. On the remaining 201, the normal offsets through .37, cylindrical radius and strict lower-half height condition had already passed. Nine needed only a separate diameter estimate. The other 192 needed a tighter curvature check at the chosen radius \(r=369/1000\).

Put \(m=(37/100)/r\). Scaling representative position derivatives by \(m\) in the curvature test gives exactly
\[
 (100/37)m^2 I\ \pm\ m II=m\bigl(I/r\ \pm\ II\bigr).
\]
Each of the 192 remaining cells was divided into three. The two signed Sylvester matrices were tested on all 1536 angular cells of every subcell using midpoint values and interval bounds for their radial and angular derivatives. All 576 tests passed, with minimum new margin .0005373834410831711 and zero remaining cells. Cells touching a mark had already passed the original bound or the size-only check. The degree-165 Hermite coefficients, so also the third derivatives used for the mean-value check, all come from 6fd. The full width ledger has the same exact mass as the Gram calculation. The initial receipt is 91e7a59a0d285e582c34b82f9cc30afac9aecaa0ec658270db412a8abecc3893 and its completed successor is b60a956642ed11d75e3a788e2f1e7d2c68226b227e1c132c05423a40147f28f4.

For \(R=69/80\), let \(W=p-R e_\rho\). Across the entire complement \(\rho>.42826693\), \(W\cdot n>.37513846\), and the certified offset transversality margin is above .00513846. The latter comes from either the elementary derivative comparison or the separate enclosure of \(W(p+sn)\cdot n\) across 64 consecutive normal-distance intervals, as in R437. It applies in particular to all \(|s|\le .369\). The innermost equator has \(\rho<.451678513<R\). The actual retained outer equator has \(\rho>1.334947789>R\) and its first harmonic gives winding number one around the vertical axis. The lower charts are below height zero except at the two equators, with \(Z_v>1.31591845\) on the retained outer annulus; the upper charts have the reflected sign. The horizontal ray beyond \(R\) can therefore meet only the outer equator. This gives degree one for the map to the torus of cylindrical-ray directions. The curvature and transversality bounds make the ray maps of all parallel surfaces local diffeomorphisms of the same degree. On a fixed ray their distance coordinate has positive derivative \(1/(n\cdot e_{\rm ray})\) in signed normal distance. Thus every level is embedded and the complete normal tube is injective. The actual-field degree receipt is ec7d952bed62bd3bae0361f4b93e033ea36aee0883168131e98410ef0686e4f8.

## Size, material displacement and distinct endpoint images

The true 6fd diameter consumer checks 75,648 corner positions, both vertical reflections, and 1875 cube directions. A bilinear cell interpolant has error at most \(h_v^2\sup|P_{vv}|/8+h_u^2\sup|P_{uu}|/8\). The combined local allowance is .0005857436240994664 and the node tolerance is below \(1.458\cdot 10^{-12}\). The directional covering factor and the \(10^{-7}\) upper bound on each vertical mark account for both ends of a diameter. This gives \(D\le3.684351960730653\), as recorded in ff1ca9b4ba2d813923d82520434ebdb7af1196a5ea24bb28f3424de132987782. It implies the stated reach ratio.

At the three original equatorial material labels the end-phase centered-radius difference exceeds .19049999961489. These positions belong to the identical retained R433 archive. For every Euclidean registration, including reflections, the maximum material mismatch is at least this difference. At the four cusp centers of 6fd the actual endpoint normals have \(|n_z|>.99916351\). The four different noninteger second-form regularity exponents therefore distinguish the same four marked materials geometrically. A chord between a pair of these centers changes by more than .02226012005. Congruent endpoints would preserve that chord. Compactness then gives positive unregistered image displacement. The cusp receipt is df5f2fe996cedb9ac91d638e97b311b78fc35cb61aa679825580f6adcf52fdd9.

## Three delivered physical meshes

| Phase | Bytes | SHA-256 |
| --- | ---: | --- |
| 0 | 3,746,657 | 0666c62539140ac15ac3b6b6827ece006aec7cab5addb169186fa9ce9e7c3683 |
| \(\pi/6\) | 3,738,884 | 618782cd65e9856f9ef4842f6da637be9cfd3e9ddd87868c784c47c3ddba8199 |
| \(\pi/3\) | 3,744,139 | cb00d635f1d787b95a30682176110c912dba0726d32b9730c431f5d7f6451333 |

The exporter evaluates the final position with the original cusp-support nodes and reads back every 17-digit ASCII vertex. Each mesh has 6120 vertices, 18,360 unoriented edges, two oppositely directed incident faces per edge, 12,240 triangular faces and Euler characteristic zero. The released package includes both new physical position archives, their actual generating controls, the common source and opening, the degree, cusp, diameter, complete Gram and normal-tube receipts, the three meshes, and per-file digests.
