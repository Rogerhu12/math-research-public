# A complete nonconvex static sphere with equal mirror meridians and a continuous normal-radius margin

The new closed sphere retains the [radius-300 circular seat](R940-a-single-rotational-metric-sphere-with-a-wide-moving-rigid-circular-seat-reduces-the-closed-isometry-problem-to-one-static-embedding.md) and both of the original saddle returns. Its nonconvex upper and lower caps make both distinguished mirror meridians equally long. The earlier weak meridian of length about $5.126$ is replaced by one of length about $7.0833$. The initial diameter is below $9.419$, its bare reach is at least $.944$, and its diameter-$2.08$, depth-$.055$ moving panel retains reach $.943$ by the [arbitrary-completion insertion theorem](R940-a-large-inward-moving-panel-preserves-the-normal-radius-of-any-thick-closed-carrier-with-the-prescribed-periodic-hard-cylinder.md). At clock $4.00$ the two original material stations alone give $\delta_{\rm mat}>2.90336$. Only the geometric conditions and this necessary meridian-matching equation have been solved on this complete object. Its global metric is not known to admit the required circle action.

## The two full physical profiles

Use the original arclength-$P$ planar curve $\Gamma$, with strong and weak halfwidths $A=4.14940505\ldots$, $b=1.01678017\ldots$. Preserve the old two-jet through the actual end of its saddle return at height $1.525$ and continue the straight cylinder to $y_0=1.526$ before the following regularization. Set
$$
r_c=.955,\quad \rho=.947,\quad R_-=r_c-\rho=.008,\quad R_+=r_c+\rho=1.902,\quad d=.48 .
$$
On the weak mirror section start vertically at radial coordinate $b$. Turn **outward** through angle $\theta$ on an arc of radius $r_c$, go straight for length $d$, and turn back inward through angle $\theta+\pi/2$ on another arc of radius $r_c$. Finish horizontally toward the pole. The center of the last circle, in (horizontal radius, height) coordinates, is $(v,y_c)$ with
$$
D=2r_c\sin\theta+d\cos\theta,\qquad y_c=y_0+D,\qquad
v=b+r_c-2r_c\cos\theta+d\sin\theta,\qquad H=y_c+r_c .
$$
On the strong mirror, go from $(A,y_0)$ to the same circular top with two inward circular arcs of radius $r_c$ and their common tangent segment. The initial turn is $\alpha=\arctan((A-r_c-v)/D)$ and the two turns sum to $\pi/2$. The unsmoothed excess of strong over weak length above the straight start is
$$
\sqrt{(A-r_c-v)^2+D^2}-2r_c\theta-d .
$$
The smooth physical construction below uses the inward parallels of both profiles. The weak inward parallel first turns on radius $R_+$; every convex turn uses $R_-$. Denote the resulting horizontal radii at height $y$ by $w(y)$ and $u(y)$ for the weak and strong profiles, respectively. Below $y_0$ they are constant. They coincide on a genuine open arc before the upper common circle reaches its flat top. Their complete explicit circle and tangent-line formulas are in the generator.

Regularize both full functions by convolution in $y$ with the same positive kernel proportional to $(1-z^2)^4_+$, rescaled to support $[-e,e]$, $e=2\cdot10^{-6}$. In an interior interval of the shared circular arc, taper both to their original common expression using the seventh-degree smooth step. Its endpoints are the fractions $.18$ and $.81$ between the strong tangency to that final circle and the exit of the support chart (halfway to its top **in height**). This taper has a fixed positive width exceeding $.0008$. In the alternative graph of height as a function of core horizontal radius, use the same convolution across the final circle–flat-disk junction and taper back between radii $v+.14R_-$ and $v+.30R_-$. The caps have ordinary flat pole charts. The first candidate applied an additional microscopic cutoff at every intermediate contact. This note and its continuum certificate use solely the full positive convolutions and the two common-terminal tapers specified here.

