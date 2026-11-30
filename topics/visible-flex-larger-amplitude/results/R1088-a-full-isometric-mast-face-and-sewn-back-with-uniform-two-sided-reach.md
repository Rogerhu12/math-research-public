# R1088. The held stroke occurs inside one exactly isometric marked face on a closed sphere with a sewn back and a uniform two-sided tube

The incompletely solved return in this example does not create the motion of the mast relative to the grip. Both lie on *one* honestly isometric material disk. An entire second disk, the back, is also isometric at every phase. We sew these two disks by an actual smooth return, verify both signs of the normal tube including all cross-pairs, and exhibit a genuine metric discrepancy on the return. The same initial embedding, rather than a changing metric for the two phases, is used throughout.

## A finite reciprocal deformation and its actual planar tile

Use material coordinates \(x,y\). Let \(k=.28,\ \lambda_*=2.2,\ A_0=1.25,\ L=2.01,\ C=3.35\). Take \(P\) even with derivative \(p\) odd, zero on \([-A_0,A_0]\), increasing on the two short transition intervals, and \(p=k\) for \(x\ge L\). Choose \(P=0\) on the central plateau. Here is a particular smooth choice and the estimates needed for the full stroke. On \([A_0,L]\) prescribe
\[
 J(p)={\lambda_*p\over\sqrt{1-(\lambda_*^2-1)p^2}} .
\]
For \(J'\) here meaning derivative of \(J(p(x))\) in \(x\), convolve a constant density on an interval of length .72 with a smooth even probability bump supported on \([-.02,.02]\), translating the output to \([A_0,L]\) and giving it total mass \(J(k)\). Its peak is at most \(J(k)/.72<1.03\), it is symmetric about the midpoint, and the mean of \(J(p(x))\) on this interval is \(J(k)/2\). The inverse is smooth up to both flat ends. In particular
\[
  P(C)\le k(C-L)+.76\,k/(2\sqrt{1-3.84k^2})<.505 ,
\]
because \(p\le J(p)/2.2\). Let \(\lambda=1+1.2(1-\cos\alpha)/2,\ 0\le\alpha\le\pi\); the endpoint values are 1 and 2.2. Put
\[
 f_\lambda'=\sqrt{1+(1-\lambda^2)p^2},\qquad
 h_\lambda'=\sqrt{1+(1-\lambda^{-2})p^2},\qquad f_\lambda(0)=h_\lambda(0)=0.
\]
These odd diffeomorphisms of the real line have \( .835<f_\lambda'\le1,\ 1\le h_\lambda'<1.04\). In world horizontal coordinates \(X=f_\lambda(x),Y=h_\lambda(y)\) define
\[
 S_\lambda(X,Y)=\lambda P(x)+\lambda^{-1}P(y),\qquad
 \mathcal V_\lambda(X,Y,z)=(X,Y,z+S_\lambda(X,Y)).
\]
Thus either horizontal face has the *same* metric
\[
                 dx^2+dy^2+[p(x)dx+p(y)dy]^2.                            \tag{1}
\]
The two copies differ by only a fixed vertical translation. Derivatives in **world** coordinates obey
\[
 |S_X|<.738,\quad |S_Y|\le.28,\quad |\nabla S|<.790,\quad
 0\le S_{XX}={\lambda p'(x)\over(f_\lambda')^3}<1.03,\quad
 0\le S_{YY}={p'(y)\over\lambda(h_\lambda')^3}<.469,\quad S_{XY}=0.       \tag{2}
\]
The first bound uses the actual endpoint radical \(\sqrt{1-3.84k^2}>.836\) (or use its exact square .698944), and the fourth uses the derivative of \(J(p(x))\) before taking any phase maximum. At phase zero \(|\nabla S_1|\le\sqrt2k\). The graph is even and increases in each absolute coordinate.

