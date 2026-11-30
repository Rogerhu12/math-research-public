# R1105. Travel along the real cap geodesics forces additional support extrema at fixed thickness; a two-peak metric pays the area test for every possible complete lip

R1102 paid all its height certificates in which the known points came from the rectifying wall and the two filled faces on the \(.036\)-depth metric. An exact thick completion would also supply points in the previously free rounded lips. Their positions are unknown, but their initial unit conormals, intrinsic distances and maximum possible spatial turning suffice to put some of them too far out. Their height maxima cost more positive Gaussian curvature than the whole metric possesses. This also excludes vanishing uniform Gram and mark errors with the required lower reach. We give both a convex-lip proof with a generous margin and a sign-free estimate, which works for a low-regularity metric limit. No derivatives of measured Gram errors and no numerical lower threshold such as \(10^{-6}\) enter.

We then give a different fixed metric whose budget covers the support certificate simultaneously for **all** possible positions of both complete rounded lips subject to their known material lengths. The physical comparison still has the two genuine bending faces, nonplanar exactly isometric wall, large held displacement of that same wall, an actual fixed open grip and a whole signed tube. The upper shoulder and its lip are still one spatial boundary value problem on the new metric.

## 1. The first radial material segment after a true complete face

Use R1096/R1101 and the final \(d_b=.036\) metric of R1102. In particular \(w=.38,\ r=.228,\ U=2.75,\ D_0>6.71\). The original lip is made by turning the core through \(\pi/2\), using a nonnegative convolution of curvature \(1/.007\) supported on a segment of length \(.007\pi/2\) with a probability kernel of halfwidth .0001, followed by its genuine outward spatial parallel at \(r\). The true meridian between its near vertical and far horizontal edges has length \(L_{\rm lip}=L_{\rm core}+r\pi/2\): in the convex turn, the differential of the exterior parallel multiplies original arclength by \(1+r\kappa_m\), where the meridian curvature \(\kappa_m\ge0\). Therefore
\[
       .358<r\pi/2\le L_{\rm lip}
                \le (r+.007)\pi/2+.0002<.370 .                      \tag{1}
\]
Use the endpoints of the smoothed turn as its core edges; any constant-tangent portion of the horizontal face is included with that face. The original metric on this whole turn has orthogonal form \(du^2+H(s,u)^2ds^2\), with \(H>0\), in R1102 section 6. Each \(s=\mathrm{const}\) is a unit material geodesic for the whole length, including the matching initial face rim. This is a statement about the frozen complete metric, not a choice of speed for a trial position.

For each horizontal unit \(n_h=(\cos\phi,\sin\phi)\) choose the mark with this original outward horizontal normal on the far-rim convex contour. Its unbent horizontal position attains that directional support. The conormal of the initial face pointing out of the face along the returning meridian is \(n_h\). At a positive phase its true spatial conormal is \(D{\cal B}_t(n_h)\), where \({\cal B}_t\) is the actual whole cylindrical bend of that face. The parent input permits and we fix the nonzero perturbation so that its angle on the complete faces is less than .001 throughout, as well as the previously fixed displacement \(<.005\), and \(\sup|W_y-e_z|<.0001\). These are upper bounds on the original small fixed perturbation, never changed with a spatial refinement. Equivalently the result applies to every permitted choice satisfying these quantitatively specified bounds. In particular the initial unit conormal is within angle .001 of \(n_h\) in actual space, including on the inverted lower face. Formula (1) leaves room to go a distance
\[
                         h=.310,\qquad R=.200
\]
along the **unprescribed** lip from the prescribed rim, following this labeled material meridian.

