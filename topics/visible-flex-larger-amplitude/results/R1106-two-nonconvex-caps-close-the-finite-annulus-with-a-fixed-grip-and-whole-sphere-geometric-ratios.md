# R1106. Two full nonconvex endcaps on the finite R1104 annulus, with an actual fixed grip, exact circular Gram, and whole-sphere geometric ratios

Use the actual analytic fields \(F_{e,t}\) of R1104, \(L=.05,\ .15\ge t\ge-.32,\ e>0\) small and fixed once. This paper closes both boundary components by real marked caps. The caps follow the actual generally nonplanar circles and both station jets. The resulting embedded sphere has one metric \(g_0\) at its physical initial time \(t=.15\). On its entire R1104 annulus all three entries equal \(g_0\). The angular entry also equals \(g_0\) throughout both new caps. There are two fixed open plane disks. For this same closed field the diameter, reach, held full-image displacement and shape quotient all have the required normalized margins. Two cap entries still vary. We deliberately introduce ten full annular bands of negative Gaussian curvature in each limiting cap, with a negative-curvature integral bounded below independently of the small longitudinal parameter \(e\). The cap is not postulated to be a positively curved rigid end.

## Plane oval estimates through the full stroke

Write \(h=\sin\psi,\ \eta=\cos\psi,\ d=1-\eta^2\), and denote the unit-speed R1104 limiting section in the plane perpendicular to the longitudinal axis by
\[
  c_v(\psi)=(h+v h^3,Z_v(\eta)),\qquad
  Z_v(b)=\int_0^b R_v(\xi)d\xi,\quad
  R_v^2=1-6v\eta^2-9v^2\eta^2(1-\eta^2).
\]
All bounds below hold simultaneously for \(-.32\le v\le.15\). The actual positive curvature of the oval is
\(\kappa_v=(1+3v-9v\eta^2)/R_v\). In fact \(\kappa_v<1.71\). Put \(K^2=\max((1+3v)^2,1-6v)\). The quadratic polynomial in \(\eta^2\) given by \(K^2 R_v^2-(1+3v-9v\eta^2)^2\) is concave (or zero at \(v=0\)) and nonnegative at both ends. Thus \(\kappa_v\le K\le\sqrt{2.92}\) for \(v\le0\), and \(\le1.45\) for \(v\ge0\).

Let \(N_v,T_v\) be the outer normal and unit tangent. The support \(a_v=c_v\cdot N_v\) satisfies \(.68\le a_v<1.71\). Indeed for \(v\le0\), \(|Z_v|\ge|\eta|\) and \(|h+vh^3|\ge .68|h|\). For \(v\ge0\), \(R_v\ge1-.85\eta^2\): squaring at the worst \(v=.15\) leaves \(.5975\eta^2-.52\eta^4\ge0\). Hence \(|Z_v|\ge(1-.85/3)|\eta|\) and \(|h+vh^3|\ge|h|\). The centered convex oval therefore encloses a disk of radius .68. The upper bound follows from \(R_v\le\sqrt{2.92}<1.71\) and \(|h+vh^3|\le1.15|h|\).

Also \(|b_v|=|c_v\cdot T_v|<.80\). Its expression is \(|h\eta|\) times
\(\left|(1+vd)(1+3vd)-(Z_v(\eta)/\eta)R_v(\eta)\right|\), with the limiting value at zero. For negative \(v\) the former factor inside the difference is \(\ge1-1.28d\) and \(\le1\); the latter lies between 1 and \((1+.32\eta^2)(1+.96\eta^2)\le1+1.59\eta^2\), by the square-root upper tangent and integration. For positive \(v\) the former is between 1 and \(1+.668d\), and the latter between \(1-1.134\eta^2\) and 1 by the preceding lower bounds. Now \(|h\eta|\le1/2\) proves the assertion.

One derivative estimate will secure the actual fixed disk in material coordinates. For \(v\le0,\ |\partial_v Z_v(\eta)|\le|\eta|^3\), since
\(\partial_v R_v=-3\eta^2(1+3vd)/R_v\). Thus \(|\partial_v c_v|\le1\) there. For \(0\le v\le.15\), \(R_v\ge\sqrt{.7975}\sqrt{1-.9\eta^2}\), because \(1-.9\eta^2\ge1-\eta^2\). The elementary integral \(\int_0^1 b^2(1-.9b^2)^{-1/2}db=(\arcsin\sqrt{.9}-.3)/(2(.9)^{3/2})<.57\). Consequently \(|\partial_v c_v|<3.00\) on this second range.

## Two actual smooth meridian turns and the fixed planar disks

