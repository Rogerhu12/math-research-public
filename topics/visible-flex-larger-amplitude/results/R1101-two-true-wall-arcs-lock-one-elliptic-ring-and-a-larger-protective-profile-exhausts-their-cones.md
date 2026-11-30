# R1101. Two prescribed open arcs of the moving R1096 wall force incompatible poses on the same elliptic ring

On the fixed small-bump R1096 sphere, the exact terminal wall cannot extend even to the complete first positive-curvature ring of the upper protective shoulder. This is independent of the chosen far face. The obstruction compares the two actual physical Cauchy traces after the external parallel has been taken. It holds for spatial \(C^2\) exact isometries. R1096's full thick comparison and whole marked short extension remain valid within their stated scopes. We also give a different, explicitly frozen protective profile on which these same two named negative-curvature domains of dependence are exhausted before that ring; the full tube, whole displacement and complete marked length test are rechecked for this modification.

## 1. True radial arclength and the two real incoming arcs

Use R1096's \(w=.38,\ U=2.75,\ b=.25,\ r=.228\). On the initial upper core shoulder \(z=w+\zeta,\ 0\le\zeta\le U\), the raw planar increment is \(d(\zeta)=d_b\sin^4(\pi\zeta/U)\) with \(0<d_b<.0003\). Write \(C_0(s)\) for the complete initial parallel wall curve at true circular arclength, \(n_0\) its outward normal, \(\kappa(s)>0\) its curvature and \(n_0'=\kappa C_0'\). Measure actual radial arclength \(u\) on the *exterior parallel* from its intersection with the wall, not on the uncoated core. Put
\[
 \tan\alpha=d'(\zeta),\quad k=d''(\zeta)/(1+d'(\zeta)^2)^{3/2},\quad
 du=\sqrt{1+d'(\zeta)^2}(1-rk)d\zeta .
\]
Indeed the core tangent and outward normal in the horizontal-radius/vertical plane are \((\sin\alpha,\cos\alpha),(\cos\alpha,-\sin\alpha)\); differentiating the outward unit normal in core arclength gives \(-k\) times the tangent. The factor \(1-rk\) is strictly positive here. Thus the true parallel has the same meridian angle, with \(\alpha_u=k/(1-rk)\). Its horizontal increment from the actual wall is \(e=d+r[(1+d'^2)^{-1/2}-1]\); its true vertical coordinate is \(z=w+\zeta-r\sin\alpha\). In particular \(e_u=\sin\alpha,\ z_u=\cos\alpha\), \(e\ge0\) by R1096 (10). The true field and forms are
\[
 X^0=(C_0(s)+e(u)n_0(s),z(u)),\qquad
 g^0=du^2+H^2ds^2,\quad H=1+\kappa e,
\quad II_{ss}=-\kappa H\cos\alpha,\quad II_{su}=0,\quad II_{uu}=\alpha_u .
                                                               \tag{1}
\]
The normal chosen here points outward. All expressions refer to real positions, including the preceding external normal offset.

Set \(j(\eta)=\sin^4(\pi\eta)\). Then
\[
 j''(\eta)=4\pi^2\sin^2(\pi\eta)[3-4\sin^2(\pi\eta)] .
\]
The Gaussian curvature \(K=-\kappa\cos\alpha\,\alpha_u/H\) is negative for \(0<\zeta<U/3\), positive for \(U/3<\zeta<2U/3\) and negative for \(2U/3<\zeta<U\). The two interior zeros are simple. At the entrance its negative side departs to order two. These orders hold in \(u\) as well, by the displayed nonvanishing arclength Jacobian and \(\cos\alpha>0\). The positive set in the middle is one connected entire angular annulus, since \(\kappa>0\) on the complete smoothed parallel. Its occurrence cannot be inferred solely from a drawing of the two-dimensional normal profile.

There are two genuine open sets of equal Cauchy data for a putative completion. On the right choose horizontal normal angles
\[
                       .003<\phi<.097.                            \tag{2}
\]
The mollifier support is smaller than .001. On this interval and all neighboring mollifier translates, the original and terminal polygonal support is that of the right top corner \((0,g)\), \(g=.70\). For the terminal the actual bound is \(|\phi|<\arctan(.20/\sqrt{.96})>.20\), and R1096 fixes the physical wall arc throughout \(|\phi|<.10\). In particular the bump and length correction used in the spatial central curve vanish there and on its antipode. After smoothing, the genuine loop on (2) is a circular arc of radius \(b=.25\), so \(\kappa=4\) and the material \(s\)-width is \(.25(.097-.003)=.0235\). By the actual arclength origin and (2) of R1096 the whole open part of the wall up to its boundary is precisely \(X^0\) there. On the opposite material interval \(s+L/2\), R1096 (3) gives instead exactly \(X^0+v_*\), where
\[
        v_*=2(c_1-c_0,0),\qquad |v_*|=1.60\int\cos q\,\rho_\sigma(q)dq>1.59 .
\]
The two maps have identical derivatives but different positions. Equality of the competitor and the appropriate *translated* comparison on the full preceding open wall gives equality of all their spatial two-jets on the initial \(u=0\) traces by \(C^2\) continuity. We work inside (2) and its antipode, where (1) has \(H=1+4e(u)\). No variable-\(\kappa\) version of a parabolic Cauchy theorem on a whole circle is needed.

## 2. One-sided uniqueness and the actual loss of angular domain

We state precisely which previously proved boundary comparisons we use. R944, section “One-sided comparison near a curved parabolic boundary”, proves that for the local metric \(du^2+H(u)^2ds^2\), if on the advancing side \(K=\pm(u-c)^m k_1(u)\) with \(k_1>0\) smooth there to the seam, the smooth known comparison has \(II_{ss}\ne0\) and two spatial \(C^2\) maps have identical two-jets on the seam interval, they agree on a smaller one-sided open neighborhood for \(m=2,3\). R948, section “A simple curvature zero in the curved-boundary comparison”, proves the same assertion for \(m=1\), including the elliptic advancing side at a possibly nongeodesic seam. The comparison need only extend smoothly on the advancing side. These proofs use affine development of the flat osculating metric at the seam, oblique geodesic coordinates and the partial Legendre transform of three independent height functions close to the common normal. This makes their linear difference a scalar equation with \(C^1\) principal coefficients computed from actual first Legendre jets. For \(m=2\) the negative-side characteristic energy has an initial \((2+o(1))/t\) coefficient and vanishing data energy \(O(t^4)\). For \(m=1\) on the positive side the curved-boundary Carleman gradient form has a strictly positive tangential entry \(C_t\) at the seam; choosing the quadratic normal weight coefficient sufficiently large gives the full estimate. These are the \(C^2\) spatial statements of the cited proofs, not analytic uniqueness of the unknown immersion. Here the known \(e,\alpha,H\) are real analytic on each advancing radial segment by the trigonometric profile and ordinary inverse function theorem, \(K\) has exactly the orders just calculated, and \(II_{ss}=-4H\cos\alpha\) stays nonzero. The hypotheses apply on both open constant-curvature material windows.

Apply the order-two comparison to each \(u=0\) window with its own true pose. Away from the entrance, strict hyperbolicity transports equality in the reference domain of dependence. In this case the material reference characteristic lines are the zero directions of its actual \(II\):
\[
                 \left|{ds\over du}\right|
        =\sqrt{\alpha_u/(4H\cos\alpha)}\qquad(0<\zeta<U/3).       \tag{3}
\]
In particular neither a zero-width normal ray nor the coefficients of a candidate outside the known agreement set are being used as a unique-continuation principle.

Write \(u_*\) for the true level at \(\zeta=U/3\). Since \(d''>0\) on the open preceding interval and \(d'\) increases to \((3\sqrt3\pi/4)d_b/U\), the true \(\alpha\) increases monotonically from zero to a value less than .000446. We have \(u_*<.917\) by the meridian formula of section 1, as \(1-rk\le1\) and \(\sqrt{1+d'^2}<1.000001\). Throughout, \(H\ge1\) and \(\cos\alpha>.999999\). The one-sided loss from (3) is strictly less than
\[
        \sqrt{\frac{.917(.000446)}{4(.999999)}}<.01013 .           \tag{4}
\]
This is Cauchy–Schwarz in the true arclength, using \(\int\alpha_u\,du=\alpha(u_*)\). The available half-width per window is .01175. One can start on a subinterval with half-width .01160 and make both side fronts retreat by an extra .0005 per unit \(u\); the remaining half-width at the type change is still \(>.0010\).

For clarity about the competitor's regularity, on a compact truncation \(0<u<u_*-\nu\) away from zero the height/Legendre difference is strictly hyperbolic. Its local \(C^1\) speed matrix has the two null lines of (1) at points of exact agreement (the characteristic form of the height Darboux equation is the cofactor of the normal-height factor times \(II\)). The positive retreat margin makes the side flux favorable for the *actual* coefficients in a neighborhood of every agreement edge by continuity. The ordinary characteristic energy on a slice propagates equality there. Covering each truncated closed shrinking strip rules out a first failure below its truncated end exactly as in R944's finite-angle argument. At the entrance use the just-proved one-sided equality on compact subintervals slightly wider than the starting fronts. Taking truncations to the sign change and using continuity gives equality of position and its full two-jets on a nonempty interval of each true \(u=u_*\) seam. This explains why (4) bounds a genuine protected region for every \(C^2\) competing map, rather than just the reference optical construction.

Apply now the simple-zero *elliptic* advancing-side theorem from R948 with \(c=u_*\). The point \(d'\ne0\) here, so treating this transverse seam as a geodesic would not be justified; the cited curved-boundary result is essential. The right-hand and opposite translated field each agree with the competitor on a nonempty open set of the single positive annulus. R848's positive-curvature open-set uniqueness for \(C^2\) isometric immersions propagates each such coincidence across that connected component. Its fixed metric is smooth with \(K>0\) there, and the chosen comparisons are smooth; the normals and proper poses are fixed by the open input sets. Thus it would follow that \(X^0=X^0+v_*\) on the annulus. The vector \(v_*\ne0\) makes this impossible.

Consequently no \(C^2\) exact isometric continuation of the prescribed R1096 terminal wall exists on this shoulder even with completely free distal cap data. Neither a quantitative obstruction at relative Gram \(10^{-6}\) nor a bound at any fixed positive tolerance has been derived. In particular the \(C^2\)-small size of the reference radial bump is being used in a finite-propagation estimate for an exact metric, not as a bound on intrinsic curvature of \(C^0\)-nearby tensors.

## 3. A different protected profile which exhausts those two Cauchy cones

Keep the same planar wall, the same actual macro nonplanar wall and cap data, \(U,w,r\) and the spatial return schedule. Freeze \(d_b=.020\) instead of the \(<.0003\) input. This is a new initial protector metric. The exact-wall and complete-face metrics are unchanged. The original truncated disks' chord tests cannot be transferred merely by naming the same labels, so we check the necessary estimates for this profile.

At any phase \(j''\le 4\pi^2(9/16)<22.21\), by maximizing \(x(3-4x)\) over \(0\le x\le1\). Only the upper bound on \(h_{zz}\) is required for the exterior balls. Formula (5) of R1096 now gives
\[
 h_{zz}\le [4.2\sqrt{.96}+.020(22.21)]/1.51^2<2.01 .
\]
Thus the core exterior ray product reaches \(1/2.01>.497\). The level \(r=.228\) has inward and outward tube to at least \(\min(.228,.497-.228)=.228\). The same genuinely nonplanar spatial perturbations, taken sufficiently small and nonzero, preserve a two-sided tube \(\ge.224\). The extra original horizontal radius is at most .020, giving
\[
 D_0<2\sqrt{(1.221+.25+.020)^2+3.366^2}<7.37,\qquad
 .03D_0<.222 .
\]
The left-tip-to-whole-core separation bound of R1096 loses at most .020 in horizontal position relative to the previous core (same normal support directions and heights). It was \(>1.74\) before the outer parallel, hence is \(>1.72\) here. Subtracting .228 and .005 gives actual held \(>1.487>.20D_0\). The open grip is still \(>1.54\). At terminal the larger area of the protective sections increases the horizontal radius by at most .020, leaving the terminal diameter \(<5.91\) against an initial diameter \(>6.71\). The endpoint rigid-motion quotient including reflections is again positive. These are whole-physical-image estimates; they do not bound the radius of an unknown exact extension.

In the actual initial parallel formula \(e\ge0\) still holds: for \(d=.020 j(\zeta/U)\), \(d'^2/d\le .020(4\pi^2)/U^2\), so \(d-rd'^2/2\ge0\). The end heights and the two marked end contours are the same. Therefore the true protective arclength is still \(U_0\ge U\) with material metric dominating \(du^2+ds^2\). The identical true edge distance estimates and periodic Euclidean extension proof (R1096 (11)–(12)) apply again, including the complete bent cap faces and their short rounded cups. Wall and caps retain their nontrivial \(C^2\) deformation with the same marked central symmetry. The signed turning-point radial locations in the core are still \(\zeta=0,U/3,2U/3,U\).

We quantify what actually changed in the Cauchy cones. Use \(\sigma_{\rm opt}(s)=\int^s\sqrt{\kappa(s')}\,ds'\), defined on the genuine initial loop. In the larger genuine right-normal window \(|\phi|\le .203\), which bounds the width even when using the full rigid circular edge up to the terminal side normal, its optical length is at most
\[
 .406\sqrt{.25}+\sqrt{(2\sigma)(2g)}<.256 .
\]
Indeed \(d\sigma_{\rm opt}=\sqrt{\rho(\phi)}\,d\phi\), and the original smoothing here has \(\rho=b+2g\,\rho_\sigma(\phi)\), the right vertical edge being the only support-measure atom in that interval. Use \(\sqrt{x+y}\le\sqrt x+\sqrt y\) and Cauchy–Schwarz on the small convolution support. The antipodal bound is identical. In particular these estimates include all angles declared fixed in R1096 section 1. We do not assume that any different sector of the deformed curve has known or unknown Cauchy behavior.

Until they meet, the two reference null fronts starting at the boundaries of either named guard move to the center in this optical coordinate at speeds \(\sqrt{\alpha_u/(H\cos\alpha)}\). Across the whole ring \(1\le H\le1+.020/.25=1.08\), because the smoothed planar curvature is at most \(1/.25\). In the increasing-angle first negative segment the one-sided displacement in \(\sigma_{\rm opt}\), if the front is followed to \(\zeta=U/3\), is at least
\[
 \frac{\sqrt{1-r\,\max k}}{\sqrt{1.08}}\int_0^{U/3}\sqrt{d''(\zeta)}\,d\zeta
 =\frac{\sqrt{1-r\,\max k}}{\sqrt{1.08}}\sqrt{.020}
       \left[\sqrt3-\tfrac12\log(2+\sqrt3)\right]>.144 .          \tag{5}
\]
The equality in the change of variables uses \(\sqrt{\alpha_u/\cos\alpha}\,du=\sqrt{d''}\sqrt{1-rk}\,d\zeta\); the first relation in (5) is a bound, replacing \(k\) by its upper bound \(22.21(.020)/U^2\). The elementary last integral is \(2\int_{1/2}^1\sqrt{4q^2-1}\,dq\), obtained with \(q=\cos(\pi\zeta/U)\). Thus twice the minimum displacement exceeds the total .256 optical width of the starting window. The full ordinary reference domain of dependence supplied *just by either named rigid trace* is exhausted strictly before the positive ring. This is different from losing a convenient upper estimate: the lower characteristic-speed bound proves meeting before the sign change. It supplies no proof that the nonlinear data outside these cones actually fit the whole positive component. Their incoming waves and the free curved cap must be solved simultaneously.

Nothing in this replacement treats the handedness, support or duration of a searched numerical fit as a proof. The actual displayed comparison still has finite shoulder strain; increasing \(d_b\) is a change of fixed metric and removes the identified two-guard propagation test, without producing a global isometry. The Cauchy boundary problem on the remaining one true shoulder and lip, with the second determined by inversion, remains open.