The central open square is fixed in world coordinates and has diameter \(2.5\sqrt2\). In the entire \(x,y\ge L\) tile the physical face is planar and its marked map is affine with Gram (1) independent of \(\lambda\). Hence one rigid pose maps this whole marked patch from the initial to any current phase. Let \(c_\lambda=(f_\lambda(C),h_\lambda(C),S_\lambda(f_\lambda(C),h_\lambda(C)))\) and let its true upward unit normal be
\[
 n_\lambda=(-\lambda k h_\lambda'(C),-k f_\lambda'(C)/\lambda,
                f_\lambda'(C)h_\lambda'(C))/\sqrt{1+2k^2}.
\]
The plane-normalizing rigid motion is fixed by the marked two tangents and this oriented normal. The radius-\(a_m=1.085\) round disk in that *physical plane* about \(c_1\) has \(|x-C|,|y-C|\le a_m\) because (1) dominates the material Euclidean metric. The same bounds on its marked labels apply at all phases. It is strictly inside the \(++\) tile. Remove that open disk from the upper sheet, at the fixed material labels. Install in its place the smooth rigid mast of R1067 with foot radius \(a_m\), convolution radius .525 instead of .48, and the same .003 convolution halfwidth. Its inward radial advance equals its rise and belongs to \([.525,.531]\), by integrating \(\cos\beta\) against \(.525\,d\beta\) and the remaining nonnegative mass .006. Thus its shaft radius is in \([.554,.560]\). Use \(H=10.8\), upper seed radius .009, turn .003, and crown offset \(r_o=\rho_{\rm shaft}-.009\in[.545,.551]\), retaining the cylinder to \(H-.5\) and the upper convex-offset closure as in R1067. All real points of a positively tilted crown support lie within \(r_o+.012<.565\) of \(c_\lambda+Hn_\lambda\), and its support there in any direction having positive dot with \(n_\lambda\) is at least that of the radius-\(r_o\) ball about this center. Every mast point has the form
\(c_\lambda+w+h n_\lambda,\ w\perp n_\lambda,\ |w|\le a_m,\ h\ge0\).
The entire mast has the positive-orientation normal component \(N\cdot n_\lambda\ge0\). Its principal magnitudes are at most \(\max(1/.525,1/.554,1/.545)\). The foot meets its true planar hole with flat meridian curvature and matching physical two-jets, without a new interpolation collar. This gives an isometric disk including both the held square and the moving three-dimensional mast, independent of any action taken on the back.

## A closed material back and all of its joins

Let \(\mathcal P=\{v_j\cdot(x,y)\le B,\ j=0,\ldots,7\}\) be the centered octagon with unit normals at multiples of \(\pi/4\) and \(B=5.95\). The marked mast footprint is strictly inside it: the \(++\) diagonal support of the footprint is at most \(\sqrt2 C+a_m<5.83\), and the axis supports are at most \(C+a_m<4.44\). Define the following fixed smooth convex seed in material coordinates, writing \(r_w=1.75,\ \delta=.01,\ z_c=-r_w-.01\):
\[
 \sum_{j=0}^7 \left({(v_j\cdot(x,y)-B)_+\over\delta}\right)^6
                         + \left({z-z_c\over .01}\right)^2 \le1 .         \tag{3}
\]
The boundary is \(C^5\) regular. If \(z=z_c\) on the boundary at least one horizontal inequality is active, and its outward directional derivative in the horizontal radial direction is strictly positive. Else its vertical derivative is nonzero. Put \(T_\lambda(x,y,z)=(f_\lambda(x),h_\lambda(y),z)\). The image \(K_\lambda\) of (3) under \(T_\lambda\) is still convex. Here is why the use of the nonlinear horizontal maps does not hide a convexity assumption. Each positive axis constraint uses its coordinate only beyond \(|x|=B\) or \(|y|=B\), where the corresponding map is affine. If a diagonal constraint is active in the box \(|x|,|y|\le B+\delta\), both relevant signed coordinates exceed \(\sqrt2 B-(B+\delta)>2.45>L\). Thus each positive part in (3), in the transformed bounding box, equals the positive part of its single affinely transformed inequality continued from the corresponding tail. If a signed coordinate is below \(L\), its continued inverse is also at most \(L\), and even adding \(B+\delta\) cannot reach the diagonal threshold. Outside the transformed bounding box the axis constraints exclude membership. This gives a global convex defining intersection/sublevel representation for the actual transformed seed. The plateau polygon is \(\mathcal P_\lambda=(f_\lambda,h_\lambda)(\mathcal P)\), also invariant under both sign changes and downward closed in absolute horizontal coordinates.