The required \(.03 D_0\) reach exceeds .2013. On an exact completion, along the real spatial image of this meridian the unit tangent \(T\) changes at angular speed at most \(1/R\). Indeed the curve is a surface geodesic and its normal curvature is bounded by the reciprocal reach. At spatial arclength \(v\in[0,h]\) its angle to the fixed \(n_h\) is at most \(.001+v/R\le1.551<\pi/2\). Hence the endpoint has horizontal projection in direction \(n_h\) greater than its true starting one by at least
\[
 R[\sin(1.551)-\sin(.001)]>.199.                                  \tag{2}
\]
The absolute change in its axial coordinate costs at most
\[
 R[\cos(.001)-\cos(1.551)]<.1962 .                                \tag{3}
\]
Both bounds are in the same physical position, with no assumption that the material meridian remains planar. They depend on the **whole lip's intrinsic geodesic**, its true face conormal and its spatial bound on turning. Adjusting each material speed in a separate axial drawing cannot change these requirements for exact immersions.

In a \(C^2\) path one also has a favorable one-sided version of (3). The initial positive lip is strictly convex in its open turning part: its meridians turn strictly under a kernel positive in the interior of its support, and its horizontal curvature is strictly positive before the horizontal tangent endpoint. Its outward second form is negative definite there, and remains of that sign in an exact path from the initial surface. One can alternatively fix the sign from the neighboring bent face with \(\theta'(Y)<0\), whose full boundary tensor is nonzero even where an individual section is asymptotic. Its outward normal starts within .001 of the corresponding vertical, and its spherical travel is at most \(h/R\) along the selected segment. On the lower lip its vertical component thus remains negative, and \(z''=b(T,T)N_z\ge0\). The lower point cannot drop by more than \(h\sin(.001)\); the inverted inequality holds above. The sign-free proof below needs neither this stronger bound nor persistence of sign for nonsmooth limits.

## 2. Extrema for both signs of a full spatial direction

At the terminal phase let \(A_\phi=|\cos\phi|,\ B_\phi=|\sin\phi|\). The raw horizontal support of the centered face-generating polygon minus that of the wall-generating one is \(\min(.8A_\phi,A_\phi-\sqrt{.96}B_\phi)\). In comparing the baseline face rim and a wall-edge circle, subtract at most \(.228+.0072\) for the difference of their horizontal parallels, \(.001221+.001681\) for the two actual support convolutions and .010 for the two nonplanar motions. The total is less than .249. Along with (2) this gives a true lower bound
\[
                 D(\phi)=\min(.8A_\phi,A_\phi-.98B_\phi)-.050       \tag{4}
\]
for the horizontal advantage of the new lip point over the maximum horizontal projection of the whole corresponding wall-edge circle. Centers cancel. Faces have baseline heights \(\pm H_1\) with \(H_1-w<1.58+.0072+.228=1.8152\). For the face and wall on the side unfavorable to a slope \(\ell\), the worst axial cost relative to the wall edge \(y=-\operatorname{sign}(\ell)w\) is \(H_1-w+.010+.1962<2.022\). Thus whenever
\[
                  .00011<|\ell|,\qquad 2.022|\ell|<D(\phi),        \tag{5}
\]
the marked meridian supplies an interior point beyond that edge whose height for \(n=(n_h,\ell)/\sqrt{1+\ell^2}\) exceeds the **whole** edge maximum. The material disk on the other side of the same separator also has such a point. Start at an attaining mark of this edge and move into the actual wall in the favorable material \(y\) direction. Since \(W_y\) differs from \(e_z\) by less than .0001, the derivative has strict sign for the unnormalized height when \(|\ell|>.00011\). One may choose a point strictly off the separating circle in each of the two open material components.

For reference, the favorable convex sign described in section 1 permits replacing 2.022 by 1.83 in (5). We retain 2.022 for the following estimate. Use \(I=[0,.20]\cup[.202,.74]\) in the first quadrant, with all its reflected azimuths. The function \(D\) is positive there; the switch between the two branches is in the omitted gap. The first two estimates needed for area are
\[
                 \int_I D>.359,\qquad \int_I D^3<.148 .            \tag{6}
\]
For the first use
\[
 .8\sin(.20)-.050(.20)
       +[\sin\phi+.98\cos\phi-.050\phi]_{.202}^{.74}
                   >.14893+.2102>.359 .
\]
The displayed elementary bounds follow, for example, from alternating Taylor bounds for sine and cosine through powers seven and eight on \([0,.74]\) (with the next term bounding the error). For the second, the first interval contributes at most \(.20(.75)^3=.084375\). At .202 the second branch is less than .735 and on its whole interval the derivative is at most \(-1.15\), since \(\sin\phi+.98\cos\phi>1.15\) there. Extending the decreasing positive-part linear majorant to zero adds at most \(.735^4/(4\cdot1.15)<.0635\). The two bounds give (6).

The spherical area element is \((1+\ell^2)^{-3/2}d\ell\,d\phi\). With \(c=2.022\), the area of the antipodally symmetric directions thus forced is at least
\[
 8\int_I {D\over\sqrt{c^2+D^2}}d\phi-.00044\pi
 \ \ge\ \frac8c\left(.359-\frac{.148}{2c^2}\right)-.00044\pi
 \ >1.346 .                                                        \tag{7}
\]
We used \((1+x)^{-1/2}\ge1-x/2\) and removed even the full equatorial belt of excluded small slopes. In contrast the exact entire initial metric has surplus
\[
        \int(K_0)_+\,dA_0-4\pi
        =8\pi\sin\arctan(3\sqrt3\pi\cdot.036/(4\cdot2.75))<1.344.
\]
There are two distinct interior height maxima for each of (5) and two minima using its antipode. At generic Gauss values every such extremum has positive curvature. Integrating the preimage count over \(n\) and \(-n\) therefore requires surplus at least (7), as in R1102. This proves the claimed strict obstruction. The older \(<1.297\) test on the physically prescribed subset has not been contradicted: here genuine free-lip points were forced out by their geodesic tangent expenditure.

## 3. Fixed-reach limits still have the required geodesic tangent bound

More generally the joint uniform relative Gram and marked-position discrepancy cannot tend to zero on the \(.036\) metric with a reach lower bound \(R=.200\). For the marks in this statement retain the whole actual wall and both actual filled faces. From such a sequence the limiting argument in R1102 gives a \(C^{1,1}\) material immersion \(F\) of the exact original metric \(g_0\), equal on the marks to the prescribed map. Its a.e. extrinsic curvature equals \(K_0\). The Lipschitz Gauss area formula and the regular height count in that proof therefore apply. We verify the stronger tangent curvature bound needed along the *specific* radial lines: it does not require pointwise regularity of their second forms, and a nonsharp multiple of \(1/R\) would not suffice in (7).

For any sufficiently short closed subsegment of a fixed unit \(g_0\)-geodesic choose its endpoints in a strongly convex normal neighborhood and short enough that this segment is globally the unique \(g_0\)-minimizer between them. For each approximant take an actual marked minimizing geodesic between these endpoints, parametrized at constant \(g_i\)-speed on \([0,1]\). Its length tends to the original segment length \(d\) by the uniform metric comparison. The material paths are equi-Lipschitz. Any uniform subsequential limit has length at most \(d\) and has the same endpoints; the same argument on subintervals or the Lipschitz bound by \(d\) gives the constant-speed parametrization of the unique original minimizer. Thus their spatial images converge uniformly to this particular \(F\)-geodesic. Their spatial velocities are equibounded and Lipschitz with constants at most \(d_i^2/R\), by the curvature of the genuine embeddings and the exact geodesic equations on their images. Passing to a \(C^1\) subsequence shows that the limiting unit-speed spatial curve has Lipschitz tangent with constant \(1/R\). Cover the original .310 segment by such short neighborhoods; their tangent representatives agree, so the same local bound holds everywhere and integrates to the asserted angular travel bound. The limit is differentiable across the marked face rim by its \(C^{1,1}\) regularity, giving the required true conormal there. Estimates (2), (3), (5)–(7) now apply to its actual lip, including both favorable wall interiors. This proves the contradiction without passing any Gaussian curvature signs of the approximants to the limit. It proves existence of a positive lower separation and supplies no effective bound at \(10^{-6}\).

## 4. A different initial protector with high integrated curvature and small excursion

Use the same physically marked wall, bent filled faces, cap turn and spatial return clock as in R1096. Change only the one fixed original protective profile and the matching physical comparison support. Normalize depth by \(\alpha=\zeta/U\) and let \(P=1/2\). We prescribe \(f''\) rather than a sinusoidal height. Choose a smooth even \(P\)-periodic function \(a\) with \(0\le a\le1\), positive except at multiples of \(P\), equal to one at distance \(\ge.003\) from these multiples and vanishing to order two there. For specificity one may smoothly interpolate a positive constant times the squared distance near each multiple to one in the .003 neighborhood. Take a smooth nonnegative \(P\)-periodic pulse \(b\) supported at distance \(<.008\) from \(P/2+P\mathbb Z\), symmetric about each peak and strictly increasing from its support edge to its center. A positive multiple of the ordinary compact bump \(\exp(-1/(1-(x/.008)^2))\) in its support suffices. Set
\[
  k_* = .90 a-B b,\qquad B=.90\,\frac{\int_0^P a}{\int_0^P b},
  \qquad f'(\alpha)=\int_0^\alpha k_*,\qquad
           f(\alpha)=\int_0^\alpha f' .
\]
Here \(k_*\) is a normalized-depth second derivative, not a physical principal curvature. It has integral zero on a period and is symmetric about both endpoints and midpoint. Hence \(f'\) is odd about those points and \(f\) is \(P\)-periodic. The derivative \(k_*\) of \(f'\) has one positive-to-negative crossing before its central peak and its mirror crossing after: on this support \(a=1\) and \(b\) is strictly monotone up to the center; some negative values are necessary for zero mean. Therefore \(f\ge0\), increasing on the first half-period and decreasing on the second. At every trough \(f,f',f'',f'''\) vanish. In particular both material ends match the original vertical two-jets of the baseline offset. We have
\[
  f''\le.90,\quad \max f\le.90(.25)^2/2<.0282,\quad
  f'(.240)\ge .90(.240-.003)>.2132 .                            \tag{8}
\]
The height bound follows by integrating the upper acceleration from the trough to the peak. The possibly much larger **negative** second derivative on the narrow reset is a finite smooth function. The two peaks and all widths are fixed at the initial phase, without a frequency limit.

In the new original metric set \(d_c(\zeta)=f(\zeta/U)\). As before the angle satisfies \(\tan\alpha_m=d_c'\), and \(e_u=\sin\alpha_m\) on the true exterior parallel. On each of the two periods \(e_u\) increases from zero to \(p_*>0\), decreases through zero to \(-p_*\), and returns to zero, with
\[
  p_*\ge \frac{.2132/2.75}{\sqrt{1+(.2132/2.75)^2}}>.0772 .
\]
One protector therefore has \(\int(e_{uu})_+du=4p_*\); there are two actual protectors. The lips and faces again have no negative curvature initially. The full positive-curvature surplus is consequently
\[
              \int_M(K_0)_+\,dA_0-4\pi=16\pi p_*>3.87 .           \tag{9}
\]
All support and Gauss-budget assertions henceforth concern this single changed metric.

## 5. A uniform upper bound even when the complete lips can bend in any admissible way

For an arbitrary phase retain the prescribed positions of the actual wall and both actual filled faces. Give both finite rounded lips **arbitrary** placements agreeing continuously with these face boundaries and respecting the unlaxed true meridian lengths. In particular an exact immersed realization is covered, and nothing in this upper bound assumes it has been found. Each lip point belongs to its fixed original radial meridian and is within true spatial chord distance \(<.370\) of its own marked face rim, by (1). The entire physical lip, not just one newly forced point or one azimuth, is covered. The same bound holds if the chosen placement is radial-length nonincreasing. The rest of the protectors remains wholly free.

Allow any wall-contained material Jordan curve separating the two faces, depending on phase and spatial direction. Suppose a point from the prescribed wall, a filled face or either complete admissibly placed lip lies above the maximum height on this separator on **each** material side. For \(|\ell|>.00011\) monotonicity of the wall heights on true \(y\)-lines forces the unfavorable side's exceeding point to come from its own face or lip. Further, the separator meets every material angular line \(s=\mathrm{const}\), or else that line would join the two ends through the complement. Its maximal unnormalized height is at least the moving baseline horizontal support minus \(.005+(w+.005)|\ell|\). The unfavorable face cannot have larger horizontal support than its raw original support plus \(b-r\) and the .005 bend and convolution errors; its unfavorable axial height costs at least \(H_t-.005\). The additional lip displacement in the *same* unnormalized height can be at most \(.370\sqrt{1+\ell^2}\), by its actual spatial norm. These statements apply as well to disjoint separating cuts giving separate favorable points beyond the two wall edges. With \(\Delta=h_0-h_t\) in the reflected horizontal quadrant and \(H_t-w-.010>1.728\) we thus have the necessary inequality
\[
             1.728|\ell| < \Delta-.210+.370\sqrt{1+\ell^2}.        \tag{10}
\]
Here \(-.210\) retains the difference \(r=.228\) in horizontal baseline radii after .010 and the two convolution errors \(<.003\); the inward core-lip spend can only lower the face support. Both nominally rigid faces and true perturbations at their moving heights enter this comparison. A separate worst-case bound for axial and horizontal movement of the unknown lip would waste a significant part of the curvature budget.

Since \(\Delta\le.8\), (10) first requires \(|\ell|<.60\): at .60 its left side is 1.0368 while the right is at most \(.590+.370\sqrt{1.36}<1.022\), and the left increases faster thereafter. Hence \(\sqrt{1+\ell^2}\le1+.30|\ell|\). This gives
\[
                         1.61|\ell|<\Delta+.160 .                 \tag{11}
\]
For every phase and reflected quadrant,
\[
 \Delta=\min((1-a_t)\cos\phi,\cos\phi-d_t\sin\phi)
         \le F(\phi)=\min(.8\cos\phi,(1-\sin\phi)\cos\phi),
\]
by maximizing the minimum as \(a_t=\cos\theta,\ d_t=\sin\theta\), or directly from R1102. The envelope \(F\) is nonnegative. Its integral is \(<.481\): \(\int_0^{\pi/2}(1-\sin\phi)\cos\phi=1/2\), and already \([0,.20]\) saves \(.2\sin(.20)-\tfrac12\sin^2(.20)>.019\). Thus (11) and the four reflected sectors enclose all such directions in a uniform spherical set of outer area at most
\[
        \frac8{1.61}\left(.481+.160\,{\pi\over2}\right)
                    +.00044\pi<3.65<3.87 .                         \tag{12}
\]
The small added equatorial belt includes all exceptions to the monotone-wall argument. The estimate is for the union over *all* the wall cuts and even all permissible simultaneous spatial locations of the lip points. An excess-height certificate based on the wall, filled faces and entire lips is thus within (9) for every phase on this changed input. This does not bound extrema originating elsewhere on the free protectors, multiplicity higher than two per sign, or the curvature required by other boundary equations.

## 6. The same physical geometry and the full remaining boundary problem

Insert \(f(\alpha)\) in the actual support interpolation between the equal-perimeter moving and original polygons, just where R1102 used \(.036\sin^4(\pi\alpha)\). Its only curvature cost in the exterior-ray proof is its **upper** second derivative. From (8)
\[
 h_{zz}\le\frac{4.2\sqrt{.96}+.90}{1.51^2}<2.20 .
\]
This gives the all-pairs exterior support inequality on the entire core in R1102, including the cylinder and both truly convex rounded tips. Hence its exterior level at .228 has two-sided normal product to at least \(\min(.228,1/2.20-.228)>.2265\). Uniformly small nonzero marked \(C^2\) perturbations to the full nonplanar wall and bent faces and their existing matched collars preserve the normal product to .224 by local normal invertibility and compact global separation. The pulse stays in a fixed smooth shape, so large finite negative core acceleration has not been transferred to a false bound on the curvature of the physical level. The true initial diameter is \(<2\sqrt{(1.221+.25+.0282)^2+3.366^2}<7.38\) and \(>6.71\) by the two fixed face levels \(2(w+U+.228)\). Consequently the same actual whole path has reach \(>.03D_0\).

The former held calculation used only an upper bound .036 on the protective core's extra horizontal support. Its twelve lower distances in R1102 section 5 are therefore still valid, including both caps and any off-meridian foot. They give actual held \(>1.715-.228-.005=1.482>.20D_0\). The same true fixed open grip on the exact wall retains its diameter \(>1.54\). Terminal maximal radius is \(<1.932+.0282\) horizontally and height \(<2.196\) before the small joins, so the terminal diameter is \(<5.92\). The diameter gap proves positive Hausdorff separation after all improper as well as proper rigid motions. These bounds refer only to the genuine complete physical comparison, not to arbitrary admissible lip positions in (12).

For completeness \(f'^2\le2(.90) f\): use semiconcavity on the entire periodic real extension at the displacement \(-f'/.90\) and nonnegativity at that displaced point. Consequently \(e\ge d_c-rd_c'^2/2\ge0\) on the original protector; its genuine initial material length is at least \(U\) since the exterior parallel changes the total length by zero times \(r\) between its equal end tangents. Its original metric dominates the flat covering-slab metric. The actual marked edges and their periodic short comparison of R1096 therefore keep their simultaneous full path test on this changed input. On the first negative interval of the original protector the optical advance of one named guard front before the first positive ring is at least
\[
 \sqrt{\frac{1-r(.90)/U^2}{1+4(.0282)}}\int_{.003}^{.240}\sqrt{.90}\,d\alpha>.20 .
\]
Here \(k_{\rm core}\le .90/U^2\), \(H\le1+4(.0282)\), and R1101's exact change of meridian variable gives the integrand \(\sqrt{f''}\sqrt{1-r k_{\rm core}}/\sqrt H\) in the angular optical distance. Thus the two fronts in either named initial guard of total width \(<.256\) meet before the elliptic ring. This only exhausts those two known ordinary guards.

On the actual terminal right-normal comparison meridian, the total core horizontal variation costs at most \(.801+4(.0282)<.914\), accounting for both full positive bumps and their returns. The axial gap is \(<1.58\), the signed total turn between vertical ends is zero, and the two true small grafts can change length by \(<.010\). In contrast its original material meridian has length \(\ge2.75\). Therefore the actual comparison has a point with relative radial squared speed \(<(2.504/2.75)^2\), giving Gram error \(>.17\). The new allowance and the recovered original geometric bounds do not correct this error.

The whole upper annulus from \(W(s,w)\) to the actual upper disk, including both protective peaks and the rounded lip, still has \(g_0=du^2+(1+\kappa_0 e)^2ds^2\) with \(H=1+\kappa_0e>.059\). On the new metric \(e\) is calculated from \(f\); one must not substitute its old single-peak value in the Gauss residual or the spatial integration. In the single marked frame of R1102 the actual equations for \(k=b_{uu},\tau=b_{su}/H,A=b_{ss}/H\) are
\[
 \tau=H^{-2}\left(\tau_0+\int_0^u Hk_s\,dv\right),\quad
 A=A_0+\int_0^u(\tau_s+H_v k)\,dv,\quad
                     k A-H\tau^2+H_{uu}=0 .
\]
All functions are angularly periodic. At the wall \(Q=1+w\eta'\) and the true starting triple is \((-\eta^2\kappa/Q,\eta\kappa/Q,-\kappa/Q)\) at its marked ruling foot. At the face the required triple is \((\theta' n_Y^2,-\theta't_Yn_Y,H\theta't_Y^2)\) from the true disk, where \(n_Y,t_Y\) are the original planar outward unit normal and tangent components. The spatial radial frame equations and position integral of R1102 must hit the actual cap position and the two marked cap tangents pointwise around the ring. The inverted half uses that single solution. The new obstruction shows why checking all endpoint distances, even along with the two rim tensors and all initially marked support tests, can miss conditions inside this very boundary problem. An exact solution of the changed system and a whole-shell convergent positive-tolerance realization remain open.
