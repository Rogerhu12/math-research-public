# A common sphere metric on the entire saddle belt and two positively curved pole caps

Take the [two complete saddle shoulders](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md) only through $W=.85$, so the upper and lower outer edges are at material distance $1.93$ from the waist. Keep the entire central cylinder. The new upper and lower caps are spherical pieces of radius $2$, half-angle $.55$, and extreme heights $\pm4.394$. At $r=.944$, the three genuine spatial pieces satisfy the two oriented opposite-center inequalities and all four point-to-center inequalities across different pieces. Their actual shared rotational target extends smoothly enough through both poles. The two intervening open annuli must still be realized in space.

## The world sign and horizontal support of the actual saddle normals

Use the inward oriented normal $N$ from the full Cauchy development. On the upper shoulder the scalar $N_y$ is nonnegative. In fact
$$
(N_y)'=|n|V_y-mE_y,\qquad |n|\ge d^2 r_c,\qquad V_y\ge\cos\Theta,\qquad
|E_y|\le A_1\sup|N_y| .
$$
The last bound is integration of $E_v=mN$. Up to $W=1.10$ the [directed characteristic and normal-turn enclosure](../scripts/r940_certify_the_complete_long_rotational_saddle_annulus_by_its_convex_section_and_true_normal_turn.py) gives $\Theta<.707458$, $A_1<.045667$, so $\sup |N_y|\le \sin(\Theta+A_1)<.686$. On the initial ramp $A_1/d=v/2$, and subsequently $A_1/d=v-.215\le.885$. It follows that $(N_y)'\ge d^2[r_c\cos(.707458)-.885(.686)]>0$ for $v>0$. Write $\zeta=N_y$. Also $|N\cdot T_0|\le A_1$, where $T_0$ is the initial horizontal tangent. If $n_0$ is the original outward horizontal normal, then
$$
(-N)\cdot n_0\ge\sqrt{1-.045667^2-\zeta^2}.
$$
The choice of positive sign follows from $\Theta+A_1<\pi/2$. The waist encloses the centered disk of radius $r_c$: it is the outer parallel by $r_c$ of a centrally symmetric convex set. The horizontal component of the shoulder displacement along $n_0$ is nonnegative, as established in the belt proof. Accordingly the outward radius-$r$ center on this shoulder has horizontal support at least $r_c+r\sqrt{1-.045667^2-\zeta^2}$ and height at most $1.93-r\zeta$. On the full central cylinder use $\zeta=0$. The upper parts of the lower reflected shoulder have still more separation from the north cap in the estimates below.

## Six cross inequalities

Let $c=4.394-2=2.394$. In the north cap an interior center has horizontal radius at most $(2-r)\sin(.55)$ and height at least $c+(2-r)\cos(.55)$. Put
$$
a=r_c-(2-r)\sin(.55),\qquad b=c+(2-r)\cos(.55)-1.93.
$$
The squared separation from an outward saddle center is at least
$$
\left[a+r\sqrt{1-.045667^2-\zeta^2}\right]^2+(b+r\zeta)^2 .
$$
On $0\le\zeta\le.686$ this is concave, as seen by expanding its two cross terms. At zero its square root exceeds $1.918$, and at $.686$ it exceeds $2.28$. Both bounds exceed $2r=1.888$. In the reverse ordering the cap outward center has height at least $c+(2+r)\cos(.55)>4.90$, whereas the inward shoulder center has height at most $1.93+.686r<2.578$. For the opposite half of the belt the same bounds hold using its reflection, or just its greater vertical separation. Reflection proves both signed-center orders for the south cap. The cap's minimum bare height is $c+2\cos(.55)>4.099$, while every belt point satisfies $|y|\le1.93$. The bare cross separation exceeds $2.169>2r$, which implies the four remaining ordered point-to-center inequalities by the triangle inequality. Between the two caps the vertical bounds alone give all six. Each cap separately inherits the radius-$2$ sphere's two-sided ball tests. Its outward or inward ball image is the corresponding sphere with radius $2\pm r$. The entire belt self-tube was separately proved at the same $r$.

## A single target fixed all the way to two regular poles

Use positive meridian coordinate $\ell$, $L=7.08$ and $\sigma=2\pi/P$. Keep the actual hard $J$ through $b_0=1.93$, and use the actual north-cap target
$$
J_{\rm cap}(\ell)=2\sigma\sin((L-\ell)/2),\qquad b_1=L-1.10=5.98\le\ell\le L.
$$
On $[b_0,b_1]$ put the unique quintic Hermite polynomial matching $J,J',J''$ at the two endpoints and reflect the entire prescription across the waist. This polynomial is strictly positive. With $h=b_1-b_0$, its first three Bernstein coefficients are $J_0$, $J_0+hJ'_0/5$ and $J_0+2hJ'_0/5+h^2J''_0/20$, all positive. Its last three coefficients from the right are $J_1$, $J_1-hJ'_1/5$ and $J_1-2hJ'_1/5+h^2J''_1/20$. Since $J'_1=-\sigma\cos(.55)<0$, $J''_1=-J_1/4$, and $h^2/80<1$, these are also positive. Thus the common $d\ell^2+J^2ds^2$ is a specific $C^2$ sphere metric with regular rotational coordinates at both poles. All three spatial pieces realize exactly this metric in their indicated domains. The radius tests between pieces place no restrictions on the unknown two annuli beyond their end data. Their spatial realization, full intrinsic compatibility and the resulting diameter remain open.

## A nonrotational choice of actual data on both cap rims

The round caps above expose the quantitative ball margin. Their world Cauchy data have an extrinsic rotational symmetry. In the spatially analytic continuation class an exactly round end with angular normal curvature different from zero continues on its surface-of-revolution branch wherever that regular Cauchy solution exists. The same metric admits truly changed end data. Apply the [whole-hemisphere Weyl deformation restricted to the cap](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md) with real holomorphic mode $m=2$ on a sphere of radius $2$. Its north cap retains exactly the same round first form at every deformation parameter. At the rim, with $a=\tan(.55/2)$, the initial height velocity has second harmonic $-2a^2(1+2\cos(.55))\cos(2\theta)$. A tilted plane contributes only constant and first harmonics to this height at first order. Small nonzero choices therefore give an actual nonplanar rim with its true matched Cauchy data while preserving the prescribed $J_{\rm cap}$. Choose the reflected deformation for the south. The strong inequalities between different portions persist for a fixed sufficiently small nonzero amplitude by compactness and $C^2$ convergence. The local cap tube remains above $.944$: the normal injectivity margin and the strict curvature bound of the original small spherical disk persist away from the diagonal, and its strictly convex intrinsic boundary gives the short-geodesic test at nearby points. The caps can be used in a static-carrier target with their material angles shifted in the same clock as the rest of the surface. Their amplitude here changes the physical end Cauchy conditions; the finite-size panel and separated material labels remain the planned visible motion. An actual entire connecting immersion is still required.
