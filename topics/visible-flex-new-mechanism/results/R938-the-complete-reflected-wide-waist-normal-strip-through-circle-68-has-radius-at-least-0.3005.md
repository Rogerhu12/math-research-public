# An injective normal strip of radius \(601/2000\) on both complete wide shoulders through ring 68

Let \(X\) be the fixed [physical wide-waist position](R938-a-moving-frame-certificate-for-the-entire-signed-normal-strip-of-the-fixed-wide-waist.md) defined by `moment-time-1-physical_shape_moment.npz`, SHA-256 `6fd6b36e98672f8184b14464a9ddf545f121216c1fd7fdaf6c6e5171dd5311c3`. On each shoulder keep the entire material cylinder from its true cylindrical seam to native circle 68, \(t_*=.30131541102249393\). Include both reflected shoulders, both far rims and the vertical generalized cylinder between the shoulders.

**Theorem.** On this one combined compact annulus the map
\[
 (x,d)\longmapsto X(x)+dN(x)
\]
is one-to-one for every pair of material points and every pair of signed distances in the closed interval \([-601/2000,601/2000]\). The principal curvatures on the whole annulus satisfy \(|\kappa_i|<2000/601\). On the same original, unshifted upper position through this cut the independently certified relative metric error against \(dt^2+p(t)^2du^2\) is at most \(2.667713731486599\cdot10^{-7}\); reflection and the unchanged cylindrical waist use that same angular material coordinate. The two far boundary components are actual spatial rings. A subsequent cap must supply its own compatible position, metric and mixed normal comparison.

## Verification at radius \(3/10\)

Use \(Y=X+dN\) and the four signed quantities of [the annulus criterion](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md),
\[
 A=[Y_h,Y_{u,h}],\quad B=N_h\cdot Y_h,\quad
 C=[N_h,Y_{u,h}],\quad D=(Y_u\times Y_t)\cdot N .
\]
The orientation is outward, with \(t\) increasing through the combined waist from the lower toward the upper end. With this orientation the reflected shoulder has the same scalar tests. The central cylinder has the same horizontal positions, normals and azimuthal derivatives as its seam. Its signed Jacobian is the corresponding cylindrical Jacobian. The true waist projects with degree one. Positive \(B\) throughout preserves this degree at the far rims, including after offset.

The earlier [directed calculation](../notes/R938-directed-normal-strip-of-the-fixed-wide-waist-through-the-sixtieth-source-ring.md) bounded \(B>.1450,\ C>.0318,\ D>.003735\) for all source latitudes through 68, all material angles and every \(|d|\le .30\). The present calculation certified \(A>.01014350\) just on the upper far rim, for all those angles and signed distances. Upper and lower agree by reflection. The normal strip criterion requires \(B,D\) in the interior and \(A,C\) at the two endpoints, so these are precisely the required pieces. In particular two points on opposite sides of the belt and unequal signed distances are included in the comparison.

In the new [endpoint verifier](../scripts/r938_certify_only_the_far_normal_rim_of_the_original_wide_waist_at_ring_sixty_eight.py), the six material body fields were propagated to the one exact source cut. At that cut the two expressions for \(N_u\), by differentiating the normalized cross-product and by the Weingarten equation, were intersected. For \(P=X+d_1N,\ U=X_u+d_2N_u\) both the direct horizontal bracket and the identity
\[
 |N_h|^2[P_h,U_h]=(N_h\cdot P_h)[N_h,U_h]+[N_h,P_h]N_zU_z
\]
bound the same quantity. The equality uses \(N\cdot U=0\) and holds for unequal \(d_1,d_2\), as needed for the middle Bernstein coefficient of the quadratic \(A\) in \(d\). Twelve signed-distance subintervals and 512 directed angular boxes on the quarter circle suffice. Every one of the 512 boxes passed at the first level. The minimum lower bound was .010143503866016661, in zero-based angular box 69. The two true material mirrors supply the other quadrants. The program made zero interior normal-test evaluations and repeated zero PDE or metric solves.

## A quantitative extension beyond the computed distance