First make the limiting caps on the product band \((X,c_t(\psi))\). The two ends are reflections of one another in \(X=0\). Use a meridian in longitudinal coordinate and dimensionless oval scale \((X,r)\), starting at \((L,1)\) with tangent \((1,0)\) and ending with tangent \((0,-1)\). Before smoothing take the quarter ellipse
\[
             X=L+.66\sin\beta,\qquad r=.60+.40\cos\beta,
                 \qquad 0\le\beta\le\pi/2 .
\]
Its curvature in true arclength \(u\) is \(.264/(.66^2\cos^2\beta+.40^2\sin^2\beta)^{3/2}\le4.125\). Extend its curvature by zero outside its interval and convolve with a nonnegative even \(C^\infty\) probability bump supported in \([-10^{-5},10^{-5}]\). Start at the left edge of that support with the original starting position and integrate the new curvature, then integrate its unit tangent \((\cos\theta,-\sin\theta)\). The total turn remains \(\pi/2\), and all curvature jets flatten at the ends. The difference of cumulative angle on common stations is at most \(4.125\,10^{-5}\) by the Lipschitz bound for the extended angle. The two added station lengths and the arclength of the ellipse (less than 1.04) show that the resulting positions, with the obvious endpoint continuation, differ by less than .00008.

To put actual negative \(K\) in the stroke, add to this tangent angle ten consecutive triangular pulses, on the arclength range \([.07,.25]\) measured from the new start. Each pulse has width .018, rises at rate \(2.5\) for .009, and falls at rate \(-2.5\) for .009. Convolve the complete zero-extended pulse train with one even smooth probability bump of radius .0002. Its height is at most .0225 and its support length is less than .181. The new curve is again the integral of its actual unit tangent. The additional position difference is \(<.00408\). Its tangent angle stays between zero and \(\pi/2\); its endpoint positions will be called \(X_c,r_c\), with \(|r_c-.60|<.0042\), \(|X_c-(L+.66)|<.0042\). The complete bound relative to the original meridian is taken as .0042. On the pulse support the original ellipse parameter is \(<.63\), since its arclength speed is at least .40. Including smoothing, the original curvature there is \(<1.5\) and the tangent angle after adding the pulses is \(<.46\) (use \(\tan\theta=(.40/.66)\tan\beta\)). Thus the whole signed meridian curvature has magnitude \(<4.15\), and on ten descending central intervals of length at least .0085 it is \(<-1\). The pulse locations are separated from the two flattening ends.

