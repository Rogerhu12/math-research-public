# R1091. A full closed circumference of added material and four finite-width returns with all three Gram coefficients, both genuine ends and a transverse curvature reserve

We change the R1088 **initial** closed sphere once. The upper disk, including its fixed large grip and rigidly carried mast on a moving planar tile, remains exactly the R1088 marked disk. The new reference back and lower wall move together. Between the two disks we add a full circumferential vertical interval. We give the moving maps across the *entire upper-to-lower width* of four fixed open material rectangles, with exact metric also on both attached sides, at all phases including the final reciprocal factor 2.2. Their construction solves actual endpoint, turning, metric, and curvature inequalities simultaneously. These four rectangles do not fill the intervening angular sectors.

## One closed initial reference and the actual end data

Use R1088's horizontal seed with \(B=5.95,\delta=.01,\ r=1.75\), eight unit octagonal normals \(v_j\), mast and floor marks, and its \(P'=p,\ k=.28,\ A=1.25,\ L_p=2.01,\ C=3.35\). Replace the seed by
\[
 \sum_j[(v_j\cdot(x,y)-B)_+/\delta]^6+
       [ (|z-z_c|-\tfrac12)_+/\delta]^6\le1,\qquad
              z_c=-r-\tfrac12-\delta=-2.26 .                           \tag{1}
\]
Use the true Euclidean exterior parallel of radius \(r\) and then the *initial* world shear \(z\mapsto z+P(x)+P(y)\). The marked mast is installed exactly as before. The seed is convex with regular \(C^5\) boundary: in the vertical transition the vertical derivative is nonzero, and on the vertical interval of (1) the active horizontal constraints have a strictly positive derivative in the radial direction. Its top face after parallel and shear is \(S_1=P(x)+P(y)\); its bottom face is \(S_1-4.52\). The top and bottom turns are joined by a physical vertical interval of length one over the entire actual horizontal equatorial perimeter. The old and new exact reference metrics differ on the return. In this result denote by \(g_*\) only the pullback of the new initial Euclidean embedding. All subsequent maps refer to those same labels and that same metric.

Prescribe on the whole upper disk the actual reciprocal surface of R1088, the same rigid mast and the same pointwise grip, with \(1\le\lambda\le2.2\). Prescribe on the whole lower half (through its lower endpoint of the vertical interval) its original embedding translated by \(T(\lambda)e_z,\ T(\lambda)=1.9(\lambda-1)\). These are genuine exact isometries on their respective material disks and preserve the full two-jets there. Lower floor marks move by the same translation. We allow an initial segment of the phase path with \(\lambda=1,\ T=0\); it will deform only a part of the return at fixed endpoint data.

On either \(+x\) or \(-x\) side with \(|y|\le A\), the original material section is a generalized cylinder extruded along \(e_y\), all the way from the top rim at \(|x|=B\) to the lower end of the new vertical interval at \(|x|=X_e=B+\delta+r=7.71\). There is only the single axis constraint at the actual seed foot since \(B+\delta+A<\sqrt2 B\). The initial axis shear has slope \(k\) in the outward coordinate, and \(p(y)=0\). Taking physical transverse arclength \(u\) and the actual axial label \(y\) gives exactly \(du^2+dy^2\) on this whole rectangle. Interchanging \(x,y\) gives the other two rectangles and the same original length \(L\). Their extrusions are straight right through the intended open interval; the boundary values at \(|x|\) or \(|y|=A\) are obtained by continuity. Each rectangle has material width \(2.5\) along the flat guard.

Write \(\beta\in[0,\pi/2]\) for the downward tangent angle of the unsheared outward upper quadrant in its planar normal section. The seed contributes a positive arclength measure of total mass \(\le2\delta\), by coordinate monotonicity, and the true parallel contributes \(r\,d\beta\). The actual shear multiplies their sum by
\[
          b(\beta)=\sqrt{1-2k\sin\beta\cos\beta+k^2\cos^2\beta}.
\]
The vertical interval then contributes one exactly. In particular
\[
  3.503<L<3.584 .
\]
The lower bound uses \(b\ge1-k\sin\beta\cos\beta\) and ignores the positive seed contribution. The upper bound uses the tangent majorant of the square root and \(b<1.151\), as in R1089(3). This is a bound on a single true fixed arclength, not a length refitted at a phase.