There is an exact choice $1.08495<\theta<1.08527$ equating the **full** two mirror lengths. The unsmoothed excess has opposite endpoint signs with absolute values greater than $.0004$. The changes to the difference of graph lengths before the common final arc are bounded by $e$ times the sum of the total variations of the two vertical slopes there, below $.000020$. This follows from the one-Lipschitz dependence of $\sqrt{1+z^2}$ on $z$, and the bound $\|f'(\cdot-h)-f'\|_1\le |h|\operatorname{TV}(f')$. It suffices to integrate to a common arc after the final strong tangency, with the shared tail canceling exactly. The total variations can be bounded by extending the strong and weak slopes constantly from a shared location where $-.95<f'<-.9$: before that point each turns through at most its initial positive slope $\tan\theta<1.90$ and then decreases. The retained saddle walls have physical axis-speed square $1+2j'(1-j')(\sqrt{1-a^2p'(j)^2}-1)$ for $a=1,300$. Their length difference is below $.00012$ since $p'(j)<.000055$, $|2j'(1-j')|\le4$ and the nonstraight interval has length below $.425$. Passing to the positive outer parallel adds the same total normal turn times $\rho$ to the two core meridian lengths. Continuity therefore supplies the exact zero inside this bracket. The numerical representative uses $\theta=1.0851078258934652$, $\alpha=.7234638059721289$, $v=1.5046488392597732$ and $H=4.394187998471607$. Its measured wall lengths to the new start are $1.52600000005$ and $1.52600440548$; after including both, the computed full length difference is zero to the reported precision.

## The entire three-dimensional surface

Let $n=(\cos\phi,\sin\phi)$, $T=(-\sin\phi,\cos\phi)$ in the horizontal plane, $a(\phi)$ the support of the actual original $\Gamma$, $a'=d a/d\phi$, and $R_\Gamma=a+a''$. On each quarter $b\le a\le A$. Indeed $R_\Gamma$ increases on the first quarter, so
$$
a'=-\sin\phi\int_\phi^{\pi/2}R_\Gamma(t)\sin t\,dt+
\cos\phi\int_0^\phi R_\Gamma(t)\cos t\,dt\le0.
$$
Set
$$
\eta=\frac{a-b}{A-b},\qquad h(y,\phi)=w(y)+(u(y)-w(y))\eta,\qquad
C_h=h n+h_\phi T,\quad C_y=y,\quad
N=\frac{(n,-h_y)}{\sqrt{1+h_y^2}} .
$$
Here $(n,-h_y)$ lists the horizontal vector followed by its vertical component. The physical cap is $C+\rho N$. This prescription uses every original material angle. In particular the generally large $h_{y\phi}$ in the angular transitions is included.

The strong horizontal radius is at least the weak one before the common final arc. Before the weak contact with that arc the strong profile decreases while the weak profile increases. At that contact the strong tangent line supports the common circle from outside. The strong tangent continues outside the circle until its own tangency, after which the two profiles coincide. Convolution preserves their order; the terminal taper applies to their common expression. We also have $u-w\le A-b$ and $w\ge b-\rho$. Thus $h>0$ and
$$
R_h=h+h_{\phi\phi}=w+(u-w)(R_\Gamma-b)/(A-b)\ge 1-\rho>0 .
$$
Each horizontal core section is a genuine smooth convex oval, with maximum radius at most $u(y)$. The whole solid is nonconvex in its vertical direction. On the shared final arc the cross sections are circles. Regularity of the surface across its two material charts follows from the shared analytic circle on their overlap and the final regular disk.

The strong initial generating circle bounds the core radius by $R_-+\sqrt{(A-r_c)^2+y_0^2}$, and its tangent segment lies between its endpoint bounds. On the terminal circle it is at most $R_-+\sqrt{v^2+y_c^2}$. Axial convolution moves graph points by at most $e$ times the maximum absolute slope before the circular-graph change, less than $.000005$; the last height graph contributes less than $.000005$. Including the outward parallel gives $D_0<9.419$. The narrow retained wall is already inside this radius by the original integrated drift estimate. The old extreme hard $x$ stations still give a horizontal width exceeding $8.29$. The $x$ width is below $8.31$, the $y$ width is between $8.78$ and $8.80$, and the $z$ width is below $5.0$. For the latter, $w\le v+R_-$ and one adds the outer parallel. Thus the hull has the three distinct widths and mirror planes of the finite-symmetry test. The indicated visible insert and material clock have both motion witnesses on this actual carrier geometry. Obtaining a true fixed metric on the free parts still demands an actual global isometric action on a suitable static realization.

## The continuous normal bound, including all intermediate angular directions

Put $G=\sqrt{1+h_y^2}$ and use the core's outward convention with convex principal signs positive. In the tangent frame formed by the horizontal unit tangent and the upward meridian orthogonal to it, the shape entries are
$$
k_1=\frac{1}{R_hG},\quad m=-\frac{h_{y\phi}}{R_hG^2},\quad
k_2=\frac{-h_{yy}+h_{y\phi}^2/R_h}{G^3}.
$$
For $a_*=1/(\rho+.944)$ a two-by-two Schur complement shows that both eigenvalues exceed $-a_*$ whenever
$$
h_{yy}<a_*G^3+\frac{a_*G h_{y\phi}^2}{1+a_* R_hG}.
$$
Checking only the vertical curvatures of the support graphs gives the wrong test. The mixed-derivative contribution in this inequality is material.

The directed kernel encloses $A,b$ and the full normal-angle transition of $\Gamma$ with $16{,}384$ monotone angle-integral cells. It treats the two exact circular pieces analytically and the complete smoothing bracket for $\theta$ as one interval. Up to height $y_0+.060$ the weak curvature numerator is below $a_*$ already, and the strong profile is concave as a horizontal radius. Through the rest of the weak initial circular arc, and the complete $e$-neighborhood of its last point, the strong profile is already its actual common tangent line. The positive convolution is enclosed by its original values, first and second derivatives on $[y-e,y+e]$; it preserves the affine strong function. An extension of the weak circular radius to the far end of this parameter box differs from its true tangent continuation by less than $.000001$, since the extension is shorter than $.0004$ and the second derivative there is below $7$. The actual factors $h_y,h_{yy},h_{y\phi},R_h$ then enter the Schur test using every angular material cell. The independent directed calculation closed $175{,}121$ positive leaves, with zero unresolved, maximum subdivision depth $22$ and strictly positive final margin exceeding $7.53\cdot10^{-8}$.

Beyond the weak concave arc both supports are concave; their positive convolutions preserve $h_{yy}\le0$. On the terminal taper both supports are the same concave circle. To check that the taper leaves it concave, use $|f''|<3000$, $|f'''|<5\cdot10^6$ on the $e$-enlargement of its fixed interval, and the bounds $|\chi'|<3000$, $|\chi''|<1.3\cdot10^7$. The extra product terms in the tapered second derivative have total absolute value below $1$, from $|\phi_e*f-f|\le e^2\sup|f''|/2$ and the corresponding inequality for $f'$. Both underlying second derivatives are at most $-1/R_-=-125$. The final height-graph taper meets the same estimates. Its flat-disk transition is an ordinary positive convolution of a concave horizontal graph. These pieces give the required core lower curvature bound on the entire cap.

For every physical normal offset of magnitude $|t|<.944$, the core-offset parameter $d=\rho+t$ belongs to $(0,\rho+.944)$. Hence the cap offsets are regular. Their horizontal support is strictly positive:
$$
(C+dN)_{\rm horizontal}\cdot n=h+d/G>0 .
$$
Whenever the normal has a horizontal component, the map to (horizontal bearing, world height) is therefore a local diffeomorphism. The retained wall satisfies the same condition independently about the fixed origin: the horizontal normal error from the original cylinder costs less than $.017$ in support, the original planar support is at least one, and the curvature norm there is below $1.032$. Every upper offset on the new cap stays above $y_0-e$. On its weak initial branch $h_y/\sqrt{1+h_y^2}$ is bounded by $(y-y_0+e)/R_+$ because the strong slope is nonpositive and the weak slope increases to its limiting tangent. Beyond that first branch the same bound follows from its limiting slope, which is nonincreasing thereafter. Since $d<R_+$ this proves the height claim. The old positive return offsets stay below $1.525$: if the remaining material distance to the end is $z$, then $j\le z$ and the bound $M_0j^4/12+.944 M_0 j^3/(3\cdot.9997)<.10z$ controls their outward axial displacement. There is an actual cylindrical open overlap between the two pieces.

Each connected lateral offset projects properly onto the circle of bearings times the open interval between its flat polar disks. It has degree one near the unchanged middle cylinder. Hence the entire layer is embedded. At its two limiting heights it completes by the two explicit circular disks. All its layers are strictly nested; locally their normal speed is one and compact parameter subintervals allow subdivision. This proves bare reach at least $.944$ without assuming a single three-dimensional star center. Applying the insertion theorem proves the scale inequality for every phase of the moving physical panel.

## Reproduction and next metric condition

The second source implements the fixed-width terminal taper and the full positive convolutions described above. Its archive contains $290{,}050$ true world vertices, $580{,}096$ oriented faces, the complete six-jet arrays, both regular pole charts and the fixed flat-band mask. Its three pricing meshes reached $6{,}144$ material angles and $3{,}237$ core heights. The smallest sampled principal curvature of the core was $-.52576235541833$ and the maximum sampled magnitude after the $.947$ parallel was $1.0535585839783$. These sampled values are separate from the rigorous all-direction reach bound. [Full world generator](../scripts/r940_construct_the_complete_nonconvex_static_racetrack_roof_from_two_equal_length_returning_meridians_and_a_horizontal_parallel_core.py) · [Run and complete corrected world archive](https://github.com/Rogerhu12/math-research-public/actions/runs/47823196877/artifacts/16060902245) · [Directed continuous certificate](../scripts/r940_certify_the_continuous_focal_margin_of_the_full_nonconvex_parallel_racetrack_cap_with_every_intermediate_support_direction.py) · [Directed result and positive leaf count](https://github.com/Rogerhu12/math-research-public/actions/runs/47824581336/artifacts/16062016714)

Equal pole distances are necessary, but the scalar Jacobi factor also has to agree at every corresponding arclength along the different mirror geodesics. The present support interpolation starts the strong and weak meridians with opposite turns while their transverse sections are convex, giving opposite Gaussian signs. A new global solution may change those transverse second derivatives, its meridians and its soft horizontal sections. The proof of normal reach for this initial embedding imposes no convex-section constraint on that subsequent search.
