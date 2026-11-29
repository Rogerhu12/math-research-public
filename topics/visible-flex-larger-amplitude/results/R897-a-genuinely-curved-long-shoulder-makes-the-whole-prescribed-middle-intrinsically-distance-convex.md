# R897. A genuinely curved long shoulder makes the entire prescribed middle intrinsically distance-convex

Here the entire prescribed middle and both full real lip-plus-cap disks, on a new single fixed sphere, are nonexpanding in their ambient target distances relative to the intrinsic distance in the *whole* initial closed surface. This includes every possible material path, with arbitrary angular changes in shoulders, multiple entries, winding and crossings of either disk. The proof is independent of a material mesh. This necessary condition alone does not produce isometric shoulders; the degenerate Cauchy problem for this same center is treated in R898.

## The actual closed initial material sphere and periodic center

Use \(l=20,\ g=.70,\ r=3,\ E=l+2g=21.4,\ Z=4.15,\ B=7\). The two increasing long curves in the horizontal section plane are \(b_a+I_a(v)\pm Ze_z\), where
\[
 I_a(v)=\int_0^v(\cos(aP),\sin(aP))\,dv,\quad
 Q_a=I_a(E),\quad b_a=Q_{.02}-Q_a,\quad a=.02+\lambda,\quad
 \lambda=S_5(t/.9).
\]
The R885 smooth clock \(P\) is zero on the length-.70 guards, rises and falls over length-3 softened linear ramps, and equals 1 on the intervening plateau. It is symmetric, \(0\le P\le1,\ \int_0^E P=17,\ |P'|\le1/(.98\cdot3)\). At each geometric end use two R885 softened quarters of radius \(R_e=2.70\) and softness \(10^{-4}\) together with the intervening vertical line of length \(2(Z-c_e)\), \(|c_e-2.70|<.0003\). The upper long graph is traversed to the right and the lower long graph to the left, so the same original true angular arclength \(s\) and its frame close exactly. The right end is fixed. The full middle \(G_a(s,y)=\Gamma_a(s)+ye_y,\ |y|\le B\) has the exact inherited metric \(ds^2+dy^2\). Its entire period is \(P_{\rm ang}=2(E+S_e)\), \(S_e=2(2.70\pi/2+10^{-4})+2(Z-c_e)<11.384\).

The radial profile uses \(\rho=2.08,\ U=21.3,\ e=10^{-6},\ \varepsilon=.0005,\ L=U+\rho\pi/2+e,\ T=L+.006\). Let \(\alpha_\rho(q)\) be the R885 softened quarter, equal to zero before its onset and \(\pi/2\) after its end. On \(0\le u\le L\) put
\[
 \alpha(u)=\varepsilon S_5(u/L)+(1-2\varepsilon/\pi)\alpha_\rho(u-U),
 \qquad d'=\sin\alpha,\quad p'=\cos\alpha,\quad d(0)=p(0)=0 .
\]
Extend \(\alpha=\pi/2\) on the genuine lip. The slow term keeps \(\alpha'>0\) at every \(0<u<L\), including \(U\). Thus no open flat product collar was inserted on an angular region where \(\kappa_0\ne0\). On \(0\le u\le U\), \(\alpha\le\varepsilon\) and \(\alpha'\le1.875\varepsilon/L\). The true initial shoulders on both sides have
\[
 F_0=\Gamma_{.02}(s)+d(u)j_{.02}(s)+
                  \sigma[B+p(u)]e_y,\qquad
 g_0=(1-\kappa_0d)^2ds^2+du^2 .
\]
The two real planar disks at \(\sigma[B+p(L)]\) fill the true inward parallel at \(T\); including each flat lip gives the disk \(\Omega_L\) at the signed \(L\)-seam. All initial joins are \(C^2\).

## Full raw guide and its actual radius

Replace \(\Gamma_{.02},j_{.02}\) in the raw shoulders by \(\Gamma_a,j_a\). This preserves the radial and mixed Gram components throughout. The angular factor involves the actual \(\kappa_a\). The shifted radial quarter differs in angle from the old quarter on \([U,L]\) by at most \(\varepsilon\); the shallow section has \(d(U)\le U\varepsilon,\ U\cos\varepsilon\le p(U)\le U\). With the elementary \(3e\) bound for each softened quarter displacement this yields
\[
   d(T)<2.099,\qquad 23.37<p(L)<23.39 .
\]
The true raw guide closes with the two whole moving planar disks at the actual changing interior parallels. To parameterize each, use the R885 long chart \(I_a+b_a+f e_z+g_1j_a\), \(f=Z[2S_5((v_2+.90)/1.80)-1]\), \(g_1=(d(T)+.02) f/Z-.02v_2\), \(|v_2|\le1\), with the actual touching rigid end pieces. The planar determinant has factors \(1+g_1aP'\) and \((\cos(aP)-(d(T)+.02)/Z)f'+.02\); both are positive, using \(|g_1|<2.14<.98(3)/1.02\) and \(2.119/4.15<\cos1.02\). The two real strictly monotone boundary graphs and end cuts are simple, so degree one gives an actual whole-disk chart, agreeing with the parallel collar and rigid ends.

All section normal coordinates \(-2.025\le v\le2.14\) are embedded throughout. The angular derivative \(1-v\kappa_a\) is positive on the long branches since \(|\kappa_a|\le1.02/2.94\), and on the geometric ends since their positive curvature is at most \(1/2.70\). Long parallel graphs are strictly ordered in their signed depth at fixed horizontal coordinate, with vertical derivative of magnitude \(1/\cos(aP)\). Distinct upper/lower depth families are disjoint by \(2.14<4.15\cos1.02\): the distance between the two core graphs is at least \(2Z\cos a\), and the same bounds follow by comparison of the two deepest parallel graphs. In greater detail each inner parallel lies at least the lower boundary height of the upper deepest parallel or at most the upper boundary height of the lower deepest parallel at the same abscissa. The outer signed parallels move away. The end cuts have horizontal tangents; the two convex end quarters remain monotone on each half and bracket their distinct translated vertical side, and stay in their own exterior chambers.

For \(|h|<2.025\) the raw shoulder's signed normal coordinates are \(D_h=d-h\cos\alpha,\ Y_h=B+p+h\sin\alpha\), reflected on the negative side. The derivative in \(u\) is \((1+h\alpha')(\sin\alpha,\cos\alpha)\) with positive factor since \(\alpha'\le1/\rho+1.875\varepsilon/L<1/2.025\). At fixed \(D_h\) the derivative of \(Y_h\) in \(h\) is \(1/\sin\alpha>0\) in the curved interior. The radial graph starts at \((-h,B)\) and ends at \((d(T),B+p(L)+h)\). Its depths lie between \(-2.025\) and \(d(T)\), and its middle/cap joins coincide with the corresponding true normal coordinates. This proves injectivity of the whole open three-dimensional signed normal tube. The raw closed guide has reach at least 2.025 everywhere.

The true initial coordinate widths satisfy
\[
   \Delta x<26.801,\qquad \Delta z<8.700,\qquad
   \Delta y<2(7+23.39)=60.78,\qquad D_0<67.1 .
\]
The full right grip has open diameter approaching 14, greater than \(.2D_0\), and \(2.025>.03D_0\). On the terminal left lower middle a point moves below the full initial minimum \(-Z\) by at least \(17\sin(1.02)-20\sin(.02)>14.08>.2D_0\). Apart from the constant-height caps and lips, the initial open planar normals are horizontal normals from the two straight cardinal directions or from the .02 plateau, since the true nonstraight meridians have positive \(\alpha'\) in their interior. At terminal phase the actual middle contains two open plane directions with angle 1.02, which is absent from the initial finite set of unoriented plane angles. This also gives nonzero displacement modulo congruence. The tube estimate belongs to the raw closed guide, while the next two sections concern the prescribed exact middle and the separately placed two genuine material disks.

## Every path between arbitrary middle points

The initial central cylinder with its periodic flat material metric is globally distance-convex in the whole initial sphere: between any two points in its closure the infimum of lengths of arbitrary sphere paths equals the flat cylinder distance. Denote its diameter in that metric by
\[
             M=\sqrt{(P_{\rm ang}/2)^2+(2B)^2}<36 .
\]
Take any rectifiable path between two middle points of length less than \(M\); paths of length at least \(M\) cannot shorten the central distance. Any excursion leaving the middle must return before reaching radial depth \(U\), because radial speed is bounded by the true path speed, so reaching \(U\) and returning to either middle point costs at least \(2U=42.6>M\). It cannot touch a cap, wind through a second shoulder, or move between the two signs in such an excursion. This is a length argument on the entire sphere, without restrictions on angular velocity.

In either remaining shallow shoulder and for all angular sectors, \(H=1-\kappa_0d(u)\ge\cos(.01u)\). Indeed \(|\kappa_0|\le1/2.70\), \(\alpha(u)\le[1.875\varepsilon/L]u\), and therefore \(d(u)\le[1.875\varepsilon/(2L)]u^2\). For \(0\le .01u\le.213\), \(1-\cos(.01u)\ge (.01u)^2[1-(.213)^2/12]/2\), strictly larger than this possible loss in \(H\). In particular \(H>.977\).

On the universal angular cover the map to a sphere of radius 100 with longitude \(.01s\) and latitude \(.01u\) pulls back its metric to \(du^2+\cos^2(.01u)ds^2\), which is dominated by the actual original shoulder metric. Consider one complete excursion from \(u=0\) to \(u=0\). Its net lifted angular displacement obeys \(|\Delta s|<M/.977<37\), even if the path changes angular direction. The two spherical endpoint longitudes differ by less than \(\pi\). Their great-circle distance on the equator is exactly \(|\Delta s|\). The excursion therefore costs at least the corresponding central boundary arc, allowing a still shorter periodic arc if appropriate. This comparison holds for every excursion independently.

For a path with infinitely many excursions, parametrize it by arclength. Each open excursion component is replaced on its same parameter interval by a central boundary arc at speed at most one, using the identical initial and final boundary points. On the closed complement keep the path. This gives a continuous rectifiable path of length no greater than the original: intervals with duration tending to zero have replacement diameter tending to zero, and the variation bound follows by partitioning at the finitely many intervals of length exceeding each chosen positive cutoff and then passing to zero. Equivalently the lifted angular and axial coordinates of the resulting path are absolutely continuous with speed at most one almost everywhere, using the original map at density points of the complement. Thus no path improves the periodic flat distance. Conversely the flat cylinder contains its own shortest segment. Since every phase's prescribed middle is an exact isometric immersion, its ambient endpoint separation is at most this distance for *every pair*, independent of how an unknown shoulder field would realize any original shortcut.

## All mixed and cap-to-cap paths, with one choice of fields

Put \(M_a=Q_{.02}-Q_a/2\). Translate both entire original planes rigidly in their horizontal coordinates by \(M_a-M_{.02}\), and put their signed heights at \(\sigma[B+p(L)(1-\lambda)]\). Call this pair \(C_{\sigma}\). At time zero they are the real initial fields. Within one cap all Euclidean distances are unchanged. Between distinct caps the only distance change is reduction of their axial separation, so no original material path between any two cap points can be too short. These two disjoint planar disks also obey all within- and cross-disk signed radius-2.025 ball inequalities since their separating distance is at least \(2B=14>4(2.025)\).

For any middle point and any material point of either cap, compare their new and initial ambient separation, with the appropriate sign. The horizontal change \((\delta_x,\delta_z)\) has \(|\delta_x|\le4.78\lambda,\ |\delta_z|\le8.50\lambda\). To see this subtract from the long graph translation the half-total integral change of its unit tangent. The horizontal integrand is everywhere of one sign, with absolute value bounded by \(\lambda[\cos(.02P)-\cos(1.02P)]\le\lambda[1-\cos(1.02)]\) by convexity of the cosine *loss* on this angle interval. The longitudinal length on which it can differ is 20, giving the claimed half-total bound. The vertical-in-section integrand is nonnegative and bounded by \(\lambda P\), giving half-total at most \(17\lambda/2\). The two rigid geometric ends use precisely the two endpoint translations, so the same bounds hold at every middle mark and every axial coordinate. For any chosen cap material point its horizontal translation is identical to that of its cap's midpoint.

In the original displacement write \(x,z\) for the horizontal components and \(V=B+p(L)-\sigma y\ge p(L)\) for the signed axial difference, with \(|x|<26.81,\ |z|<8.71\). Its new axial magnitude is \(V-p(L)\lambda\). Direct expansion bounds the increase of the squared ambient distance by
\[
 \lambda\{2(26.81\cdot4.78+8.71\cdot8.50)+4.78^2+8.50^2-p(L)^2\}
               <-40\lambda .
\]
Here \(\lambda^2\le\lambda\) and \(2Vp-p^2\ge p^2\). Consequently the entire moving middle and the two rigid caps together have nonincreasing **mixed** ambient chords, with their real original labels. The initial ambient chord is a lower bound for the length of every connecting material path. Combined with global distance convexity of the middle and the two cap assertions, this gives the claimed complete 1-Lipschitz property on the union relative to the true metric distance of the entire initial closed sphere. It accounts for both same- and cross-cap routes and all arbitrary slants, rather than just the particular pieces used in R893 and R894.

An extension satisfying the whole metric to tolerance \(10^{-6}\), the two-ended shoulder Cauchy data, embedding and full reach remains a stronger problem. In particular strict positivity of the very weak initial meridional turn on \(0<u<U\) prevents automatic developable continuation as a flat strip there, but does not establish freedom of continuation across its true positive- or negative-curvature components. R898 addresses the exact \(C^2\) constraint.