In the moving outward-horizontal/vertical plane put
\[
  P_B=P(B),\quad 1.209<P_B<1.231,\qquad
 (\nu,d_\nu)=
   \begin{cases}(\lambda,f_\lambda)&\text{on the two }x\text{ sides},\\
                 (1/\lambda,h_\lambda)&\text{on the two }y\text{ sides}.
   \end{cases}
\]
For the lower estimate on \(P_B\), on the transition interval R1088's function \(J(p)\) has mean \(J(k)/2\), and \(p\ge\sqrt{1-3.84 k^2}\,J(p)/2.2\) there. Thus \(\int_A^{L_p}p\ge .76 k/2=.1064\). Its earlier upper bound gives \(P_B<1.231\). The starting point and angle on the true moving disk are \((d_\nu(B),\nu P_B)\), \(\theta=\arcsin(\nu k/\sqrt{1+k^2})\). The rigid lower equator ends at \((X_e,P_B+k(\delta+r)-2.76+T(\lambda))\) with tangent vertically down. The two **required** displacement components of the arclength-\(L\) plane curve are
\[
 X=X_e-d_\nu(B),\qquad
 Z=-2.2672+T(\lambda)+(1-\nu)P_B .                                 \tag{2}
\]
At both ends the spatial curvature of the incoming cylinder generator vanishes. This follows at the bottom from the sixth-order stop of (1) before the vertical interval. The top rim is planar here in all phases.

## Radius reservation and two real moments

We construct a plane curve with tangent angle first rising from \(\theta\) to a selectable \(h\in[\theta,\pi/2)\), and then decreasing to \(-\pi/2\). The rising leg may have zero length. Reserve arclength \(a\,|d\vartheta|\) on both legs with \(a=.52\), so the true transverse curvature magnitude never exceeds \(1/a\). The mandatory length, horizontal and vertical components are respectively
\[
 a(\pi/2-\theta+2h),\quad X_m=a(1-\sin\theta+2\sin h),\quad
 Z_m=a(\cos\theta-2\cos h).
\]
Set \(M=L-a(\pi/2-\theta+2h),\ U=X-X_m\). The remaining positive mass can be placed on the descending leg, whose allowed tangents are all \((\cos\vartheta,\sin\vartheta)\) for \(-\pi/2\le\vartheta\le h\). For \(0<U<M\) their exact open convex moment region at that horizontal coordinate is
\[
 Z_m-\sqrt{M^2-U^2}<Z<
 \min\{Z_m+\sqrt{M^2-U^2},\
          Z_m-M+U\tan(\pi/4+h/2)\}.                               \tag{3}
\]
Indeed, the closed convex hull is the portion of the unit disk bounded by that arc and the chord from \((0,-1)\) to \((\cos h,\sin h)\). At \(h=\pi/2\) the last upper bound is interpreted as \(+\infty\) for \(U>0\). This calculation uses angular arclength density, not a point set of trial tangents.

Here is a uniform physical verification for (2). At every phase and both axes,
\(1.572<X<2.531,\ .122<\theta<.637\); the bounds follow by integrating the real \(f',h'\), using \(p=0\) up to 1.25 and their bounds \(.836<f'\le1,\ 1\le h'<1.04\). Throughout the full trial interval for \(h\),
\[
 X_m\le a(3-\sin\theta)<1.497,\quad
 X_m+M\ge L+a(3-3\pi/2+\theta-\sin\theta)>2.612.
\]
For the last bound use monotonicity of \(\sin h-h\). Consequently \(0<U<M\) everywhere with strict uniform margins.