Take the parallel body \(K_\lambda+\overline B_{r_w}\) in actual \((X,Y,z)\) and then apply \(\mathcal V_\lambda\) to its boundary. This specifies a *single material map* of the fixed seed sphere: send each seed label by \(T_\lambda\), add \(r_w\) times the true outward normal of \(K_\lambda\) there, then apply \(\mathcal V_\lambda\). Taking the outward offset is a regular embedding for a smooth convex seed. The pre-shear boundary is convex, has principal magnitudes at most \(1/r_w\), and its outward normals satisfy
\[
                |N_0(P)-N_0(Q)|\le |P-Q|/r_w .
\]
Indeed write the two boundary points as \(k_i+r_w N_i\); monotonicity of convex supporting normals gives \((k_1-k_2)\cdot(N_1-N_2)\ge0\). On the entire upper and lower octagons of seed labels the normals are respectively vertical up and down. Their world positions are therefore exactly the two graphs just used at heights \(S_\lambda\) and \(S_\lambda-3.52\); every label including their boundary is fixed in the seed, not reselected as the width changes. The curved return connects these whole disks as one \(C^2\) closed sphere, even at their octagonal footprint corners, by regularity of (3), the true normals and the shear. Across the hole use the same rigid face pose for the mast. Phase dependence is strong \(C^2\) for all these genuine maps.

We next verify a quantitative tube; neither smoothness of the return nor a principal-curvature bound alone would suffice.

## Every principal curvature of the housing

On either true graph face \(\|S_{\rm shape}\|\le\max(S_{XX},S_{YY})<1.03\), using its actual first form and normal. At a pre-shear boundary point with both \(S_{XX}=S_{YY}=0\), the shear has the same value, first and second differential as an affine shear there. Its singular values lie in \([M^{-1},M]\) with
\(M=(\sqrt{4+.790^2}+.790)/2<1.471\). The transformed normal second form is divided by \(|D\mathcal V^{-T}N_0|\), with the true tangent norm bounded below by \(M^{-1}\) times the old one. Thus \(\max|\kappa| \le M^3/r_w<1.83\).

