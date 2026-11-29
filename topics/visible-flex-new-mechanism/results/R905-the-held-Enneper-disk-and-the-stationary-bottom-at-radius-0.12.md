# R905. The held Enneper disk and the stationary bottom exclude the fixed test radius in R893, R895 and R902

This is an application of R882 §2, equation (3), to the actual hard pieces of these three problems. R882 also gives the geodesic interpretation. Its original numerical example used a different bottom and a different prescribed radial extent. R886 gives the local Cauchy uniqueness used in §3 below. No new general rolling-ball inequality is required.

## 1. The two given pieces already contradict radius \(3/25\)

Use the physical coordinates \(F_E(\zeta)=(\zeta-\bar\zeta^3/3,\Re\zeta^2)\) and \(T=3/4\). At \(\zeta=iT\) the hard disk supplies
$$
 p_h=(0,39/64),\quad z_p=-9/16,\quad
 |\nu_z|=7/25,\quad |\nu_h|=24/25.
$$
Its outward radial unit tangent goes horizontally at speed \(7/25\) and vertically down at speed \(24/25\). These first jets are held in every admissible closed continuation. A rotation of the active disk about the fixed vertical axis rotates these data and preserves the estimates below.

In each of the three inputs the stationary bottom has the flat height
$$
 z_b=Z_t-2S-cI,\quad S=1/8,\quad Z_t=\operatorname{fl}(-.61),\quad
 c=\operatorname{fl}(.003),\quad I=\int_0^\pi\sqrt{\sin v}\,dv .
$$
The R851 marks, retained in R893, are all confined to radii below \(1/4\). The entire annulus of radii from .45 through .77 lies in the open flat patch bounded outside by the true rim \(R_i=\operatorname{fl}(R_b+.001)>1\). The decimal bounds here also contain the inherited binary constants. Since \(2\le I<22/7\),
$$
 .303<H:=z_p-z_b<.308 .
$$
For \(r=3/25\), both projections \(p_h\pm r\nu_h\) have radii in \([39/64-r(24/25),39/64+r(24/25)]\subset(.45,.77)\).

For completeness choose \(r'<r\) under the assumption of reach at least \(r\). The two open tangent balls at \(p\) are on opposite sides of the embedded surface, by the normal tube and separation of a compact embedded connected closed surface in three-space. The upper open tangent ball on the connected planar patch is on one fixed side. Choose \(\epsilon\) so that the ball at \(p+\epsilon r'\nu\) is on the other side. Put the bottom point directly under that center. The two centers then have the same horizontal coordinates. The two balls have disjoint interiors, hence
$$
 |H+\epsilon r'\nu_z-r'|\ge2r'.
$$
The argument of the absolute value exceeds \(-2r'\). Taking \(r'\uparrow r\) gives \(H\ge(3-7/25)r=204/625=.3264\), a contradiction. This accounts for both possible coherent normal orientations and selects the required order of the two actual objects. The argument applies at every radius up to .12 for which this inequality fails. Consequently the reach is at most \(H/(3-7/25)<.11324\). If the original radius ratio \(0.03D_{\rm ref}\) holds, the reference diameter must then be below 3.775. The paper gives no larger lower bound on that diameter. The fixed .12 test fails for every completion and every angular phase, regardless of its Gram error.

## 2. A single normal-ball test using the unknown completed surface

The alternative proof in R882 can be evaluated on the same two pieces without choosing a global orientation. The induced metric of a closed \(C^2\) embedding is \(C^1\). Continuous Christoffel symbols give a local solution to the geodesic equation with the *specified* outward initial tangent. Conservation of the metric energy and compactness of the unit tangent bundle extend a unit-speed solution through any prescribed finite time. Uniqueness is unnecessary. Reach at least \(r\) gives \(|\kappa_i|\le1/r\), so its Euclidean tangent travels at speed at most \(1/r\) on the unit sphere.

Put \(\alpha=\arccos(24/25)\) and \(s_*=r(\pi/2-\alpha)=r\arccos(7/25)<1.3r\). The last bound follows from the cosine Taylor polynomial with alternating remainder at 1.3. Up to \(s_*\) the angle from downward vertical is at most \(\alpha+s/r\). The endpoint has dropped by at least \(r\int_\alpha^{\pi/2}\cos v\,dv=r(1-7/25)\). At every time the horizontal displacement and the total drop are each at most \(s_*<.156\). The projection remains in the unmarked flat annulus and the endpoint remains strictly above it because \(H>.303\). Thus there is no crossing or contact with the bottom to resolve. For the endpoint to avoid the upper ball of radius \(r\) at its own bottom foot, its height above the foot must be at least \(2r\). In fact at vertical separation \(0<d<2r\) its squared distance from that center is \((d-r)^2<r^2\). This gives the same contradiction by testing an actual point against one actual normal ball of the completed surface.

## 3. The unchanged initial metric also rules out two small bottom translations for exact realizations

The R877 material, used on this initial part by R895 and R902, agrees with the Enneper metric through physical meridian arclength \(1/25\). Take \(y_*=387/500=.774\). The required arclength from \(T\) is
$$
 y_*-T+(y_*^3-T^3)/3 < 1/25.
$$
On the material triangle \( .74\le y\le y_*,\ |x|\le2(y_*-y)\) the entire base lies strictly inside the hard disk, since \(.74^2+.068^2<.75^2\). On any horizontal section the largest squared radius is \(y^2+4(y_*-y)^2\). Convexity and the two endpoint values bound this by \(y_*^2\). Therefore the full triangle uses precisely this retained metric. Apply the R886 §§1–3 proof with this shorter triangle. Its rectangular mass coordinate, exact Enneper initial data, the bound \(5/4<2\) on both backwards characteristic speeds in the initial neighborhood, and its Grönwall and compact first-exit argument apply verbatim. The frame and its position are fixed there for every exact \(C^2\) isometric immersion, including at the vertex by continuity.

At \((0,y_*)\) the actual field has height \(-y_*^2\), radius \(y_*-y_*^3/3\), and \(u_*=(1-y_*^2)/(1+y_*^2)<.251\). Both horizontal projections for a ball of radius .12 stay in the flat annulus since \( .61< y_*-y_*^3/3 <.63\). Here the old height difference is positive and below .271. Even an additional lowering of the flat bottom by \(1/20\) yields a separation below .321, whereas \(.12(3-u_*)>.3298\). This rules out bottom translations of \(1/32\) and \(1/20\) for these exact material inputs. On the unmodified stationary body the same argument yields reach below \(.271/(3-.251)<.099\). This strengthening uses exact agreement of the first fundamental form on the open triangle. The estimates in §§1–2 require only the two held spatial pieces and apply also to approximate metrics. A changed stationary body, its paid arrays, and every changed ordered-pair calculation require a separate source identity.