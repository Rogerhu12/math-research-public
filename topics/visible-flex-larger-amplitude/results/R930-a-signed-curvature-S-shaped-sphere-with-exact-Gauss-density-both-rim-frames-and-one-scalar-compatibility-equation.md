# R930. A closed S-shaped input with signed Gauss area on every shoulder, both true rim frames and one scalar compatibility equation

This sphere changes the original fixed metric of R920. Its four active shoulders have both signs of intrinsic curvature. The two real developable cap disks and the real planar-directrix middle move through the whole phase with a common end shortening greater than \(6.73>.2D_0\). The initial entire sphere has radius at least 1 and \(D_0<32.70\). A first full-sphere map realizes those data with all seam two-jets, the exact transverse speed and the actual held-image displacement. We separately construct a normal map on every full material shoulder with the pointwise original signed Gauss area, the true two boundary normals and their prescribed derivatives. Radially parallel transported frames meet both true rim frames exactly. A single scalar condition on these normal maps suffices for a common Cartesian isometry, including the actual positions and periods. Its full linearization along area-preserving controls is explicit. The condition has not yet been solved, and the two constructions are not asserted to give the same interior field before it is solved.

## Fixed plane section, complete material and exact boundary motion

Use right-handed world coordinates \((x,Y,z)\). On an upper main section write its tangent in increasing horizontal direction as \((\cos\theta,0,\sin\theta)\), its inward planar normal \(j=(\sin\theta,0,-\cos\theta)\), and its original plane arclength as \(s\). Reflect in \(z\) for the lower branch. The original horizontal material coordinate of the middle is written \(x\); at shoulder depth \(u\) its true original abscissa is \(X=x+d(u)\sin\theta\). Let \(B=.025,\ Z=7.6\). For the original radial profile use the R915 stopped quarter, now with \(U=6.7,\ \rho_0=1.02,\ e_0=10^{-6},\ \epsilon=.008,\ L=U+\rho_0\pi/2+e_0\). Thus \(p_r'=\cos\alpha,\ d'=\sin\alpha\), both integrals start at zero, and
\(\alpha=\epsilon S_5(u/L)+(1-2\epsilon/\pi)\alpha_{\rho_0}((u-U)_+)\).
The quarter angle \(\alpha_{\rho_0}\) starts at zero, has slope \(1/\rho_0\) except for the first and last \(e_0\) intervals, where its slope is respectively the increasing and decreasing \(S_5\) times \(1/\rho_0\). Its final value is \(\pi/2\). Here \(S_5(v)=10v^3-15v^4+6v^5\). In particular \(\alpha'(0)=\alpha'(L)=0,\ 0<\alpha'<1\) in the open interval. Elementary comparison on the shallow and quarter pieces gives
\[
              7.70<p=p_r(L)<7.74,\qquad 1<d_L=d(L)<1.09 .           \tag{1}
\]
For example the shallow \(p\) lies between \(U\cos(.008)\) and \(U\), its depth is less than \(U\sin(.008)\). On the quarter the angle differs from the sharp linear quarter by at most \(.008+2e_0/\rho_0\), so the error in either integral relative to \(1.02\) is below .013. These estimates also give (1)'s strict lower depth bound.

The following prescriptions fix a unique finite list of angular functions, with no dependence on any mesh. A stopped linear clock on an interval of length \(D\) goes from zero to one with derivative \(1/[D(1-\delta)]\) except for its first and last \(\delta D\), where the derivative is multiplied by the respective increasing and decreasing \(S_5\); \(\delta=.001\). Denote its value by \(S_D\). In the right half, from the center outward, use one main positive lobe \(0\to q_i=.30\to q_o=.40\to q_i\to0\), followed by a small-amplitude negative lobe \(0\to-.72\to0\). Reflect the horizontal material coordinate and change the signs of all angles for the left half. On the main lobe set
\[
   P_m(q)=1.40\, S_5(\min(q/.26,1)),\qquad 0\le q\le .40 .
\]
On each \(0\leftrightarrow q_i\) ramp run the ideal horizontal length \(1.16(q+P_m(q))\) forward or backward with the stopped clock on a true horizontal width \(D_r=1.16(.30+1.40)/.999<1.975\). The two remaining ramps \(q_i\leftrightarrow q_o\), each of true horizontal width \(1.45\), use \(q=q_i+(q_o-q_i)S_5\) of the normalized abscissa, forward and backward. Thus \(P_m=1.40\) on an interval of length at least \(2.90\), while the *original* \(\theta\) still varies on both its halves. The full main lobe has horizontal width \(X_m=2D_r+2.90<6.85\).

On the small outer lobe define \(P_b(q)=.003 S_5(\min(q/.65,1))\). Prescribe the original arclength of the increasing absolute angle \(0\to.72\) as \(D_b=1.16(.72)/.999<.837\), then give its decreasing return to zero true arclength \(3.50\). Use \(.72 S_D\) and its reverse on those two pieces; integrate \(dx=\cos\theta\,ds\). This lobe has horizontal width below 4.00 and original unsigned vertical displacement between 1.45 and 1.53. Indeed each piece integrates a bounded function of \(q\) against arclength differing from the uniform angular traversal averaged over the piece length by at most \(2\delta D\) in these two integrals. The ideals are \(D\sin(.72)/.72\) and \(D(1-\cos(.72))/.72\). The displayed bounds allow both errors. Put an extra horizontal straight guard of width .02 on either exterior end. Hence the right end of the long graph is \(X_e<10.87\). Set the original upper height at that end to \(Z\) and integrate \(dz/dx=\tan\theta\). It returns to \(Z\) at the left end by the odd angles. The full right chamber comprises a clockwise quarter of turning radius 1.25 with \(10^{-5}\) start/end easings as above from tangent angle zero to \(-\pi/2\), the true vertical spine and the reflected quarter on the lower arm. The spine extends between the actual two endpoints, which stay on opposite sides of \(z=0\). Reflect at the left end to close the plane section. There are no corners at the stopped joins.

Use \(P(\theta)=\operatorname{sgn}(\theta)P_m(|\theta|)\) on the main lobes and the signed \(P_b\) on the two small ones. The value is zero in the angular guards. Near every physical zero, \(P=O(\theta^3),\ P'=O(\theta^2)\), and \(P\ne0\) for every nonzero lobe angle. For \(0\le\tau\le1\) prescribe the signed current angle by
\[
  \cos\theta_\tau=\cos\theta\cos(\tau P(\theta)),\qquad
                  \operatorname{sgn}\theta_\tau=\operatorname{sgn}\theta.
\]
At a zero this is a \(C^2\) odd continuation with \(\theta_\tau=\theta+O(\tau^2\theta^5)\), by the sine half-angle formula. Choose the actual time \(\tau=S_5(t/.9)\) clamped at 0 and 1. Right-normalize the position and integrate the unit tangent in the same original arclength. The middle surface is the extrusion of this true closed section over \(|Y|\le B\), with the actual left chamber translated by its end shortening and the right fixed. The two longitudinal end heights stay \(Z\) by symmetry. On the central long graph its projected abscissa is \(f_m(x)\) with \(f_m'=\cos(\tau P)\).

The real cap boundary label is \(E(x)=x+d_L\sin\theta(x)\). It is strictly increasing since \(dE/ds=H_L\cos\theta,\ H=1+d(u)\theta_s>0\). Indeed on the fast main ramps \(dX\ge1.16(|d\theta|+|dP|)\), and on the \(1.45\) plateaus the angular rate is at most \(1.875(.10)/1.45\). The small fast arclength rate is at most \(1/1.16\), the slow less than .207. Thus \(|\theta_s|\le1/1.16\). The two cap disks are the actual planar domains inside the original inward outline at \(d_L\). On their full material coordinates \((X,z)\) use
\[
   (X,z)\longmapsto(f_c(X),\ \sigma[B+p-G_c(X)],\ z),\qquad
   (f_c',-G_c')=(\cos\Phi,\sin\Phi),\quad
              \Phi(E(x))=\tau P(\theta(x)),\quad \sigma=\pm1 .
                                                                    \tag{2}
\]
Use \(f_c(X)=X,\ G_c(X)=0\) in the right exterior; on the left continue with the true terminal constants. On each lobe both common endpoints have \(\theta=0\). Any integrand \(h(\theta)\) therefore satisfies \(\int h(\theta)dE=\int h(\theta)dx+d_L\int h(\theta)d\sin\theta=\int h(\theta)dx\) over the full lobe. This holds separately on each small and main lobe, regardless of the two traversal speeds. It gives exactly the true common total shortening for \(f_c,f_m\), and symmetry gives \(G_c=0\) beyond the entire pulse at either end. Both complete disks are isometric. Their true caps are evaluated at \(E(x)\) on the radial boundary, including where the angular speed or its sign changes.

In the main lobes, \(|\Phi_E|\le1\) by \(dX\ge1.16(|d\theta|+|dP|)\) and \(d_L<1.09\); the plateau has \(\Phi_E=0\). On the small lobes \(|P'(\theta)|\le .003(1.875)/.65<.0087\), \(dE/ds\ge\cos(.72)(1-d_L/1.16)>.044\), so the same curvature bound holds. On the middle, changing angles of a unit vector successively by \(\theta\) and \(\tau P\) gives \(|d\theta_\tau|\le |d\theta|+|dP|\) (or differentiate the displayed cosine relation). Thus \(|(\theta_\tau)_s|\le1/1.16\) on the main ramps, and the small fast lobe has bound \((1+.0087)/1.16<.871\). These bounds leave \(d_L|(\theta_\tau)_s|<1\). Everywhere the longitudinal graph remains a graph with positive horizontal velocity; \(|\theta_\tau|<\pi/2\).

## Radius of the original sphere, displacement and compatible full transverse transfers

At terminal phase the common full horizontal translation of the left chamber is at least
\[
 \Delta\ge 4(1.16)(1.40-\sin1.40)+2(2.90)(1-\cos1.40)>6.73 .       \tag{3}
\]
Only the four main ramps and their two real plateaus are counted. Within one main lobe its full integral of unsigned transverse cap slope against \(dE\) equals the integral against \(dx\) as proved above. Consequently it is below
\[
 2(1.16)\big[(1-\cos1.40)+.30\sin1.40\big]+2.90\sin1.40+.004
 <5.49 .
\]
Here the stopped-clock extra width on the two ramps costs less than .004. The full unsigned small lobe contributes less than .012 because its true horizontal width is below 4.00. In the right half the small lobe has negative slope and the main one positive; all partial integrals within either are monotone up to those endpoint values. Left reflection gives the same \(G_c(X)\). Hence \(-.012<G_c<5.49\), and \(p-G_c>2.21\) in both disks relative to either full middle boundary. The cap cylinders have signed normal radii at least 1 by positivity of their signed parallel multipliers and strict vertical ordering at fixed abscissa. Mixed pairs between the two caps and the middle allow the two full unit-center clearance by this axial separation. This statement excludes arbitrary new shoulder points.

The actual upper graph always remains strictly above \(1.6\). On a right main lobe its vertical slope has absolute value \(\sqrt{\tan^2\theta+\sin^2(\tau P)}<1.074\), while the negative small outer lobe first *raises* the inward-traversed upper section by at least its original 1.45. Thus \(Z+1.45-6.85(1.074)>1.69\). The opposite half and lower graph are the reflected ones. On the small lobe the upper height is at most \(Z+1.53+.013\), including the possible change in its small slope. At zero phase all section points have plane distance from the origin below 14.36: on the long graph \(|x|<10.87,\ |z|\le7.6+1.53\); on the exterior quarter and spine \(|x|<10.87+1.251,\ |z|\le7.6\). The initial original cap domain and inward offsets lie inside that original plane outline. The entire material therefore has
\[
            D_0\le2\sqrt{14.36^2+(B+7.74)^2}<32.70,\qquad .03D_0<1 .
                                                                    \tag{4}
\]

For clarity the initial signed-radius argument uses the actual simple outline. On the upper and lower long graphs every signed parallel at material depth \(-1<v\le d_L\) has positive tangent multiplier \(1+v\theta_s\). Each is still a graph, and at fixed horizontal abscissa the successive upper depths are strictly ordered in vertical coordinate, by the normal component or the derivative \(-1/\cos\theta\) on the upper graph. The two graph families are separated by the preceding altitude bound even at the full inward depth. The guards have tangent horizontal, so their horizontal endpoints are the same at each signed depth. The true right quarter has the appropriate strictly ordered normal levels: its signed multipliers are positive since its turning radius exceeds \(d_L\), it remains horizontally monotone up to its vertical tangent, and the axial end part of the upper quarter lies above its end-spine joining height, the lower below the reflected one. At that vertical spine the parallel extrema are strictly ordered horizontally. Gluing in the true open straight guards and reflecting gives disjoint nested signed levels on the closed section for this entire depth range. This proves simplicity and inclusion of the inward regions used in (4). It applies with the same argument also to the current middle outline using its stated curvatures, heights and true end translations.

On the initial sphere the shoulder is \(\Gamma_0+d j+\sigma(B+p_r)e_Y\). Its signed offset of size \(h\) has plane depth \(d-h\cos\alpha\) and signed axial coordinate \(B+p_r+h\sin\alpha\). For \(|h|<1\) the latter is strictly increasing through the open quarter with derivative \(\cos\alpha(1+h\alpha')>0\). Its plane depths lie between \(-1\) and \(d_L\) since \((d+\cos\alpha)'=\sin\alpha(1-\alpha')\ge0\). At fixed axial coordinate the derivative of its plane depth with respect to \(h\) is \(-1/\cos\alpha<0\) in the open quarter; this includes the middle by its constant depth convention. The upper cap levels are planes at the respective axial extrema \(B+p+h\), bounded by the real plane outline at \(d_L\); the lower levels are their reflections. Ordering of the true section depths just proved, together with ordering of those axial extrema, gives disjoint nested closed surface offsets (the cap interior lies on the bounded side of its limiting outline). The continuous two-jets match across the stopped radial seams. Every nearest point to a compact smooth embedded surface is normal to it, so this injective open tube gives actual initial reach at least 1, with both signed ball comparisons. The actual right cap and chamber contain a pointwise fixed open grip of diameter greater than 15, for example by taking points near the two signed axial cap edges inside their common undeformed chamber and connecting them in the open rigid part. Relative to (4) this grip exceeds the required fraction.

On an original positive-side fixed-\(X\) shoulder curve the axial and vertical velocities are \(c_0=\cos\alpha,\ b_0=-\sin\alpha\sec\theta_{\rm foot}\). The new endpoint chord in horizontal, signed axial and upper vertical coordinates is
\[
       D=(f_c(X)-f_m(X),\ p-G_c(X),\ A(X)-d_X),\quad
 d_X=\int_0^L\sin\alpha\sec\theta_{\rm foot}\,du,\quad
 A=z_0(X)-z_\tau(X).
\]
One has \(d_X\le1.09\sec(.72)<1.46\). Define \(G_m=\int_X^{X_e}\sin(\tau P(\theta))dx\) and \(M=\int_X^{X_e}(1-\cos(\tau P))dx\). On the half under consideration \(A\ge-.012\), and \(A\le G_m+.012\), since the positive main slope increase per \(dx\) is at most \(\sin(\tau P)\), and the whole negative small lobe costs less than .012. The same bounds hold by reflection. The monotone map \(E\) sends each whole lobe onto the *same* interval in horizontal coordinates. For \(X\) in a main lobe, \(\bar x=E^{-1}(X)\) gives \(|X-\bar x|\le d_L\sin(.40)\). On the positive right main lobe \(\bar x\le X\), and
\(G_c(X)=G_m(\bar x)-d_L\int_0^{\theta(\bar x)}\sin(\tau P)\,d\sin\theta\).
Thus \(G_m(X)-G_c(X)<.425\). The companion formula with \(1-\cos(\tau P)\) bounds \(|f_c-f_m|\) by \(2d_L\sin(.40)(1-\cos1.40)<.72\). On a small lobe both full unsigned axial displacements are below .012 and both longitudinal partial shortenings below .001; the same relaxed bounds hold. In particular \(-.012<A\le G_c+.437\).

The squared chord change from \(D_0=(0,p,-d_X)\), here using \(D_0\) locally only for this chord, is
\[
 (f_c-f_m)^2+A(A-2d_X)-G_c(2p-G_c).
\]
It is below 1.1 at all phases. For \(A<0\) its second term is below .036 and for \(G_c<0\) the last term is below .187. If \(A\ge0,G_c\ge0\), combine \(A^2\le(G_c+.437)^2\) with \(G_c+.437<p\); if \(A\ge0,G_c<0\) simply use \(A\le.437\). For the original fixed-\(X\) physical curve on \(0\le u\le U\) the absolute vertical component of the unit tangent is below \(\tan(.008)\sec(.72)<.011\). On the last .45 of the curve it exceeds .89 since \(\alpha(L-z)\ge\pi/2-z\) and \(\sec\theta\ge1\). The original arclength density is at least one. Integrating the squared difference of these two tangents over the two disjoint ranges gives \(\ell^2-|D_0|^2>6.7(.45)(.89-.011)^2>2.32\). This proves a strict length margin for both endpoint components and the third horizontal one at every fixed \(X,\tau\).

Use the clamped three-dimensional physical shooting of R921 with this actual margin and these actual data. In original arclength write the original direction as \((b,c)\), \(b=(0,b_z)\) transverse to the axial direction, and choose \(w=c h(u)\) with smooth \(0<h\le1\) in the interior, \(h=1\) away from the first/last .025 and \(h=h'=0\) at both ends. Normalize \((b+w a,\ c-w+\rho w)\). The convex integral of its norm difference divided by \(w\), minus \((a,\rho)\cdot D\), is coercive by \(\ell>|D|\). Its minimizing axial parameter is strictly positive. Here are the actual bounds for that last point. On the shallow bulk through \(U+.50\) the original ratio \(b_z/c=-\tan\alpha\sec\theta_{\rm foot}\) is strictly decreasing wherever the bulk weight is one. The logarithmic derivative is at least \(\alpha'/(\sin\alpha\cos\alpha)-|\theta_s|\sin\alpha\tan^2\theta/H\), from the true fixed-\(X\) inverse. On \(u\le U+e_0\), \(H>.95,\ \sin\alpha<.00801\), so the second term is below .006. The first is greater than .03: use the shallow \(S_5\), \(S_5'/S_5=30(1-v)^2/[v(10-15v+6v^2)]\) with \(u/L<.81\), retaining the positive term from the easing. For example on \(v\le.6\) the bound after division by \(L\) exceeds .09 by \(10-15v+6v^2\le10\), and on \(.6\le v\le.81\) use \(10-15v+6v^2\le3.16\) to obtain a lower bound above .05. The initial easing changes the shallow angle by less than \(10^{-6}\) there. On \(U+e_0\le u\le U+.50\) one has \(\alpha'>.97,\ \sin\alpha<.50,\ d<.306,\ H>.73\), so the second term is below .47, the first exceeds .97. The original arclength outside this non-atomic bulk is at most
\[
 .025\sec(.72)+[\,7.74-6.7\cos(.008)-.50\cos(.51)\,]
                   +1.09\sec(.72)<2.11< p-G_c .
\]
At \(\rho=0\) the one-sided axial derivative of the integrated norm is zero on the bulk except at possible vector zeroes, which have measure zero by this strict ratio monotonicity. Elsewhere it is at most one per arclength. Thus the objective's right derivative in \(\rho\) there is strictly negative for every fixed \(a\), proving the claim. At \(\rho>0\) the normalized direction is regular, and its integrated Hessian is positive definite since the varying shallow directions cannot all be parallel. The unique minimizer and its two required longitudinal derivatives depend continuously on the true data and the phase, also at zero when \((a,\rho)=(0,1)\). This is precisely the finite-dimensional strictly convex argument of R921, now with these endpoints. It supplies all three genuine endpoint displacements and exactly the original fixed-\(X\) speed. It uses \(w=w_u=0\) at the two radial ends for the true transverse jets; the common endpoint positions and the given velocity there give the angular and mixed jets as in R921. The two signed sides, lower reflection and rigid end chambers therefore form one \(C^2\)-continuous family of maps of this fixed sphere.

Since the horizontal velocity in each shot is of the sign of \(a_x\), every such curve stays between its real longitudinal endpoints, for either sign of \(f_c-f_m\). Both boundary maps are increasing, both left and right chambers have their actual common translations, and the leftmost original point is in the left chamber. Its terminal distance from the entire moved image is at least (3), giving the required held displacement on this field. Unmarked shape separation follows from two actual terminal cap planes at unoriented angle 1.40, supplied by a cap plateau and a rigid cap patch. All open plane directions on the original surface have normals among the three coordinate lines: the middle has only the true straight guards and vertical spines, the caps are planar, and the other open pieces have at least one curved direction. In particular the angular peak intervals have genuinely varying \(\theta\). This set has no pair with that angle. Equality of images even after reflection is impossible; compactness modulo bounded translations gives strictly positive shape distance. The entire new shoulder reach and the other two interior Grams of this shooting field are independent questions.

## A normal map paying the whole signed Gauss area

Work on the upper positive-side shoulder with increasing original \(s\), \(T=F_u,\ E_f=F_s/H,\ N=E_f\times T\); \(E_f\) denotes a unit frame vector distinct from the cap abscissa \(E(x)\). Its original true normal is
\[
         (-\sin\theta\cos\alpha,\ \sin\alpha,\ \cos\theta\cos\alpha).
\]
The required original signed spherical-area density is \(-H_{uu}=-\theta_s\cos\alpha\,\alpha'\), with respect to \(ds\,du\), for this orientation. The signed measure changes sign on real open patches of each S-shaped arm. On every side the genuine middle and cap require normals
\[
  N(s,0)=(-\sin\theta_\tau,0,\cos\theta_\tau),\qquad
  N(s,L)=(-\sin(\tau P),\cos(\tau P),0).                            \tag{5}
\]
The relevant cap tilt here is exactly at \(E(x(s))\). We first pay both values and the full intrinsic density and then correct the true radial derivative at the cap.

Within one lobe regard \(q=\theta\) as a signed auxiliary angle and use coordinates
\[
 {\cal N}(X_*,w)=(-X_*,\sqrt{1-X_*^2}\sin w,\
                          \sqrt{1-X_*^2}\cos w),\qquad 0\le w\le\pi/2 .
\]
Its oriented density is \(-dX_*\,dw\). On the original spherical sector the first coordinate function and its positive density are
\[
  X_0(q,w)=\frac{\sin q\cos w}{\sqrt{1-\sin^2q\sin^2w}},\quad
  d_0=\partial_qX_0=\frac{\cos q\cos w}{(1-\sin^2q\sin^2w)^{3/2}},
                   \quad \int_0^{\pi/2}d_0(q,w)\,dw=1 .             \tag{6}
\]
The integral follows by integrating \(X_0\) first: \(\int X_0\,dw=\arcsin(\sin q)=q\). The two prescribed first-coordinate boundary functions are \(x_m(q)=\sin\theta_\tau(q)\) and \(x_c(q)=\sin(\tau P(q))\). One has \(x_m'>0\) uniformly on the entire compact phase and lobe ranges, and \(x_c'\ge0\). Indeed for \(q>0\) the signed growth of both input angles gives
\(\sin\theta_\tau\,\theta_\tau'=\sin q\cos(\tau P)+\tau\cos q\sin(\tau P)P'>0\); \(\theta_\tau'(0)=1\). Reflection proves the negative side. Both functions are odd in \(q\) and \(x_m'(0)=1,\ x_c'(0)=0\).

Take fixed smooth cutoffs \(b_0,b_1\) between zero and one, supported in short disjoint \(w\)-intervals at the two ends and equal to one near their respective endpoints. Define
\[
 d(q,w)=d_0(q,w)\,[b_0(w)x_m'(q)/\cos q+(1-b_0(w))\,c(q)]
                           +b_1(w)x_c'(q),
\]
where the scalar \(c(q)\) is chosen so that \(\int d\,dw=1\). Explicitly
\[
 c(q)=\frac{1-(x_m'/\cos q)\int b_0d_0-x_c'\int b_1}
                   {1-\int b_0d_0}.
\]
The same cutoffs may be used for all lobes. Since all displayed data and their angular derivatives are bounded and \(|q|\le.72\), choosing the two widths sufficiently small gives \(c=1+O(\text{width})>0\) uniformly in phase. Set \(X_*(q,w)=\int_0^q d(q',w)dq'\). Its endpoints are exactly \(x_m(q),x_c(q)\). Everywhere \(|X_*|<1\) with a uniform margin: in the bottom window it is a convex combination of \(x_m\) and \(\sin q\) up to a uniform \(O(\text{width})\), since \(d_0/\cos q=1+O(w^2)\) there; in the upper window it is \(b_1 x_c+O(\text{width})\); elsewhere it differs from \(X_0\) by \(O(\text{width})\). The maxima \(\sup|x_m|,\sup|x_c|,\sup|\sin q|\) are each strictly below one. These fixed choices and any specified such smooth windows give the claimed construction; the original material metric does not depend on this auxiliary choice. At time zero \(d=d_0\) everywhere. At \(q=0\), \(d(0,w)=\cos w\) at all phases.

Determine \(w\) from \(\int_0^w d(q,y)\,dy=\sin\alpha(u)\). There is a unique \(0<w<\pi/2\) in the open radial interval because \(d>0\) there. The resulting \(N^0={\cal N}(X_*(\theta,w),w)\) has exactly the two values (5), and its oriented Jacobian is
\[
     (N^0_s\times N^0_u)\cdot N^0
          =-d(\theta,w)\theta_s w_u
          =-\theta_s\cos\alpha\,\alpha'=-H_{uu}.                    \tag{7}
\]
At zero it gives the actual original normal, as can also be seen by identifying the area primitive \(\sin\alpha\) in (6) on each original longitude. At a guard \(\theta=0\) it gives \(w=\alpha\) and the original radial normal arc, through the whole original radial length.

The first derivatives at the true radial ends require some care when \(x_c'\) vanishes. Near the upper end let \(v=\pi/2-w\). Uniformly there \(d\asymp v+x_c'\) and \(1-\sin\alpha\asymp v^2+v x_c'\). Hence \(\cos\alpha/d\) is bounded and \(w_u=O(\alpha')\to0\). For \(w_q\) differentiate the integral from \(w\) to \(\pi/2\) instead of the bottom primitive. Its integral of \(d_q\) is \(O(v^2+v|x_c''|)\). Dividing by \(d\) shows \(w_q\to0\) uniformly at the cap: for \(x_c'\) bounded below this is immediate, and where \(x_c'\) tends to zero so does \(x_c''\), uniformly by compactness since the smooth nonnegative derivative has zero derivative at each of its zeroes (including the stationary ends of each angular range and phase zero). Near \(w=0\) the denominator is bounded below. Thus there is \(C^1\) control in the true surface variables, uniform through phase zero. At a physical sign junction \(q=0\), (6) gives the common normal; the angular speed tends to zero at the stopped joins and the bounded \(q\)-derivatives imply the common first jet. In open nonconstant phases the \(\theta\)-derivative also extends at zero directly from \(x_m'=\cos q+O(q^4),\ x_c'=O(q^2)\). Piecewise smoothness on the open subcharts suffices in the identities below, with continuity across the joins.

At the actual cap the required derivative is \(N_u=N_s\tan\theta/H_L\). Indeed the true material-to-cap derivatives of its projected abscissa are \(X_u=\sin\theta\) and \(X_s=H_L\cos\theta\) there. The preliminary \(N^0_u\) is zero. To pay the true derivative, let \(b(s)\) be \(\tan\theta/H_L\) times an angular cutoff equal to one wherever \(P'\) is nonzero; taper it to zero in the already constant-angle intervals before the nonzero angular stops. This is possible because \(P_m\) has reached its plateau by .26, strictly before the .30 and .40 stops, and \(P_b\) by .65 before the .72 stop. No cutoff is made near an active zero-angle tip. At a flat zero-angle angular guard set \(b=0\). Near its one-sided stop \(b=O(\theta)\).

Use the signed density \(J_+=\theta_s a_r(u),\ a_r=\cos\alpha\,\alpha'\) and a material time-one flow. For \(\tau>0\) choose a narrow radial cutoff of width \(\delta_\tau=\delta_0\tau\), equal to one near the cap and zero away from that band, and put
\[
 B_\tau(u)=\chi_\tau(u)\int_L^u (v-L)a_r(v)\,dv,\qquad
 V^s=b(s)B_\tau'(u)/a_r(u),\qquad
 V^u=-[(\theta_s b)_s/\theta_s]\,B_\tau(u)/a_r(u).                  \tag{8}
\]
Take \(\delta_0\) smaller than the last true radial easing if desired, with a fixed rescaled smooth cutoff. On each sign region this is the Hamiltonian vector field of \(\theta_s b B_\tau\) for the area form \(J_+ds\,du\); in particular the full signed density is preserved, with its sign. At the radial end, \(a_r\) has a positive multiple of \((L-u)^5\) as its leading term because of the shallow cubic endpoint in \(\pi/2-\alpha\); hence \(B_\tau/a_r=O((L-u)^2)\), \(B_\tau'/a_r=u-L\) near the end. The apparent quotient at angular zeroes also extends: near nonzero angular stationary lines the field is identically zero; near each zero-angle stop \(\theta_s\) has a finite-order one-sided zero, \(\theta_{ss}/\theta_s=O(1/(s-s_0))\), whereas \(b=O(\theta)=O((s-s_0)^3)\) or smaller. The stopped profiles are one-sided analytic and give a \(C^1\) vector field across these lines with its radial component tending to zero with first derivative; inside a true flat guard set the field to zero. Its flow fixes every such zero line as a set. The rescaled radial cutoff gives uniformly bounded first derivatives in actual material coordinates, with \(V^s=O(\delta_\tau),\,V^u=O(\delta_\tau^2)\). Differentiate the fixed-point flow at \(u=L\): both boundary values are fixed, \(\partial_u\Phi_{\rm flow}^s=b,\ \partial_u\Phi_{\rm flow}^u=1\). Thus \(N=N^0\circ\Phi_{\rm flow}\) has (7) everywhere and its two cap derivatives are *both* the genuine required ones; where the angular cutoff is less than one the cap normal is already constant. The mouth and all rigid angular guards have their original prescribed radial derivatives. At \(\tau=0\) take the original normal itself. In the tapering band \(N^0_u\to0\) uniformly as \(\tau\to0\), and \(N^0_s\to0\) uniformly there as well since the limiting cap is constant and the preceding derivative bounds are uniform. The bounded derivatives of the flow and its identity outside this band give strong spatial \(C^1\) continuity of \(N\) in phase. The reflected formulas for the lower arm and other axial side use their actual normal orientations. They give the same geometric boundary data on the common disks.

Both signs of \(K\) in this construction are physical. On either main lobe an interior value of \(P\) in its rising angle range is taken at two true rim labels, with opposite signs of \(\theta_s\) and nonzero original Gauss curvature just inside. Their Gauss values and signed densities are supplied by (7) even when the new cap normal lies outside the former R920 negative sector. It is not necessary to postulate a change of normal multiplicity from a plot. Also, neither the true cap nor the middle is prescribed to agree on any angular open subset of a nonconstant positive-curvature island: every nonzero \(\theta\) has nonzero \(P\). A constant \(P\) plateau has nonzero tilt and a genuinely changing middle angle. From either external rigid collar the first sign region is the long small lobe return, with \(K<0\) before its first positive-curvature island. The lower bound for its full true end-characteristic cost is
\(\int\sqrt{|\theta_s|}ds\ge(1-2\delta)\sqrt{(.72)(3.50)/(1-\delta)}>1.58\).
Meanwhile \(\zeta(L)=\int_0^L\sqrt{\alpha'/\cos\alpha}\,du<2.97\), by the same four estimates as R920: the shallow part is now at most \(\sqrt{30(.008)L/\cos(.008)}/6<.24\), the initial easing below .000002, the regular quarter below 2.70, and the final easing below .0041. Therefore the two characteristic sides determined from the whole rigid end alone have met before the first nonzero sign change, since their inward speeds have magnitude at least \(\sqrt{|\theta_s|}\). This does not prove the absence of any different rigidity or continuation obstruction.

## One scalar condition and its full Hamiltonian derivative

Here is the constructive use, and the precise limitation, of the full signed-density result. Given this \(N\), or any other \(C^1\) piecewise smooth unit normal field with the same density, same two rim jets and same one full rigid radial line, parallel transport \(T\) along each radial normal curve by
\[
 T(s,0)=e_Y,\quad T_u=-(T\cdot N_u)N,\qquad E_f=T\times N .
\]
Then \(E_{f,u}=-(E_f\cdot N_u)N\), and \(E_f(s,0)\) is the prescribed unit mouth tangent in increasing \(s\). Put \(a_i=N_i\cdot E_f,\ b_i=N_i\cdot T\) for \(i=s,u\). The identity
\[
 J=a_s b_u-b_s a_u=(N_s\times N_u)\cdot N=-H_{uu}
\]
implies \(\partial_u(T_s\cdot E_f)=-J=H_{uu}\). It follows by differentiating the radial parallel equations; the initial value is \(0=H_u(s,0)\). Thus
\[
         T_s\cdot E_f=H_u,\qquad {\cal C}=H a_u-b_s .                \tag{9}
\]
The connection identities hold on the smooth open pieces and by integration across the stopped joins. For merely \(C^1\) normals one may obtain the same identity by local smooth approximation of \(N\) with normalization: both radial transport and the formula for its angular connection obtained by integrating the continuous normal Jacobian depend continuously on \(N,N_s,N_u\), in a local smooth tangent frame on the sphere. In such a frame the parallel angle is an integral of a smooth connection one-form along \(N\), and its angular derivative is the endpoint one-form plus the integral of its exterior derivative, giving the same formula without any derivative of a discontinuous second jet.

At \(u=L\), let \(a_c=(\cos\Phi,\sin\Phi,0)\). The exact required cap frame is
\[
          T_c=\sin\theta\,a_c-\cos\theta\,e_z,\qquad
          E_c=\cos\theta\,a_c+\sin\theta\,e_z .
\]
It has \(T_{c,s}\cdot E_c=\theta_s=H_u(s,L)\), because \(a_{c,s}\) is normal to the cap plane there. Its normal is the same \(N(s,L)\). Therefore its in-plane angle relative to the transported frame is constant in \(s\): both solve the same first-order tangent transport on the same spherical boundary with the same angular connection. At one actual rigid radial line the normal along the entire line was the original normal, so the frames there agree with their true cap frames. This fixes that constant to zero. In particular (9) gives *all* the true terminal frame around this complete arm, without a separate guessed rotation.

Now integrate the world positions \(\widetilde F=\Gamma_\tau(s)+B e_Y+\int_0^u T\,dv\). The complete identity is
\[
           \partial_u(\widetilde F_s-H E_f)={\cal C}N,\qquad
                  (\widetilde F_s-H E_f)|_{u=0}=0.                 \tag{10}
\]
If \({\cal C}\) vanishes, the position has \(\widetilde F_u=T,\ \widetilde F_s=H E_f\), hence all three original metric components and the stated normal. The actual cap position along \(u=L\) then follows from its true tangent \(\widetilde F_s=H_L E_c\) and the one common rigid starting point. Both positions and frames thus close across the full physical angular range, including the other rigid end, whose whole fixed normal radial arc and true mouth also determine its entire rigid radial position. The supplied cap derivatives of \(N\), the geodesic radial equation and the true frame give the actual two-jets at the cap. Equivalently \(\widetilde F_{uu}=-b_uN\), with \(-b_u=\Phi_E'\sin^2\theta\) there; the mixed and angular jets follow by differentiating the matched boundary curves and first derivatives. The mouth has zero transverse and mixed acceleration as required. Reflection and the true boundary maps yield a closed candidate on the original sphere. With \(C^1\) frames these position derivative formulas give \(C^2\) regularity for a solution. Full embedding, full normal-pair bounds and the location of the held witness on this integrated map still have to be verified for such a solution. They do not follow automatically from the separately constructed three-parameter transfer.

The scalar can be varied without sacrificing its actual normal density and boundary data. For a smooth material function \(f\) compactly supported away from the seams in a true sign region, compose \(N\) with the Hamiltonian flow \(V^s=f_u/J,\ V^u=-f_s/J\). One may choose independent such functions on the positive and negative angular branches. Its infinitesimal normal change has components
\[
 A=(a_s f_u-a_u f_s)/J,\qquad B_1=(b_s f_u-b_u f_s)/J,\qquad
                          \dot N=A E_f+B_1T .
\]
For the transported frame write \(\dot T=-B_1N+\omega E_f,\ \dot E_f=-A N-\omega T\). Radial differentiation gives \(\omega_u=B_1a_u-A b_u=-f_u\), so \(\omega=-f\) by the fixed mouth. Differentiating (9) therefore gives the actual divergence-form operator
\[
 D{\cal C}[f]=
 \partial_u\!\left[H\,\frac{a_s f_u-a_u f_s}{J}\right]
 +\partial_s\!\left[\frac{b_u f_s-b_s f_u}{J}\right]
 +(H b_u+a_s) f .                                                   \tag{11}
\]
For example the two elementary derivative terms are
\(\dot a_u=A_u-\omega b_u,\ \dot b_s=(B_1)_s-H_u A+\omega a_s\).
No unmeasured frame derivative or unspecified radial integration constant remains. At a solution the principal matrix is symmetric since \(b_s=H a_u\); its determinant is \(H/J\). The elliptic and hyperbolic regions in this operator correspond to the actual positive and negative curvature signs. Formula (11) is used only where \(J\ne0\); it does not divide across the real seam or replace the need for matching controls there.

There is a concrete reason for keeping the two angular branches free. If an exact normal on a full lobe depended on \(s\) only through \(\theta(s)\), radial geodesic transport from the common mouth \(T=e_Y\) would give a common \(T(\theta,u)\). Consequently \(\widetilde F=\Gamma_\tau(s)+V(\theta,u)\). At the same interior value of \(\theta\) on the two opposite traversals write \(b=\theta_s\); the two values of \(b\) are nonzero and distinct. The angular Gram requires
\(1+2b\,t_\tau\cdot V_\theta+b^2|V_\theta|^2=(1+bd)^2\) for both, where \(t_\tau=\Gamma_\tau'\). Thus \(V_\theta=d\,t_\tau\). The two mixed Grams give \(V_u\cdot t_\tau=0\), whence \(V\cdot t_\tau=0\) by the actual mouth. Writing \(V=\ell(\theta,u)j_\tau+p_1(\theta,u)e_Y\) now forces \(\ell_\theta=(p_1)_\theta=0,\ \ell\,\theta_\tau'=d\). This would require a constant angular scale \(\theta_\tau'\), which the actual nonzero pulse does not have. Already (8) uses the real branch dependence required by the cap jet. This argument explains why the preliminary common-angle normal map alone cannot supply a solution. The single-sheet moulding mechanism and its periodic limitations were previously recorded in the neighboring topic's 2026-11-08 literature notes, and R898 treats a specific failure for the R897 boundary data.

The full signed Gauss density, its true boundary derivatives, both frame closures, and the computable scalar derivative (11) are available for this fixed input. They do not prove an inverse for (11) with the two-sided seam conditions or a zero of (9). The physical transverse transfer above proves the stated real whole-image motion on its own field. An actual jointly isometric thick closed motion remains open.