On this curved part use the actual Cartesian cap
\[
                     G_t(u,\psi)=(X(u),r(u)c_t(\psi)).                \tag{1}
\]
Join at its inner end to the plane \(X=X_c\) for \(0\le r\le r_c\), using the continuation with \(r'= -1\) in the inward direction. The material circles of the plane are
\[
                     (X_c,r c_{t\alpha(r)}(\psi)).
\]
Here \(\alpha=0\) for \(r\le.25,\ \alpha=1\) for \(r\ge .59,\ \alpha\) is smooth and nondecreasing, \(r|\alpha'|\le1.30\). Such a function exists by integrating a smoothed nonnegative almost constant on the interval \((\log .25,\log .59)\), whose length is greater than .85. Its integral can be set to one with supremum below 1.30. The plane circles are genuinely nested: their outward normal velocity as \(r\) increases is at least \(.68-1.30(.32)\) for negative \(t\), and at least \(.68-1.30(.15)(3)\) for positive \(t\). This proves positivity of the angular polar Jacobian, as well as strict nesting by increase of every convex support. There is no singular chart issue at the center since the parametrization is exactly a round disk in its ordinary Cartesian coordinates there. Both true open disks \(r<.25\) are pointwise fixed, with diameter .50 each. The two-flat-jet meridian ensures an actual smooth join with that plane.

Throughout these whole caps the limiting physical angular speed is \(r\) since each \(c_v\) is unit speed, even across the radial variation of \(\alpha\). The plane reparametrization changes the marked field while filling the very same convex inside. The outer band is untouched.

The signed meridian pulses give negative Gaussian curvature on ten complete circles of positive width per cap. For a quantitative bound, parametrize the plane outer normals by their normal angle \(\omega\). The full cap normal has latitude \(\vartheta=\arctan(a_t(\omega)\tan\theta)\) from the plane of the ovals. Thus the absolute Gauss area element is \(\cos\vartheta\,|\vartheta_\theta|\,|\theta'|\,du\,d\omega\); angular derivatives of \(a_t\) do not enter this determinant. Its sign changes with the sign of \(\theta'\), with the convex ellipse corresponding to positive \(K\). On the indicated ranges \(0\le\theta<.46,\ .68\le a_t<1.71\),
\[
 \cos\vartheta\,\vartheta_\theta
 ={\cos\vartheta\,a_t\over \cos^2\theta+a_t^2\sin^2\theta}>.35 .
\]
The above ten intervals hence yield \(\int_{K<0}|K|\,dA>2\pi(.35)(.085)>.18\) in each initial limiting cap and throughout the limiting time family. This estimate concerns real surface area, and is uniform as the nonzero longitudinal parameter of R1104 tends to zero.

## Full cap curvatures and all opposite-normal pairs

Use true meridian arclength, and the unit-speed plane label \(\psi\). On (1) put \(w=(X'^2+r'^2 a_t^2)^{1/2}\). The outer normal is \((-r'a_t,X'N_t)/w\); on the other cap reflect its longitudinal entry. The mixed second form is zero. With the true inverse metric, the norms of the two diagonal rank-one contributions to the shape operator are bounded by
\[
 {a_t|\theta'|\over w^3},\qquad
 {X'\kappa_t\over r w}\left(1+{r'^2 b_t^2\over w^2}\right).
\]
Indeed the two diagonal II entries have magnitudes \(a_t|\theta'|/w,\ rX'\kappa_t/w\), and the two dual squared norms are \(1/w^2,\ (1+r'^2 b_t^2/w^2)/r^2\). The first multiplier \(a_t/w^3\) is at most \(\max(1/.68^2,1.71)\). For the second set \(v=X'/w\in[0,1]\). Its dimensionless multiplier is at most \(v[1+(.80/.68)^2(1-v^2)]<1.22\) by differentiating a cubic. With \(r>.595\), these two contributions sum to less than
\[
       4.15/.68^2+(1.71/.595)1.22 <12.5.
\]
The same true bounds hold on either cap. The planar core has zero curvature; the limiting band has principal magnitudes at most 1.71.

The limiting closed shell is embedded. In each half the meridian moves monotonically outward in \(X\) until it enters its final plane; every section is one embedded convex oval. The other half has opposite \(X\), and both attach to their correct product band ends. No two points with opposite normals are within .15. If the normals have nonzero plane components then their planar support normals must be opposite. Both such points are on the band or the curved parts, with support scales at least .595. Their distance measured in one of these planar support directions is at least \(2(.595)(.68)>.80\), regardless of the longitudinal separation or the sign of \(\theta'\). Pure longitudinal normals occur only at the end planes and their joins. Opposite such normals are on opposite faces, more than 1.40 apart. There are no other opposite pairs.

For completeness the signed normal strip of radius .075 is globally injective. Start with its small embedded tube and increase the radius. The curvature bound prevents any focal point before .075. The first same-side contact of two distinct, equal offset fronts, if it occurs, has tangent contact and equal or opposite old normals: transversal intersection would persist at smaller parameter. Equal normals give equal base positions from the actual equal signed offset formula. Opposite normals require a base-pair distance at most .15, just excluded. Compactness and local invertibility at those radii justify using distinct base points at a first contact. Equivalently, starting directly from a first double nearest point, both nearest normals point to the same signed side since the embedded closed sphere separates; the local nonsingular equal-distance fronts have that first tangency. This proves reach at least .075. Curvature alone would not provide the result.

## Both genuine nonplanar end circles of the finite band

Take the actual analytic \(F_{e,t}\) from R1104 on its guaranteed extension \(|X|\le2L\), normalized by its fixed planar-development frame. It tends in every needed fixed \(C^j\), uniformly in \(t\), to \((X,c_t(\psi))\). Near the right meridian start add to (1) the actual vector
\[
 \chi(u)\,[F_{e,t}(L+u,\psi)-(L+u,c_t(\psi))],
\]
where \(\chi=1\) near zero and is smoothly supported in \(0\le u<.03\). Use the corresponding \(-L-u\) and reflected baseline on the left. This uses the two actual R1104 ends separately, regardless of whether an auxiliary exact reflection between them is chosen. Since \(X=L+u+O(u^3),\ r=1+O(u^3)\) at the right and the initial curvature vanishes, the raw cap \(G\) agrees with the true analytic continuation through all position and two-jet entries on the rim. Away from this short collar the baseline cap is unchanged.

Restore the angular row on the perturbed collar by an actual spatial dilation and an actual material arclength coordinate. Let \(\ell(u)=\int_0^{2\pi}|G_\psi|d\psi,\ B(u)=\int_0^{2\pi}G\,d\psi/(2\pi)\). First take \(B+(2\pi r/\ell)(G-B)\) and then evaluate it at the inverse of the strictly increasing angle \(\psi\mapsto 2\pi\int_0^\psi|G_\psi|dv/\ell\). This achieves the true pointwise speed \(r\) identically. On the rest of the curved cap and the plane it is unnecessary: the factor and angle are already exactly one and the identity. At the rim the raw six-jet matches the R1104 continuation, whose angular speed is identically one through its entire station extension. The raw angular derivatives of this matching also hold, by the smooth explicit formulas. Thus \(\ell=2\pi+O(u^3)\) with the corresponding two derivative traces, the dilation is \(1+O(u^3)\), and the angular map is \(\psi+O(u^3)\) with those same jets. This operation preserves all six true joining jets. There is no mismatch hidden by separate differential tags. The polar center of the cap remains the same exact common plane disk.

For a single sufficiently small **positive** \(e\), the new two caps and the entire exact band are uniformly \(C^2\) close to the limiting family. This follows from the actual higher-derivative convergence on the collar and smooth inverse of its near-identity arclength map. One \(e\) can be fixed for all \(t\) by compactness. The compact limiting field was embedded; compact \(C^1\) stability gives embedding throughout after shrinking \(e\) once. The normal strips on the compact closed product of the surface and \([-.073,.073]\) are themselves uniformly \(C^1\) close to the limiting embedded strips and are nonsingular. Uniform separation of distant parameter pairs and local invertibility on finitely many coordinate charts preserve their injectivity. Thus the finite field has actual whole-surface reach at least .073, including the two bridge collars, both planes, the central band and all cross-pairs. The negative curvature intervals are away from the collars, so their preceding real bound is unchanged. These are bounds on the actual fixed-\(e\) family, not targets attached to solutions of another metric equation.

## Complete-image constants and the exact remaining entries

At \(t=.15\), each \(c_v\) with \(0\le v\le .15\) has norm at most 1.15 by R1104. On the original quarter ellipse the squared ambient norm is at most
\[
 (.05+.66\sin\beta)^2+1.15^2(.60+.40\cos\beta)^2
 \le 1.325-.1868d_1-.224d_1^2+.066\sqrt{2d_1}
 <1.337,\qquad d_1=1-\cos\beta .
\]
The last bound follows already by maximizing the linear plus square-root part. The total smoothing and pulse displacement changes this norm (before squaring) by at most \(1.15(.0042)\). The inner plane is within the same bound by \(r\le r_c\) and the common planar norm bound. Both ends and the central band are included. Therefore, with \(e\) fixed sufficiently small, the whole initial diameter is \(D_0<2.325\). At the final time, throughout the outer curved sections the physical positive \(E\) coordinate is bounded by \(.68\), since \(r\le1\). In the inner plane the region with \(\alpha<1\) has \(r<.59\) and \(h+t\alpha h^3\le1\), and the rest again satisfies the same .68 bound. Uniform convergence gives finite final whole support \(<.681\). The actual initial point \(X=0,\psi=\pi/2\) on the exact band has \(E\) coordinate \(1.15\). Thus
\[
 \operatorname{reach}\ge.073>.03D_0,\quad
 d_H(F_{.15},F_{-.32})>.469>.2D_0,\quad
 \operatorname{diam}(\hbox{pointwise fixed open disk})=.50>.2D_0.
\]
At the final time the diameter of just the retained complete band exceeds \(2.332\) for sufficiently small \(e\), by \(2\int_0^1 R_{-.32}\ge2.3328\) in its limit. This is also a lower bound on the whole final diameter, so the whole-body shape quotient under all isometries, including reflections, exceeds \((2.332-2.325)/2=.0035\). All strict conditions use the same fixed \(e\); none requires a change of the input as the spatial or temporal evaluation is refined.

The exact annulus, both actual rims, two-jets, cap angular speed, strong spatial \(C^2\) time path, whole image and physical grip are now simultaneously on one closed sphere. The cap meridian and mixed entries remain to be matched to \(g_0=F_{e,.15}^*e_{\rm Euclidean}\). For example away from the short bridges on the curved portions the two actual entries in meridian arclength and circle angle are \(X'^2+r'^2|c_t|^2\) and \(r'r\,c_t\cdot T_t\); the angular entry is \(r^2\). The nonrigid planar-ring placement in the fixed inner planes also has to be compared at the same marked coordinates. Thus the last two entries are an actual problem on the closed caps, and the negative-curvature budget supplies no assertion that their nonlinear boundary equations have already been solved.