The lower disk bound in (3) is already below the required \(Z\) at \(h=\theta\). Details for the potentially limiting \(x\) side are as follows. If \(\lambda\le1.6\), then \(f'>.936,\ X<2.061,\ U<1.402,\ M>2.453,\ a\cos\theta>.468\), so that lower bound is \(<-2.47\), while \(Z_x\ge-2.2672\). If \(\lambda\ge1.6\), one has \(\sin\theta>.431,\ U<1.788,\ M>2.354,\ a\cos\theta>.418\); the lower bound is \(<-1.94\), while \(Z_x\ge-2.2672+.669(.6)>-1.866\). On the \(y\) side \(X\le1.76,\ U<1.177,\ M>2.543,\ a\cos\theta>.500\), giving a lower bound \(<-2.74<Z_y\). At the *other* test endpoint \(h=\pi/2\), the upper disk value \(Z_m+\sqrt{M^2-U^2}\) exceeds the desired \(Z\) throughout. It is positive on the \(x\) side, whereas \(Z_x<0\). On the \(y\) side \(M>1.116,\ U<.342,\ Z_m>.500\), so it exceeds 1.55, whereas \(Z_y<.69\). Only strict inequalities on the physical inputs enter.

For completeness these two endpoint tests give a continuous **simultaneous** choice in (3). As \(h\) increases the lower disk value strictly increases, and the upper disk value is nonincreasing:
\[
  (Z_m\mp\sqrt{M^2-U^2})'
       =2a\left[\sin h\ \pm {M-U\cos h\over\sqrt{M^2-U^2}}\right] .
\]
The second observation follows from
\(M-U\cos h\ge\sin h\sqrt{M^2-U^2}\).
The chord value has strictly positive derivative
\(U\sec^2(\pi/4+h/2)/2\); the remaining derivatives cancel. At every \(0<U<M\) the chord is strictly above the *lower* disk value. If the chord at \(h=\theta\) is already above \(Z\) with a selected small margin, use \(h=\theta\). Otherwise increase \(h\) to the unique value setting that chord to \(Z+\epsilon\). With \(\epsilon=0\) the lower disk is strictly below the target at this crossing, as it also is in the starting case. The upper disk stays above the target by its endpoint bound. By continuity and compactness one common sufficiently small \(\epsilon>0\) works for both axes and all phases with all three inequalities strict. The selected \(h(\lambda)\) is continuous, and stays strictly below \(\pi/2\) by a uniform margin. At \(\lambda=1\) it is the native \(h=\theta\). Indeed the initial physical turn is clockwise from \(\theta\) to \(-\pi/2\), its distributed curvature has magnitude at most \(1.151^3/1.75<.872\), and its descending angular measure after the \(a\)-reservation has positive mass on every internal subarc. Its moment thus lies strictly below the starting chord. This verifies the endpoint selection on the *actual* new initial curve.

## Real clamped arclength maps, including the start of the path

The interior inequalities have uniform slack. Use this to insert a uniformly small arclength measure on the increasing leg fixing its endpoint curvature, plus a similar measure on the decreasing leg. Explicitly, on an increasing leg of width \(b=h-\theta>0\), add to the mandatory density the positive term
\[
    \eta b^{-1/2}\,[v(1-v)]^{-1/2},\qquad v=(\vartheta-\theta)/b .
\]
Its total mass is \(\pi\eta\sqrt b\), and its inverse density is uniformly \(O(\sqrt b/\eta)\) as this leg disappears. On the decreasing leg add \(\eta[v(1-v)]^{-1/2}\) in its affine normalized angular coordinate. These terms give vanishing physical curvature at both ends of each leg and at the peak where the turn reverses. Add small straight dwells of length \(\eta\) at the very start and end, if desired; in particular retain a straight down-going end. All changes in length and both Cartesian moments are \(O(\eta)\) uniformly. Take \(\eta>0\) small enough that the remaining target, after these **actual** reservations, stays in the strict convex moment interior of the descending leg. We can in addition arrange that the length of the extra increasing-leg rounding and the initial dwell together are \(<.05\).

To realize the two remaining moments smoothly in the spatial longitudinal variable, use strictly positive density \(M_1 e^{b_1\cos\vartheta+b_2\sin\vartheta}/Z(b)\) on that leg, where \(M_1\) is the actual remaining length. The log partition minus \(b\cdot m\), \(m\) the target mean, is coercive: a uniform open subarc near each supporting extremum has projected value strictly above that of the interior target, using compactness of the unit directions. Its Hessian is the covariance of the physical circular arc, strictly positive definite in both directions. This proves existence and uniqueness of the tilt and continuity under our compact phase perturbations of the arc and moment. Thus the resulting **entire** positive arclength measure has precisely \(L,X,Z\) as its three integrals against \(1,\cos\vartheta,\sin\vartheta\). Invert its accumulated length separately on the two monotone legs, use the constant angle on dwells, and integrate its unit tangent in real arclength. The resulting plane curve is \(C^2\), starts and ends at the points (2) with the stipulated tangent and zero second derivative, and satisfies \(|\gamma''|\le1/.52\). At the birth of the rising leg its whole second derivative tends to zero by the \(b^{-1/2}\) term. Elsewhere the inverse density on each open angular leg is continuous, extending by zero at its endpoints; the endpoint divergence and the positive lower bound on physical density make inversion continuous also in the spatial \(C^2\) norm. Each curve is horizontally monotone, strictly so off its straight down-going end, since \(h<\pi/2\).

This chosen density at \(\lambda=1\) need not equal the native density of (1). To start the family at the *exact original* position, first hold \(\lambda=1,T=0\) and take convex combinations of the original descending arclength measure and the chosen \(\lambda=1\) descending measure, including the actual endpoint atoms. They have identical three moments, identical endpoint angles, and both dominate \(a\,|d\vartheta|\). The original distributed density is smooth and positive on the interior of the angular turn, diverges at both ends by the sixth-order stop of (1), and its terminal atom is the actual vertical interval of length one. The chosen density also diverges at both ends. Inverse densities of all convex combinations thus tend uniformly to zero there, and on compact interior angular intervals they depend continuously on phase. Inverting length, including the continuous lengths of the atoms, gives strong spatial \(C^2\) continuity from the original embedded curve. Then run the full reciprocal stroke. This is a single phase path on one initial material sphere; the preliminary interval neither rescales \(g_*\) nor changes either true marked disk. The same clocks are used on opposite equal arms. A monotone rescaling of the resulting compact phase interval to \([0,\pi]\) is harmless.

Set the positive \(x\) return equal to \((\gamma_X(u),y,\gamma_Z(u))\) for every \(|y|\le1.25\), reflect its horizontal coordinate for the negative \(x\) side, and use the exchanged coordinates for the two \(y\) sides. This proves the three actual entries \(g_{uu}=1,\ g_{u y}=0,\ g_{yy}=1\), or their \(x\)-analogues, on the complete rectangles. They attach to the genuine moving upper material disk and the one translated lower original half with equality of positions, both first derivatives and all three second derivatives in common coordinates. In particular the curvature in the generating coordinate vanishes at the two joins and the other two second derivatives there are the derivatives of the same actual straight extrusion. Every intermediate \(\lambda\) and the initial reshaping interval have these properties.

The four strips are individually embedded and disjoint from each other's interiors by their outward horizontal ranges and the distinct flat guards. They are outside the upper octagonal sheet on the corresponding guard. They also miss the whole mast: its plane footprint has horizontal coordinates between \(2.097\) and \(1.04(3.35+1.085)<4.62\); the two horizontal components of its upward axis are nonpositive and have magnitudes respectively \(<.597\) and \(<.28\). With \(0\le h_{\rm mast}<10.8+.565\), the first coordinate stays above \(-4.70\), and the second above \(-1.09\), whereas the guards require \(|X|>5.17\) or \(|Y|\ge5.95\). They also clear the rigid lower face of the corresponding side before meeting its actual end. On the descending leg the upper \(z\) as a graph of the outward coordinate is concave, while the true lower-branch graph \(P(x)+z_b(x)+T\) is convex (use the interchanged coordinates on a \(y\) guard). Below \(B\) use the lower flat graph instead. On the ascending leg \(\gamma_Z\) does not decrease. For an \(x\) side its initial height already exceeds the end height since \(Z_x<0\); the lower graph is increasing up to that end. For a \(y\) side the increasing leg has horizontal span at most \(a(1-\sin\theta)+.05<.57\) since only the reserved angular density, tiny endpoint smoothing and the initial dwell occur on it. Its outward coordinate is at most \(B+.04(B-A)+.57<6.71\). On \([B,X_e]\) convexity bounds the rigid lower graph by the chord
\[
 P_B-4.52+T+(1+k)(x-B).
\]
For \(x\le6.71\) this is \(<0\), whereas the ascending leg starts at positive height \(P_B/\lambda\). Therefore in both cases the descending leg starts above the lower graph and ends on it or at its straight vertical continuation. Concavity of the difference gives strict interior separation to that endpoint. The four strips have true principal magnitudes \(0,|\gamma''|\le1/.52\). Their horizontal monotonicity and this check concern the real ruled rectangles, without extrapolating their normal ball estimates to a future completion of the remaining angular sectors.

## Size of the new *initial* body and its visible point

The initial housing has horizontal radius \(R_B<8.21\) as in R1088; its unsheared height range is 4.52. Reusing the even graph bound at \(\lambda=1\) gives squared housing diameter at most
\[
                4R_B^2+4.52^2/(1-2k^2)<17.15^2 .
\]
We check the cross-distance to the mast at this actual increased thickness. The center of the initial top crown has radius \(<.77\) and height \(<11.06\), and its positive-normal crown is within .565 of that center. For a housing point of radius \(\rho\le\sqrt2L_p\) use the bound \((\rho+.77)^2+15.58^2\) on squared center distance. For \(\rho\ge\sqrt2L_p\), the original growth of \(P\) gives
\[
 S_1\ge k(\sqrt{\rho^2-L_p^2}-L_p)+.1064 .
\]
At least one coordinate reaches \(L_p\); if both exceed it their sum is minimized at fixed radius when the smaller equals \(L_p\), and counting only one copy of \(P(L_p)\) is safe. The squared center distance is then at most
\[
 (\rho+.77)^2+
 [\,15.58-.1064+k L_p-k\sqrt{\rho^2-L_p^2}\,]^2.
\]
The expression is convex in \(\rho\) on this interval after expansion, since the coefficient of \(-\sqrt{\rho^2-L_p^2}\) is positive and the square root is concave. At both endpoints \(\sqrt2L_p,8.21\), center distance plus .565 is \(<17.10\). The shaft follows by convexity along its centerline from its base to the crown center. The base has horizontal radius \(<4.74\), height \(<1.01\), and all foot points are within 1.21 of it; the earlier base bound with the new lower height is \(<\sqrt{(8.21+4.74)^2+5.54^2}+1.21<15.4\). This proves \(D_0<17.15\) before tiny marks; take them sufficiently small for \(D_0<17.16\).

The original closed reference has reach at least .52 before the bumps. Indeed the unsheared normal is from the convex parallel body with principal bound \(1/1.75\) and global chord-normal Lipschitz constant \(1/1.75\). The initial shear has gradient \(G_0=\sqrt2k<.397\), maximum singular bound \(M_0=(\sqrt{4+G_0^2}+G_0)/2<1.219\) as does its inverse, and Hessian norm \(<.469\). On a true sheared tangent, the original second form and shear Hessian give shape bound
\[
        M_0^3/1.75+M_0^2(.469)<1.75<1/.52 .
\]
The orientation-independent estimate follows by transforming the old normal and dividing by the squared real tangent norm. The mast principal bound remains \(1/.525<1/.52\). For two housing points within 1.04 the old normals differ by at most \(M_0(1.04)/1.75<.73\); transformed opposites would require old-normal discrepancy \(\ge2/\sqrt{1+G_0^2}>1.85\), by the common-vertical-component calculation of R1088. For a mast point \(p=c+w+h n\) and a housing point within 1.04, its graph gap satisfies \(h(n_z-G_0|n_{xy}|)\le1.04\sqrt{1+G_0^2}\), hence \(h<1.44\) at the initial tilt \(n_z=1/\sqrt{1+2k^2},\,|n_{xy}|=G_0/\sqrt{1+2k^2}\). Its projection is therefore inside the coordinate-monotone plateau polygon and the nearby housing projection has both coordinates positive (the footprint has both coordinates at least 2.265 before the tilt shift). A lower or horizontal preshear normal would force a larger distance by its old height \(\le-1.75\). For an upper preshear normal use the support point of the seed at the mast projection and the same seed height: \(|\nu_{xy}|\le 1.04/1.75<.595,\ \nu_z>.803\). The transformed normal has positive dot with the mast axis since
\(\nu_z(1+g(q)\cdot g_i)-\nu_{xy}\cdot g_i>.803-.595(.397)>0\).
Two opposed mast normals require opposite shaft points more than 1.108 apart. These checks exclude all short opposite pairs, so the R1088 two-sided tube criterion applies to the **whole reference**. The fixed small floor marks can retain true initial reach .517, greater than \(.03(17.16)\), by compact \(C^2\) stability on the strictly interior normal strip.

The actual terminal mast support point of R1088 has height \(>7.8\) and horizontal \(e=(-1,1,0)/\sqrt2\) separation \(>3.58\) from the entire initial shaft and crown. The initial upper bound \(z<3.26\) for the housing and \(z<2.63\) for the foot is unchanged by deepening (1). Thus for *any* completion retaining this moving upper disk and this initial shell, its terminal point has distance \(>3.57>.2D_0\) from the entire initial image, using sufficiently small static marks. The fixed open grip has diameter \(2.5\sqrt2>.2D_0\). If a completion has no extra sites with the four floor-mark exponents, every reflection-allowed congruence between its endpoint images would have to be the translation \(T(2.2)e_z=2.28e_z\), by their individual identification and affine independence. The same horizontal support gap and the height \(3.26+2.28<7.8\) then exclude that translation. This last conclusion is conditional on the spatial regularity of the completing pieces.

The announced full-width exact returns cover four complete rectangles, the two actual marked disks and the rigid lower half on one new material reference. The p-varying upper saddles, diagonal facets, and rounded corner sectors between them still need the three original Gram coefficients and true joint return. In particular the all-phase two-sided reach of a *completed* closed surface, including cross-pairs at those sectors and the new upper strips, remains an independent condition. No global numerical error or complete flex follows from the four plane-curve constructions.