For this material \(p(0)=1\) and \(0\le p'\le21/100\). In the fixed input the cumulative inlet angle stays between zero and its specified peak below one, and its slope law uses \(p'=(21/100)((1-g)A_0+g\sin A_0)\) with \(0\le g\le1\). Therefore \(p\le 1+.21\cdot .302\) on this segment. The prior relative metric bound gives both \(D(0)\le p(1+10^{-6})<1.064\) and \(|X_u|\le p\sqrt{1+10^{-6}}<1.064\).

At a regular point \(D(d)=D(0)(1-d\kappa_1)(1-d\kappa_2)\), with the shape operator defined by \(-dN\). Positivity on the closed distance interval initially gives \(|\kappa_i|<10/3\). At the endpoint \(d=\pm .30\) which makes the \(i\)-th factor smallest, the other factor is at most two. Consequently
\[
 1-.30|\kappa_i|>\frac{.003735}{2(1.064)}
                    >\frac1{601},
 \qquad |\kappa_i|<\frac{2000}{601}.
\]
The last rational comparison follows already from \(3735\cdot601>2128000\). Thus \(D(d)>0\) on the enlarged closed interval. On the central waist cylinder the same conclusion follows also from its circular-curvature bound \(100/31\).

The true waist's central symmetry and half-perimeter \(\pi\) give \(2|\gamma(u)|\le\pi\). At the top of the belt \(X=(\gamma,.01)\), and the construction develops its position with \(|X_t|=1\). Hence \(|X|\le\sqrt{(\pi/2)^2+.01^2}+.302<1.9\), on both shoulders. For \(|d|\le.301\), the preceding bound on curvature gives \(|N_u|\le(10/3)|X_u|\) and hence
\[
 |\partial_d A|
 \le |X_u|+.301|N_u|+(|X|+.301)|N_u|
 <1.064\bigl(1+(.301+1.9+.301)10/3\bigr)<10 .
\]
Also \(|\partial_dB|=|N_h|^2\le1\) and \(|\partial_dC|\le|N_u|<3.55\). Enlarging each signed end by .0005 loses at most .005 in the required far-rim \(A\), .0005 in \(B\), and .001775 in the required \(C\). All remain strictly positive. The cylinder itself satisfies the same bounds by its vertical extension of the actual waist. The two-interior-test theorem now applies. Compactness and the strict continuous inequalities on the closed parameter box permit a small open extension in \(d\), so the stated endpoint fibers are also covered by its open-strip version. The compact surface piece has boundary; the assertion is about the entire perpendicular normal strip, including the boundary fibers.

## Reproducibility

The [outer-rim job 144157741874](https://github.com/Rogerhu12/math-research-public/actions/runs/47079026721/job/144157741874) used the [locked inputs and settings](../computations/certify-the-single-far-normal-rim-at-wide-waist-native-circle-68-20261203.json). Source Git blob `1551ee73e86c5fcb0a756129ba685ad25bdd0134`, source SHA-256 `0c9adfaa2dd545c597dbc0b296a5737332b4bc4cd7ae7e35de19960c950b0af8`, configuration SHA-256 `173262f419f1522ff7c91b282cdbc829de06e64c8d0216b451991099bf93351d`, trigger `383f4fc832d018a7f95551d9a2027e871a84e40a`. The previous full-strip job 144139271594 and its interval floors are identified in the linked note. This proof uses those floors on the original fixed position.

The [official retained artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47079026721/artifacts/15704892769) is 98038 bytes, ZIP SHA-256 `d7da619c7ba1b6ac891c354296775165cb1721ebe2a24f14af5013e07f874be5`. Its 702-byte summary has SHA-256 `4ddd0f6512cb66271ad0fdc79180f14260b79c70b760bf5337e21aef47075ede`. The 96798-byte `rim68-level-0.npz` contains the endpoint state, six errors and every angular floor, SHA-256 `1ed11b9f0c65bc0ce4f3c0e782e5a4132116d138f8c580531d161fb591ccd51b`. The external 38034184601 ns include the internal 37749491230 ns. The further radius increment in this theorem is algebraic.
