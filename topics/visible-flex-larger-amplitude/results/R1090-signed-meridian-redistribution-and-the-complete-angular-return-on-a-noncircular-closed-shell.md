# R1090. A signed redistribution on one closed shell preserves both meridian entries and the elliptic branches; a complete perimeter return on the same data has a measured radial cost

This is a new fixed material sphere. Its macroscopic displacement comes from a redistribution of true radial arclength, with a finite change in the height of the inner disk. The two closed end faces really bend. Its reference parallel curves are noncircular, include straight sides, and do not collapse to circles in the construction. We give the actual entire-period correction as a second spatial field on exactly the same marked reference. There is still a metric error. The two fields have different merits; no two estimates on different fields are combined into a solution.

## 1. The two signed arclength moments

Put \(B=1.25,\ a=1.25,\ m=1.65,\ T=.85\), and let \(\tau\) travel **from \(T\) down to \(-T\)**. Write \(-B<\beta<B\). On the positive half let \(p_L,p_H\) be nonnegative smooth bump densities of mass \(m\), supported in \((.07,.09)\) and \((1.15,1.17)\), respectively. For example translate and normalize \(\exp[-1/(1-x^2)]\) on the rescaled open intervals, continuing by zero. Extend their sum evenly. Define \(h=p_H-p_L\) on the positive half and extend it oddly. Set
\[
 w=.65+.02(B^2-\beta^2)^{-1/2}+p_L(|\beta|)+p_H(|\beta|),\quad
 w_\tau=w+\tau h,\qquad
 v_\tau(\beta)=\int_{-B}^{\beta}w_\tau,\quad V=\int_{-B}^{B}w .
\]
The inverse is \(\beta_\tau(v)\). All these maps use the same oriented material interval \(0\le v\le V\). The density exceeds .65. Its integrable end singularity gives \(\beta_\tau' =1/w_\tau\to0\) at both ends. In fact the inverse is smooth one-sided there: set \(y=\sqrt{B-|\beta|}\) and use the ordinary inverse function theorem in \(y\), whose arclength derivative at zero is nonzero. Its local law at either end is independent of \(\tau\). The intervals containing the bumps are strictly interior.

Define the normal planar offset radius and height by
\[
 R_\tau(v)=a+\int_0^v\cos\beta_\tau(w')\,dw',\qquad
 Z_\tau(v)=-\int_v^V\sin\beta_\tau(w')\,dw'.
 \tag{1}
\]
Here \(w'\) inside these last integrals denotes a material arclength variable and not a derivative. The radius \(b=R_\tau(V)\) is common since \(h\) is odd and cosine is even. Moreover \(v_\tau(0)=V/2\) for every phase since \(\int_{-B}^0h=\int_0^B h=0\). Thus the signs of the actual angles at *every material station* are unchanged throughout the path. The other integral has a strictly changing first moment:
\[
 Z_\tau(0)=-2\tau m(\langle\sin\beta\rangle_H-\langle\sin\beta\rangle_L).
 \tag{2}
\]
Brackets are normalized averages over the indicated actual bump. In particular \(Z_T(0)<-2.30\), \(Z_{-T}(0)>2.30\), and both absolute values are less than \(2.43\). The inequalities follow from \(\sin1.15>.912,\ \sin .09<.09,\ \sin1.17<.922,\ \sin .07>.069\). The broad active resting disk starts on the low side, which is also the favorable direction for the angular correction below.

We record the ordering without passing from physical radii to material stations informally. The primitive of \(h\) from \(-B\) is nonpositive everywhere: its negative-side negative bump comes first, then its compensating positive bump, and the same order holds on the positive half. It returns exactly to zero at the central interval and both extremities. Consequently \(\beta_\tau(v)\le\beta_T(v)\) for \(\tau\le T\). The cosines are ordered in opposite directions on the two sign halves. With \(R_0^{\rm ref}=R_T\), it follows that
\[
 D_\tau(v)=R_T(v)-R_\tau(v)\ge0,\quad
 D_\tau(0)=D_\tau(V)=0,\quad
 \max D_{-T}=D_{-T}(V/2)
   =2Tm(\langle\cos\beta\rangle_L-\langle\cos\beta\rangle_H)>1.64 .
 \tag{3}
\]
For the strict last bound use \(\cos .09>.995,\ \cos1.15<.409\). The derivative of \(D_\tau\) is nonnegative on the negative half and nonpositive on the positive half. It vanishes outside the portion where the angles can differ. Whenever they differ on a fixed half, both of their absolute values are in \([.07,1.17]\). The turn density and the sign of \(\tau\) are fixed parts of the input, and no later mesh index selects either of them.

## 2. One noncircular closed surface

Take a centered smooth-enough convex planar body \(K\) given by
\[
 ( (|x|-.02)_+)^6+((|y|-.02)_+)^6\le .01^6 .
\]
Its boundary is \(C^5\), regular (at least one active term has nonzero gradient), symmetric in the two axes, and contained in the radius-.043 disk. It has true horizontal and vertical straight sides. Parametrize it once counterclockwise by arclength \(\gamma(s)\), with tangent \(T(s)\), outward unit normal \(n(s)\), and \(n'=\kappa T,\ \kappa\ge0\). With \(\kappa>0\) on the open curved corners, its turn is \(2\pi\), by traversing their normal angles. At each radial collar use the points
\[
             (\gamma(s)+R n(s), Z).
 \tag{4}
\]
For \(R>0\) the circumference is \(|\partial K|+2\pi R\). Its horizontal contour is the boundary of the actual parallel convex body \(K+\overline B_R\); each point has the unique foot \(\gamma(s)\) on \(K\). Near \(|x|<.018\), both sides of every such projected contour are straight horizontal lines and \(n_x=0\). Indeed the curved tips on the right start at \(x=.02\) and have \(n_x\ge0\), and on the left the signs reverse.

Use (4) with (1) for the entire active annulus. At its inner boundary attach a cap with flat filled face. From the face outward its meridian angle decreases smoothly from zero to \(-B\); at its last point it has the position \((a,Z_\tau(0))\). Use curvature of constant sign, magnitude the convolution of \((1/.62){\bf1}_{[0,.62B]}\) with an even smooth probability bump supported in \([-.005,.005]\), translated to start at zero. Its turn has arclength \(.62B+.01\). Its inward radial spend is between \(.62\sin B\) and \(.62\sin B+.01\), and the face elevation above its boundary is between \(.62(1-\cos B)\) and \(.62(1-\cos B)+.01<.44\). These inequalities use the positive measure \(d\ell-.62\,d|\beta|\) of mass .01. The inner cutoff radius is \(>.65\); fill the whole offset disk there in the horizontal plane using Cartesian material coordinates, with the ordinary flat collar across the join.

At the outer boundary \((b,0)\) continue its angle from \(B\) down to \(-\pi/2\), with the same signed curvature law of radius .62 and total smoothing length .01. Its radius increases by at most \(.62(1+\sin B)+.01<1.22\), and its highest point is below .44. Continue along the vertical wall. Use the same rounded quarter turn from downward vertical to inward horizontal and end in a planar filled floor at height \(-5.60\). Its rise above the floor on this lower turn is at most .63. Place enough vertical wall to reach that true level; the first turn's entire drop is less than its arclength \(<1.77\), so the required vertical segment is positive. The lower turn decreases radius, and its endpoint radius remains greater than \(b-.64\). There are no moving labels chosen on either disk. All adjoining meridian angles and their curvature match: in particular \(1/w_\tau\to0\) at both ends of the active chart. Cartesian disk charts and the parallel-coordinate collars coincide smoothly on the planar overlaps. This is one connected closed \(C^2\) sphere, with continuous material two-jets through the entire phase interval.

Here are two actual non-axisymmetric changes we use on this sphere. First add a nonzero out-of-horizontal bending of slices in an inactive end cohort. Choose a compact \(C^\infty\) function \(\vartheta(v)\) in the material interval corresponding to \(1.19<\beta<1.22\), small in \(C^3\), with value zero near its two ends. For all phases \(\beta_\tau,R_\tau,Z_\tau\) coincide there, by the two moment cancellations *after* the last support. Write \(S(v)\) for rotation about the world \(x\)-axis through \(\vartheta(v)\). In (4) replace the spatial points on the active piece by
\[
 C_\tau(v)+ S(v)(\gamma(s)+R_\tau(v)n(s),0),\qquad
 C_\tau(V)=0,\quad C_\tau'=\sin\beta_\tau(v)\,S(v)e_z .
 \tag{5}
\]
The inner cap takes the attained translational pose, the outer housing its original pose. Before and after the bending interval the slice planes are again horizontal. Whole positions on the inward side change by one small constant relative to (4), the same for every phase. The variation in actual centers due to (1) persists. Within the bending interval, \(F_v\) in local coordinates equals \(\cos\beta\,n+[\sin\beta+\vartheta'(\gamma_y+R n_y)]e_z\); it remains perpendicular to \(F_s=(1+R\kappa)T\). Its squared length there is the square in this formula plus \(\cos^2\beta\), identical at all phases. This explicitly uses the real mixed term and both coordinates of the noncircular profile.

Next choose a smooth nonzero \(\theta_\tau(x)=(T-\tau)\epsilon\theta(x)\), supported in \((-.012,.012)\), with \(\theta(0)=0\). One may choose an odd \(\theta\). In the world \(xz\)-plane put \(t(x)=(\cos\theta_\tau,\sin\theta_\tau),\ n_b(x)=(-\sin\theta_\tau,\cos\theta_\tau)\), and integrate \(c'=t\), with \(c(x)=(x,0)\) on the left of its support. Apply to the *entire* closed body the map
\[
                    (x,y,z)\longmapsto(c(x)+z n_b(x),\,y),              \tag{6}
\]
where the displayed pair is put back into the \(xz\) coordinates. Its differential has mutually perpendicular columns of lengths \(1-z\theta_\tau'(x),1,1\). Choose \(\epsilon>0\) small once so the first factor exceeds \(1/2\) on all our compact fields. On either side of its support it is a translation, on the left the identity. On its support the actual lateral surface is an extrusion in \(x\); all its meridian tangents are in \(yz\) and all longitudinal tangents are along \(x\), also on the tilted packet. Thus (6) is effective on the physical end faces, both true rims bend in space, and both meridian metric entries of (5) are preserved everywhere. Its effect on a filled face has only a \(dx^2\) term in the Cartesian chart. On every real side without such a warp the only remaining metric discrepancy is the angular square \((1+\kappa R_\tau)^2-(1+\kappa R_T)^2\). There is *no* missing meridian component on the closed rim. On the warped longitudinal strips that angular square also includes the stated \(1-z\theta_\tau'\) factor. This constructs the first marked field. Its meridian diagonal and mixed row are exactly those of the one initial material metric on every lateral chart, and the \(dy^2,dx\,dy\) entries on each filled face are likewise exact. The lower face will carry tiny stationary marks off the warped strip.

Although (6) is a real shape change, the circumference of every complete slice stays \(|\partial K|+2\pi R_\tau\). Each long straight portion crosses the entire support in \(x\) at constant height \(z\). Its arc integrates \(1-z\theta_\tau'\) and \(\theta_\tau=0\) at both endpoints. All other pieces are translated isometrically. This also holds for the small tilted packet, since its tilt is about \(x\). Consequently both end *rim lengths* are exactly their original lengths although their full marked pointwise metric in this first gauge can vary. At a central circle (3) gives a full-length deficit \(>2\pi(1.64)\). It cannot be repaired by moving parameter names on that circle.

## 3. Curvature components, the actual tube, and displacement to the entire other image

On the unbent active chart use the upper normal \(-\sin\beta\,n+\cos\beta\,e_z\). The two principal curvatures (for the convention \(b_{ij}=F_{ij}\cdot N\)) are
\[
             \beta_\tau'(v),\qquad
             {\kappa(s)\sin\beta_\tau(v)\over1+\kappa(s)R_\tau(v)} .
 \tag{7}
\]
Their product has the sign of \(\sin\beta_\tau\) at all curved angular marks. Both are bounded by \(\max(1/.65,1/a)\). Equation (7) also applies on the end turns with their signed meridian curvature and positive offset radius; there its absolute bounds are \(1/.62\) and \(1/.65\). The vertical and planar continuations have the corresponding limiting bounds. At all positive-curvature material points of the moving part the two signs from (7) are unchanged throughout by \(v_\tau(0)=V/2\). In fact on the unbent part the signs of \(K\), zeros included, agree at *every* material label. Before (6), the packet itself and the two complementary caps have exactly the same local shape as their own initial field, up to a proper translation when applicable. On the support of (6) the originally positive-curvature points cannot occur on its lateral extrusions or on the two flat faces: those have \(K=0\) before the bend. Away from the support it is a proper translation. Thus every originally elliptic material point of the finished field remains elliptic on the right oriented definite branch, including the packet, all fixed-area pieces and the stationary marks chosen on the floor. No reflection of an elliptic patch is used to generate the terminal motion. This statement only requires the initially elliptic points; (6) can give a previously flat extrusion new Gaussian curvature.

Here are the estimates for (4), before the small changes (5),(6). They suffice to choose one fixed nonzero pair of changes, uniformly for the phase interval. The minimum of the top graph outside the inner disk occurs at \(\beta=0\). The integral over its positive-angle half obeys
\[
 \int_0^B\sin\beta\,w_\tau(\beta)d\beta
 \le .65(1-\cos B)+.01\pi+
        m\max_{\sigma=\pm T}[(1-\sigma)\sin .09+(1+\sigma)\sin1.17]
 <3.34.
\]
All top points have height \(>-3.34\); their maximum is below \(2.43+.44=2.87\). The upper arc has no downward-facing normal, and where the outer lower turn has downward-facing normals its height is at most \(-5.60+.63=-4.97\). The shell is embedded: the top active part and inner face have strictly increasing horizontal offset radii on the rising-radius pieces, the outer upper turn stays outside \(R=b\) and then descends along its vertical wall; the bottom turning back and its floor are below all top pieces. The common seams are the indicated regular material charts.

We show \({\rm reach}\ge .60\) for this unbent shell. The principal bounds above are strictly less than \(1/.60\). Two upper pieces with strictly positive vertical normal cannot have opposite normals; neither can an upper point with any upward or horizontal normal on the upper turn. Any point with a negative vertical outward component is on the lower turn or floor. Its distance to the upper graph or inner cap is greater than \(4.97-3.34>1.20\). Its distance to the upper convex turn is also greater than \(1.20\): on that turn the terminal height is at least \(-.62-.01>-.63\), by integrating the signed sine against \(.62\,d|\beta|\) plus the .01 excess length. Two points on the lower pieces with strictly negative vertical component cannot oppose one another. Opposed pairs involving vertical-normal-component zero on either side must *both* have horizontal normals. These are points of the outer vertical wall and its two endpoints. The horizontal segment between opposite support planes of this convex parallel contour has length at least \(2b\) in its normal direction, since it encloses a translate of the radius-\(b\) disk. Thus such points have distance \(>1.20\). This exhausts the possibilities, including the filled faces.

For clarity, the elementary tube inference is as follows. For a compact \(C^2\) embedded closed boundary with \(\max|\kappa_i|<1/r\), the normal product is a local diffeomorphism on every compact substrip \(|u|\le r'<r\), and injective near its zero section. If some equal-signed level \(u\ne0\) first self-intersects, compactness and that local invertibility give distinct limiting feet; a transverse intersection would persist at an earlier level. At tangency the two normals are parallel. Equal normals and equality of the centers give the same foot, so the normals must oppose and the feet are separated by \(2|u|\). Two distinct nearest points at a distance \(<r\) would give such equal signed normal parameters, because a nearest open segment stays on the side of the separating boundary containing its center. Hence exclusion of all opposed pairs closer than \(2r\) gives the claimed radius. The ordinary signed product before that radius is the nearest-point product: at a first loss along a normal ray, compactness gives a second foot or local invertibility continues the first. All ingredients apply to this entire shell, not to separate capped subsets.

The total horizontal span of the unbent shell is bounded using
\[
 b\le 1.25+2(.65)\sin B+.02\pi+2m(1+.409)<7.20,\qquad
 R_{\rm world}<.043+7.20+1.22<8.47 .
\]
Its height span is less than \(2.87+5.60=8.47\). Thus \(D_{\rm ref}<\sqrt{(16.94)^2+(8.47)^2}<18.95\), where \(D_{\rm ref}\) denotes the phase-\(T\) diameter. For the unstretched phases the same upper estimate happens to hold as well.

At \(\tau=T\) the zero-angle material station has radius
\[
 R_T(V/2)\ge1.25+.65\sin B+
  m[(1+T)\cos .09+(1-T)\cos1.17]>4.97.
\]
At that phase every upper point with world horizontal radius \(\le4.1\) either belongs to the inner cap or has \(R\le4.1\) (the origin belongs to \(K\)). Its height is then at most \(Z_T(0)+.44\), by the negative derivative of \(Z\) before the zero-angle station. No outer turn or wall is in that horizontal cylinder, since \(b>7\); the floor is at \(-5.60\). At \(\tau=-T\) choose the actual center of the upper filled face. Its height is \(Z_{-T}(0)\) plus the same cap rise and its horizontal coordinate is the origin. All initial points inside that cylinder are more than \(4.60\) below this point (or farther on the floor), and every initial point outside is horizontally farther than \(4.1\). The full held Hausdorff distance is at least \(4.1\).

Now fix positive, sufficiently small norms for the already specified packet and bend. Also place four disjoint small static floor marks in the untouched left part, \(x<-.3\). As in R1067, on each flat subdisk use a smooth compact cutoff with a nonzero arbitrarily small \(|p-p_i|^{2+\eta_i}\) germ and an adjustable constant at its center; use distinct \(\eta_i\in(0,1)\), and heights making the four spatial centers affinely independent. Elsewhere the surface is at least \(C^{2,1}\) as a spatial graph. This includes the ends of \(v_\tau\) by their square-root inverse above and the fixed attachments. The maximum reach conclusions persist with any strict loss below .60 for these uniform \(C^2\) changes: otherwise take a sequence of changes tending to zero and convergent phases. At the limit the product on \(|u|\le .59\) is injective, and local injectivity there persists uniformly in finitely many normal coordinate charts by their uniformly invertible derivatives and uniform continuity. A colliding pair would have distinct limit feet, a contradiction. Small bends (6) are themselves diffeomorphic near the entire closed reference, by the same compact perturbation argument starting at the identity. The proper collars, embedding, the full diameter and the held inequality are also stable by uniform position convergence. We choose these small, *nonzero*, once to obtain
\[
    D_0<19,\qquad {\rm reach}\ge.59>.03D_0,\qquad
    \delta_{\rm hold}>4.0>.20D_0 .
 \tag{8}
\]
This is a compactness choice for ancillary nonaxisymmetry, not a claim that a very small coefficient resolves a metric defect. A closed subdisk or closed rectangle with nonempty interior in the stationary left floor contains points \((-1,-3,-5.60),(-1,3,-5.60)\) away from the small marks. The lower floor cutoff radius exceeds \(b-.64\), so these are real points. Such a grip is fixed for the entire motion and has diameter at least 6. The four unique critical Hölder exponents and affine independence force any congruence of the endpoint images, allowing reflections, to be the identity. Their different images and compactness of \(O(3)\) (translations of a minimizing sequence are bounded) give \(\delta_E>0\).

## 4. Paying the full angular return at all actual stations

The following second field uses the same initial map, material surface and phases. It changes the spatial return and shows exactly which earlier bounds transfer. Before (6), add \(A(v)\chi(x)e_x\) to the spatial station, where
\[
          A(v)={\pi\over2}D_\tau(v).
 \tag{9}
\]
Use zero on the two end faces and all exterior charts. The smooth nondecreasing odd function \(\chi\) is constant \(\pm1\) for \(\pm x\ge .015\). Thus at a fixed station both curved ends are translated and its two straight portions lengthen by \(2A\) apiece. The positive derivative \(1+A\chi'\) supplies genuine material points on the longer portions. This is an actual rounded convex section, the Minkowski sum of its preceding planar section and the horizontal segment \([-A,A]e_x\). The modification vanishes on open end cohorts, in the tilted packet, and near all cap seams; its dependence on \(v,\tau\) is \(C^2\). Formula (6) still preserves the *total* length of each straight side, since each traverses the full bend at a constant height, with zero net turning. Consequently
\[
 L_\tau(v)=|\partial K|+2\pi R_\tau(v)+4A(v)
           =|\partial K|+2\pi R_T(v)=L_T(v)
 \tag{10}
\]
at every single material height, not just at the two rims.

The active part of this spatial field is still an embedding. Where \(A\ne0\) the rings before (6) are in horizontal planes (a common small translation from (5) is harmless). At a horizontal support normal \(\xi\) the contour support is \(h_K(\xi)+R_\tau+A|\xi_x|\), up to this translation. Its derivative in \(v\) is
\[
 \cos\beta_\tau+{\pi\over2}
          (\cos\beta_T-\cos\beta_\tau)|\xi_x| .
\]
It is strictly positive. For the negative last term, both differing angles have absolute value \(\le1.17\); the expression exceeds \(1-(\pi/2)(1-\cos1.17)>.03\). In deriving this lower bound take \(|\xi_x|=1\) and then use the negative coefficient of \(\cos\beta_\tau\). For equal angles the derivative is simply \(\cos\beta_\tau>0\). Strict nestedness and the regular positive station derivative yield an embedded upper graph, with all altered projections inside the outer circumference and outside the inner one. On the remaining charts the old position field is used. The small common three-dimensional packet or the small bend do not jeopardize this embedding. One can first prove embedding for the unstirred compensated field by the same explicit graph, and then use compact \(C^1\) openness uniformly in phase, while choosing the two small constants in section 3. This does not appeal to reach of the uncompensated field. For the point-to-whole-image bound the *initial* shape is unaltered and so is the chosen center of the *terminal* face. The grip, the initial diameter, \(\delta_{\rm hold}>4.0\) and the four distinguishing marks thus persist in this second family.

Make the material angular registration explicit. At each station use the leftmost-side midpoint (normal \(-e_x\), initial \(y=0\)) as arclength origin, following its given label. On the possibly tilted fixed packet use its transported label. Match cumulative intrinsic **spatial** arclength to that of the original circle of labels. Strict positive speeds on the compact ring and (10) give a single-valued degree-one inverse, periodic with the full original period. It is $C^2$ jointly. In fact the explicit angular derivative in (4)–(6),(9) involves the functions $R,Z,S,A$, undifferentiated in $v$, and smooth fixed functions of the angular label and world coordinate. Its speed and cumulative primitive thus have two continuous $v$-derivatives even at a meridian seam where one only asserted $C^2$ for the joined position. Apply the implicit function theorem to that primitive. It pays \(g_{ss}\) pointwise exactly at all phases. The same construction on a cap's flat region has a Cartesian continuation with no polar singularity: before bending, take its material \(x\) into the unique \(X\) satisfying \(X-z\theta_\tau(X)=x\); use the unchanged \(y\). Its derivative denominator is \(1-z\theta_\tau'>1/2\). The left boundary primitive carries no integration constant since \(\theta\) vanishes there. Both caps are horizontal before (6) because the small packet has returned to the original orientation. On either filled cap \(z\) is constant, so the two tangents after the last inverse and bend are the orthogonal unit vectors \(t(X)\) and \(e_y\). The filled faces have their full original flat metric after this registration, and their physically bent rims are genuine. On the true flat collar this is exactly the angular arclength registration above. At the nonstraight pieces the whole strip has already accrued zero excess, so the same labels continue there. The fixed marks are outside the warp. This gives one marked \(C^2\) field all the way over the face-to-ring seams at all phases.

There is a substantial radial debt on this angularly corrected physical field. At the material midpoint of the right vertical straight side the registered angular mark stays the same at every horizontal active station. Indeed its arclength from the left midpoint is half the unbent circumference by planar reflection in \(y=0\); the corresponding full \(x\)-bending strip adds zero length. This applies before and after (9). Here the added half-length translates the entire tip by \(A e_x\), and (6) is just a translation. At any such station where \(A'>0\) the true squared meridian speed is therefore
\[
       (\cos\beta_\tau+A')^2+\sin^2\beta_\tau
             =1+2A'\cos\beta_\tau+(A')^2 .                              \tag{11}
\]
It is measured against the original unit speed at that same mark. For \(\tau=-T\), \(A(V/2)>(\pi/2)1.64\), \(A(0)=0\), and
\[
 V/2=.65B+.01\pi+2m<4.15 .
\]
The mean-value theorem gives an interior negative-half station with \(A'>.62\). It is outside the tilted packet, and the original and current angles have cosines at least \(\cos1.25>.315\). Equation (11) gives an actual relative radial error \(>.77\). In particular exact angular period, both entirely isometric end faces and exact angular metric on the whole intervening body do not eliminate the other error by parameter refinement. Its mixed errors can also be evaluated without changing the field: for the pre-registration coefficients \(a_1=|F_v|^2,\ c_1=F_v\cdot F_s,\ b_1=|F_s|^2\), and inverse old-angle label \(\sigma(v,s)\), they are \(g_{vs}=(c_1+b_1\sigma_v)\sigma_s\) and \(g_{vv}=a_1+2c_1\sigma_v+b_1\sigma_v^2\). No original raw derivative is substituted for \(\sigma_v\).

For this full correction we have proved embedding for the whole compact \(C^2\) phase family; it consequently has a positive uniform tube, by the local normal charts and compact separation, with *no claimed .03 ratio*. Bounds (8) on the numerical radius apply to the first spatial field. With \(A\) replaced by \(\eta A,\ 0\le\eta\le1\), the entire uncompensated spatial circumference deficit is multiplied by exactly \(1-\eta\). For some fixed \(\eta_0>0\) sufficiently small the perturbed full path retains \({\rm reach}>.58\) by the same actual normal-product argument. This small interval is not a proof of the required radius at \(\eta=1\), nor is the intermediate normalization a simultaneous solution. For either family the unvaried first-phase data give the same reference tensor.

Finally, a curve of fitted marks in the outgoing caps is not being declared Cauchy data for an exact continuation. If one freezes an entire proper copy of an originally elliptic open collar in a positive component, open-set rigidity such as R848 still constrains the rest of *that* component. In particular the smooth radial redistribution, with unaltered end cohorts and an untouched curved angular corner, contains such collars. Prescribing the whole displayed comparison as hard exact endpoint data would not release them. The new computations above keep the whole end-function issue exposed: moving noncircular radii pay the two radial entries, the explicit three-dimensional length compensation pays the other full angular equation on a different field, and (11) locates the necessary change of its radial field. No numerical run, tolerance crossing, or same-input convergence follows. The remaining task is the simultaneous angular, meridional and mixed return on one freely adjusted physical shell with the quantitative tube.

## 5. A finite short deformation paying every material path on this same reference

There is a third useful option on the very same reference metric. In the first spatial construction keep (1)–(5), the marks and their material labels unchanged. Replace only the transverse bend at (6) by the following single-turn counterpart. At the initial phase both are the identity. Choose a smooth nonnegative bump \(b_*(x)\) of positive mass, supported in \((-.012,.012)\), and put \(\theta_\tau(x)=(T-\tau)\epsilon\int_{-\infty}^xb_*(q)dq\). In (6) use the neutral height \(z_b=-7\): replace \(z n_b(x)\) by \((z-z_b)n_b(x)+(0,z_b)\). On the left the map is the identity. On the right it is a proper rigid pose, including on the curved tips. The normal stretch factor along the longitudinal coordinate is now \(1-(z-z_b)\theta_\tau'\). The true compact body before bending lies above \(z_b\); choose \(\epsilon>0\) small once to make this factor positive. It is \(\le1\) everywhere for all \(\tau\). The other two singular values equal one. The four left-floor marks are fixed.

Before this bend the actual meridian and mixed rows agree exactly, and angular speeds are nonincreasing by (3) and \(\kappa\ge0\). On the static tilted packet the original metric is attained exactly, as already verified, including the true noncircular local velocity. A filled cap before bending is a proper translate of its initial cap. Therefore (5) is a global short marked map relative to the true initial surface. Composing with the displayed contraction gives the full pointwise inequality \(F_\tau^*e\preceq g_0\). The meridian and mixed entries still agree exactly because the varying factor is supported on genuine \(x\)-extrusions, as in section 2. Thus the image length of *every* marked path, including arbitrarily oblique cross-face and cross-rim paths, is no greater than its original material length. The end faces and both rim curves do undergo a real spatial bend, and all initially elliptic points retain their true oriented definite branch by precisely the extrusion and proper-pose argument in section 3. With one sufficiently small nonzero amplitude the full embedded quantitative tube, initial diameter, held, grip and quotient bounds (8) apply to this third spatial family by the compact normal-product and support arguments there.

For this one-sided bend its nonzero total turn changes the lengths of the actual caps' boundary curves at the upper and lower heights by different amounts. We do not retain the exact perimeter formula (10) or impose these contracted rim positions as hard traces of an exact solution. A different constitutive choice or an actual full three-dimensional correction is needed to retain their exact material arclength while keeping all intermediate metric inequalities. The third comparison gives genuine pointwise shortness and the complete material-path tests, without using one necessary chord as a substitute for them.