If \(S_{XX}\ne0\), the parallel-body point has \(|X|\le f_\lambda(L)\). Its seed foot has horizontal first coordinate of the same sign and no greater magnitude, since the seed is convex and invariant under sign change. There neither the first axis nor either diagonal involving \(x\) can be active. The seed and its offset are locally extrusions along the \(X\) coordinate, given by a curve in \((Y,z)\) times a straight \(X\) interval. If both second derivatives in (2) are nonzero the local seed is horizontal, already covered. Otherwise on any such nonhorizontal strip \(b=S_Y\) is locally constant, \(|b|\le.28\) (endpoint limits included), while \(a=S_X\) is allowed to vary. First shear the transverse plane curve by \(z\mapsto z+bY\). Its true curvature has magnitude at most
\[
      K_b={[(\sqrt{4+b^2}+|b|)/2]^3\over r_w}.
\]
This follows either by the determinant formula for a planar curve under this area-preserving shear, or by its true minimum tangent stretch. Parametrize this transformed curve by physical arclength and call its unit tangent \(t\) and planar normal \(\nu\). After adding the longitudinal height profile of slope \(a\) and second derivative \(H\), the full tangents are \(e_X+a e_z,\ t\), with metric entries \(1+a^2,\ a t_z,\ 1\). Write \(L_a^2=1+a^2\nu_z^2\). The actual normal is \((\nu-a\nu_z e_X)/L_a\). The coordinate second form is diagonal, with coefficients \(\nu_z H/L_a\) and the signed transverse curvature divided by \(L_a\). In an orthonormal tangent frame the two rank-one terms therefore have magnitudes bounded by
\[
       A={|\nu_z|\,|H|\over L_a^3},\qquad
       B'={K_b(1+a^2)\over L_a^3},
\]
and the absolute cosine of their covector directions is \(|a t_z|/\sqrt{1+a^2}\). The norm with either pair of signs is bounded by
\((A+B'+\sqrt{(A-B')^2+4AB'\cos^2})/2\), the top eigenvalue when both are taken positive. This expression is monotone in the three nonnegative inputs.

For varying \(S_X\), use \(A\le1.03,\ |a|<.738,\ K_b<.871,\ B'<1.346,\ |\cos|<.595\). These give a bound \(<1.92\). For varying \(S_Y\), interchange the two coordinates. Here \(A\le .469,\ |a|\le .28,\ |b|<.738,\ K_b<1.693,\ B'<1.827,\ |\cos|<.270\), giving \(<1.88\). The extrusion argument applies in exactly the same way to the second strip. These cases exhaust the rounded side, and include all joins by continuity.

## Separation before any normal offset, and exclusion of all short opposite pairs

Write \(g=\nabla S_\lambda\), \(g_i=g(c_{\lambda,xy})\). Each point \(p^0=c_\lambda+w\), \(w\perp n_\lambda,\ |w|\le a_m\), is on the plane graph over the cut, with \(|x-C|,|y-C|\le a_m\) in its inverse chart. At \(p=p^0+h n_\lambda\) set \(d(p)=p_z-S_\lambda(p_{xy})\). The uniform gradient bound gives
\[
 d(p)\ge h(n_{\lambda,z}-.790|n_{\lambda,xy}|)>.29h\quad(h>0).
\]
Indeed \(n_{\lambda,z}>.784,\ |n_{\lambda,xy}|<.621\). For \(0\le h\le6.60\) there is also
\[
             p_{xy}\in\mathcal P_\lambda,\qquad d(p)\ge h n_{\lambda,z}.
                                                                    \tag{4}
\]
To see this, \(p_X^0\ge1.25+.835(2.265-1.25)>2.097\), \(p_Y^0\ge2.265\). Each horizontal component of \(n_\lambda\) is nonpositive, of absolute value \(<.621\). Its shift through \(h=6.60\) is less than twice either corresponding starting coordinate. Thus the absolute value of each new coordinate does not exceed its starting value, which puts the point in the same coordinate-monotone polygon and gives \(S_\lambda(p_{xy})\le S_\lambda(p^0_{xy})\). Every housing point \(q\) has \(q_z\le S_\lambda(q_{xy})\). These estimates put the positive-height mast strictly beyond the rest of the shell; its zero-height base joins the housing just at the prescribed cut rim. The initial cut and the rest of the whole moving sphere are embedded.

We use the following elementary two-sided tube criterion for compact embedded orientable closed \(C^2\) hypersurfaces. If every principal magnitude is \(<1/R\) and no two points at distance \(<2R\) have opposite unit normals, the reach is at least \(R\). It suffices here to exclude opposite normals only when the segment is along their normal line, but we will exclude all short opposite pairs. To recall the argument, the signed normal map is locally invertible for \(|t|<R\). It is one-to-one in a neighborhood of its compact zero section. Were the nearest projection nonunique before \(R\), take the first such distance by compactness; the two feet do not coalesce by local invertibility. Both feet use the same side and the same signed normal parameter, as the minimizing open segments stay entirely on the side of the original separating surface containing their center. If the two sheets at this equal offset intersect transversely, the intersection persists to a smaller equal offset by the implicit function theorem. If tangent, their oriented normals are parallel; equal normals and the equal offset would give identical feet. Opposite normals give the excluded pair at distance twice the first radius. This proves the criterion. Existence of nearest points holds by compactness; before the first such event the signed normal charts give the ordinary two-sided distance tube. Equivalently one can take a decreasing sequence of failure radii; compactness and the same uniform local normal charts give the first pair.

Take \(R=.51\). First consider two housing points at new distance \(\le1.02\), before or after excising the hole. Their pre-shear distance is at most \(1.471(1.02)<1.501\), hence their pre-shear normals differ by \(<.859\). If their new normals were opposite, the corresponding old normals would be the normalizations of \(D\mathcal V_p^T n'\) and \(-D\mathcal V_q^T n'\) for the same unit \(n'\). If \(n'_z=0\) these already differ by 2. Otherwise, up to their common sign, the first unsigned vector divided by \(n'_z\) and the second unsigned vector divided by \(n'_z\) have vertical component one and horizontal difference \(\le2(.790)\). Their angle is at most \(2\arctan(.790)\): for a fixed chord in that horizontal plane the angle at the origin is maximized when its midpoint is the orthogonal projection of the origin onto the chord line, and that line has distance at least one. This can also be obtained by integrating the viewing angle along the chord. Reversing the second unit vector gives a genuine old-normal distance at least \(2/\sqrt{1+.790^2}>1.56\), a contradiction.

For a mast point \(p\) and a housing point \(q\) with \(|p-q|\le1.02\), we have \(d(p)\le1.02\sqrt{1+.790^2}<1.31\). If \(h>6.60\), this contradicts \(d(p)>.29h\). Using (4) then gives \(h<1.68\). In particular
\[
      q_X>2.097-1.68(.621)-1.02>0,\qquad
      q_Y>2.265-1.68(.621)-1.02>0 ,
\]
so \(g(q_{xy})\cdot g_i\ge0\). Write \(q^{\rm old}=k_q+r_w\nu_0\) in the convex parallel body. If \(\nu_{0,z}\le0\), its old height is at most \(-1.75\) by (3). Combined with \(p_z\ge S_\lambda(p_{xy})\), this gives \(|p-q|\ge1.75/\sqrt{1+.790^2}>1.37\), impossible. If \(\nu_{0,z}>0\), the seed contains \((p_{xy},(k_q)_z)\) since \(p_{xy}\in\mathcal P_\lambda\) and **every** height of this seed is admitted above the whole polygon. The supporting inequality at \(k_q\) gives
\[
 (q_{xy}-p_{xy})\cdot\nu_{0,xy}\ge r_w|\nu_{0,xy}|^2 .
\]
It follows \(|\nu_{0,xy}|<.583,\ \nu_{0,z}>.812\). The new housing normal has positive dot with \(n_\lambda\), since the sign of the dot is that of
\[
  \nu_{0,z}(1+g(q_{xy})\cdot g_i)-\nu_{0,xy}\cdot g_i
                        >.812-.583(.790)>0 .
\]
It cannot oppose the mast normal. Finally, two mast normals can be opposed only when both their true axial components are zero. This happens on the straight cylinder and its endpoints; opposed normals there imply a transverse distance \(2\rho_{\rm shaft}\ge1.108\). This includes all pairings. The preceding shape estimates give the strict principal bound \(<1/.51\), and the criterion proves a uniform two-sided reach \(\ge .51\) along the full phase path.

## Initial diameter and a point separated from the entire initial image

At \(\lambda=1\) the Euclidean horizontal radius of the housing is at most
\(R_B=5.96\sec(\pi/8)+1.75<8.21\). Its unsheared height range has width 3.52. Write \(G_0=\sqrt2(.28)\). For arbitrary horizontal points \(\xi,\eta\) of this housing, evenness gives
\[
 |S_1(\xi)-S_1(\eta)|\le G_0\min(|\xi-\eta|,|\xi+\eta|),\qquad
 |\xi+\eta|^2\le4R_B^2-|\xi-\eta|^2 .
\]
Setting \(v=\sqrt{4R_B^2-|\xi-\eta|^2}\), their full squared distance is at most
\[
 4R_B^2-v^2+(3.52+G_0v)^2\le4R_B^2+{3.52^2\over1-G_0^2}
                                                     <16.87^2 .          \tag{5}
\]
This pays the diagonal between the opposite sides and two different floors.

Let \(c_\mathrm{tip}=c_1+Hn_1\). Its horizontal radius is
\(\sqrt2(C-Hk/\sqrt{1+2k^2})<.77\); its height is positive and \(<11.06\) by the estimate on \(P(C)\). The whole original housing lies below this height, since \(S_1(\xi)\le G_0 R_B<3.26\). At a housing radius \(\rho\le6.4\) its distance to \(c_\mathrm{tip}\) is \(<\sqrt{(6.4+.77)^2+(11.06+3.52)^2}<16.26\). If \(\rho\ge6.4\), we instead use
\[
 S_1(\xi)\ge k[(|\xi_1|-L)_++(|\xi_2|-L)_+]
           \ge k(\sqrt{\rho^2-L^2}-L)>1.13 .
\]
If the smaller coordinate is at most \(L\), this is immediate; with both at least \(L\), their sum at fixed radius is minimized at the endpoint of the corresponding arc with smaller coordinate \(L\). This puts the distance to \(c_\mathrm{tip}\) below
\(\sqrt{(8.21+.77)^2+(11.06+3.52-1.13)^2}<16.20\). Add \(<.565\) for every upper crown point of positive axial normal; its remaining vertical portion is part of the same straight cylinder. The center of the foot \(c_1\) has radius \(<4.74\) and height \(<1.01\); its distance to any housing point is \(<\sqrt{(8.21+4.74)^2+4.54^2}<13.73\) by the full housing height range. Every foot point is within \(\sqrt{a_m^2+.531^2}<1.21\) of \(c_1\). Distance to a fixed point is convex along the entire center segment from \(c_1\) to \(c_\mathrm{tip}\); adding the shaft radius covers the cylinder. Two points of the mast are less than 14 apart by its axial and transverse extents. Thus (5) is a strict upper bound \(D_0<16.87\) for the diameter of the entire unmarked initial sphere.

The lower bound for held displacement is a **point-to-whole-image** bound. Put \(e=(-1,1,0)/\sqrt2\). Initially \(c_1\cdot e=n_1\cdot e=0\); every shaft and crown point has \(e\)-coordinate \(<.565\). At \(\lambda=\lambda_*\), \(c_{\lambda_*}\cdot e\ge0\), and
\[
 n_{\lambda_*}\cdot e=
 {k(\lambda_*h_{\lambda_*}'-f_{\lambda_*}'/\lambda_*)\over
            \sqrt2\sqrt{1+2k^2}}>.334 .
\]
Here \(h'_{\lambda_*}\ge1,\ f'_{\lambda_*}<.837\) on this tile. Choose the true crown support point in direction \(e\); its \(e\)-coordinate exceeds \(10.8(.334)+.545\). Its distance from the entire initial shaft and crown is \(>3.58\). Its own height is at least \(H f_{\lambda_*}'h_{\lambda_*}'/\sqrt{1+2k^2}-.565>7.8\). Every initial housing point has height \(<3.26\), and every initial foot point has height \(<1.01+.531+1.085<2.63\). This proves held Hausdorff distance \(>3.58\) for the entire closed images in the fixed grip frame. No assumption on material pairing in the Hausdorff infimum is used.

To exclude even reflection-allowed global matching, insert four arbitrarily small fixed bumps in disjoint subdisks of the *lower*, central flat floor. In a neighborhood of the \(i\)th center use a smooth static offset of height \(h_i\) plus a nonzero sufficiently small multiple of \(|(x,y)-(x_i,y_i)|^{2+\beta_i}\), then cut off smoothly. Use four distinct \(\beta_i\in(0,1)\), three noncollinear horizontal centers and heights \(h_i\) making the four actual centers affinely independent. The entire phase family is identical there. Elsewhere the original spatial surfaces are locally \(C^{2,1}\) or better, including mast junctions (use the smooth convolved meridians of R1067). At the unique center of each type the graph has critical Hessian Hölder exponent \(\beta_i\), invariant under rigid motions as follows also in the spatial tangent-plane graph chart. Any congruence of the two images must fix all four marked points individually, hence it is the identity. The preceding support point excludes that identity. For these compact sets the infimum over \(E(3)\) is positive: along any hypothetical sequence with distance tending to zero translations are bounded, and the orthogonal factors have a convergent subsequence.

All margins used for the family are strict below \(R=.51\). In particular one can take the four bumps sufficiently small in \(C^2\) to retain a true uniform tube of radius .508. For completeness, for \(C^2\) perturbations tending to zero and phases in the compact interval, extract a convergent phase. Principal curvatures at the limit are strictly below \(1/.51\); thus the normal coordinates have uniform local injectivity on the compact substrip \(|t|\le .508\), also for sufficiently close \(C^2\) perturbations by the uniform invertibility of their differentials in fixed local charts. A collision in this substrip would then have distinct limiting feet at that phase, contradicting injectivity on \(|t|<.51\). The reach of the perturbed surface follows by nearest-point normality. The same choice preserves \(D_0<16.9\) and the whole held distance \(>3.57\); the original grip has diameter \(2.5\sqrt2>3.53\). Consequently for this *one* marked material family
\[
       {\rm reach}\ \ge .508>.03D_0,\qquad
       \delta_{\rm held}>3.57>.2D_0,\qquad
       {\rm diam}(\hbox{fixed open grip})>3.53>.2D_0,\qquad
       \delta_E>0 .                                                        \tag{6}
\]
Both exact faces retain their original metrics, including the marked floor.

## A definite cost on the remaining curved return

At a seed label with \(y=B+\delta,\ z=z_c,\ x=2.12\), just the positive \(y\) constraint is active (the diagonal sum is \(8.08<\sqrt2B\)); there is a genuine interval extruded along \(x\). In the regular coordinates \(x,z\), solve (3) for \(y=y(z)\). The derivative at \(z_c\) vanishes, with nonzero second derivative. The transformed convex curve has horizontal outward normal at this point. After adding \(r_w\) times this normal, its true \(z\) tangent is a *positive* multiple of \(e_z\), because the tangent stretch at an exterior convex parallel is positive; after the shear it is still in direction \(e_z\). Its \(x\) tangent after both operations is \((f'_\lambda(x),0,\lambda k)\). The actual cosine between these two marked directions is therefore \(\lambda k/\sqrt{1+k^2}\). Between the initial and final phases it changes by \(1.2k/\sqrt{1+k^2}>.323\).

If \(\|g_0^{-1/2}(g_\lambda-g_0)g_0^{-1/2}\|_{\rm op}\le\varepsilon<1\), the cosine between any two nonzero material vectors changes by at most \(2\varepsilon/(1-\varepsilon)\), by expanding its bilinear numerator and using the two-sided product-of-norms bound. At \(\varepsilon=.13\) this upper bound is \(<.299\). Thus at this physical return point the actual full metric error at the end is \(>.13\). None of (6), full second-jet sewing, or the metric identities on two entire material disks removes that discrepancy. The outstanding problem on this input is to replace the curved return while paying the three coefficients on the same material annulus and matching its two genuine marked boundary jets and positive normal tube. The visible displacement already occurs on the exactly isometric upper disk.
