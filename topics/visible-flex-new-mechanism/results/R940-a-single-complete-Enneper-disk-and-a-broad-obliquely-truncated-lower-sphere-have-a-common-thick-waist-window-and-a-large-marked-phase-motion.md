# One full saddle disk and a stationary lower shell with an oblique spherical cap

Work in units \(C=1\). The upper Enneper disk \(P_h=z-\bar z^3/3,\ P_z=\operatorname{Re}z^2\) has material radius \(q=43/50=.86\), center \((0,0,H)\) with \(H=1.71\), and phase action \(P_t(z)=He_z+U_{-t}P(e^{it}z)\). Its metric \((1+|z|^2)^2|dz|^2\) is common to every phase, including its regular center. Its sharp focal radius is \(1/2\) and it admits the complete two-sided strip up to that radius by the [explicit secant inequality](R940-the-entire-small-Enneper-disk-has-a-sharp-focal-radius-normal-strip-by-an-explicit-two-point-polynomial-inequality.md). Here we use only \(r=.45\).

The true lower body has a spherical open equatorial collar of radius \(b=1.30\). The unknown upper connecting annulus has only two boundaries: the complete outer circle of this Enneper disk and the equatorial circle. At the equator the upper material meridian points towards \(-e_z\), with second derivative \(-e_r/b\) in unit speed. These are the true first two derivatives of the static sphere along this seam. The stationary lower half is allowed to have a nonrotational metric below the seam: it is the same material surface at every time. The only missing metric construction is the upper annulus, whose three coefficients in the chosen coordinates should be independent of the angle.

## The entire lower body

Set \(a=.80,\ d=3,\ k=.59,\ r_0=.50,\ \delta=.025,\ n_*=(3/5,0,-4/5)\). Begin with the two balls \(B(0,a)\) and \(B(-dn_*,d+k)\). Replace their intersection by the smooth convex sublevel body \(K\) of
\[
 F(x)=|x|^2-a^2+\eta(2d\,n_*\cdot x-\zeta),\qquad
 \zeta=2dk+k^2-a^2=3.2481 ,
\]
where \(\eta(s)=0\) for \(s\le-\delta\), \(\eta(s)=s\) for \(s\ge\delta\), and inside this window
\[
 u=(s+\delta)/(2\delta),\qquad
 \eta(s)=2\delta(7u^5-14u^6+10u^7-\tfrac52u^8).
\]
Thus \(0\le\eta'\le1,\ \eta''\ge0\); indeed \(\eta'=35u^4-84u^5+70u^6-20u^7\). The function is \(C^4\), lies between \(\max(s,0)\) and \(\max(s,0)+\delta\), and \(\operatorname{Hess}F\ge2I\). The enclosed \(K=\{F\le0\}\) is contained in both balls and contains \(B(0,.58)\): on that ball the two squared-distance inequalities have margins at least .0717 and .3036, larger than \(\delta\). The zero set is regular by strict convexity and the nonempty interior. Restore the ball \(r_0B\) to form \(S=K+r_0 B\). It is a smooth strictly convex body with all principal radii greater than \(r_0\), and
\[
 B(0,1.08)\subset S\subset B(0,1.30).
\]
The inner and outer normal strips through distance \(r<r_0\) are the nested convex boundaries of \(K+(r_0+s)B\), \(-r\le s\le r\).

For every upper-hemisphere normal \(n_z\ge0,\ n\cdot n_*\le .6\). At \(x=.8n\) the second squared-distance function minus the first is at most \(6(.8)(.6)-3.2481<-\delta\). The whole upper hemisphere and an open neighborhood of its equator are literally the original sphere of radius \(b\). Take as stationary hardware only the *lower* half of its boundary. Its signed offsets throughout \([-r,r]\) lie in \(z\le0\). Indeed each offset has positive radius matrix \(Q+sI\); along a Gauss meridian of angle \(\gamma\) increasing into the lower half its height derivative is \(-\sin\gamma\langle (Q+sI)e_\gamma,e_\gamma\rangle<0\), starting at zero at the common horizontal equator.

The stationary shape change across bearings has a macroscopic extent. In the \(n_*\) direction the support of \(S\) is \(k+r_0=1.09\); the boundary there is the actual second sphere. In the direction \(U_{\pi/2}n_*\) its support is \(b=1.30\), since the two normals have dot product .64 and \(6(.8)(.64)-3.2481<-\delta\). Both support points lie on the retained lower half. A rotation of the stationary shape that aligns the quarter-turned upper disk therefore moves one of its supporting planes by **.21**. There is a whole spherical patch with fixed center \(C_*=-3n_*\) and radius \(4.09\). For every normal within .14 radian of \(n_*\), the second sphere point \(x=-3n_*+3.59n\) has squared norm \(.59^2+21.54(1-\cos .14)\) or less, which is below \(.80^2-\delta\). In this whole patch only the second ball is active.

An equivalent sampling formula takes a unit ray \(v\) with \(v_z\le0\). Its unique core radius \(T\in[.58,.80]\) solves \(T^2-a^2+\eta(6T n_*\cdot v-\zeta)=0\). The derivative in \(T\) is positive whenever the smoothed term is active, as then \(n_*\cdot v>0\). The actual lower position and normal are
\[
 N=(Tv+3\eta' n_*)/|Tv+3\eta' n_*|,\qquad X=Tv+r_0N.
\]
These unit rays cover precisely the retained lower surface. The unused northern rays give the exact upper reference hemisphere.

## All hard balls and the compulsory initial hull

For \(\rho=|z|\) the upward upper normal is
\(N_h=-2\bar z/(1+\rho^2),\ N_z=(1-\rho^2)/(1+\rho^2)\).
All signed centers, and the upper surface itself, have height at least
\[
 H-q^2-r(1-q^2)/(1+q^2)>.902>2r .
\]
To maximize \(\rho^2+r(1-\rho^2)/(1+\rho^2)\) take \(\rho=q\), since its derivative in \(\rho^2\) is \(1-2r/(1+\rho^2)^2>0\). Thus all opposite centers and all ordered signed point-to-ball distances across the two actual pieces have strict margin at *every* phase. Their open radius-\(r\) normal strips are disjoint and each piece already has its internal strip.

The initial convex hull of all prescribed surface points **and their mandatory interior balls** has diameter less than 4.38. For the upper surface take \(x_0=q-q^3/3,\ f=2q/(1+q^2),\ n=(1-q^2)/(1+q^2), A=q^2\). The maximum norm of a surface point is \(\sqrt{x_0^2+(H+A)^2}<2.54\), and that of an interior center is \(\sqrt{(x_0+rf)^2+(H+A-rn)^2}<2.63\). To see the maximum locations, put \(y=\cos(2\arg z)\). For an interior center the squared norm is a concave quadratic in \(y\) with quadratic coefficient \(-\rho^4/3\) and linear coefficient \(2\rho^2[H-rn(\rho)+(2r/(1+\rho^2))(1-\rho^2/3)]\); its maximum is at \(y=1\). The two positive coordinates there are increasing in \(\rho\), the horizontal derivative being \((1-\rho^2)[1+2r/(1+\rho^2)^2]\). Put \(r=0\) for the original positions. All balls belonging to the lower piece are contained in \(S\) when they are the prescribed interior balls, and \(S\subset B(0,1.30)\). The cross diameter is therefore below \(2.63+.45+1.30=4.38\). For any point or interior center on the upper piece, relative to its own pole the horizontal norm is at most \(q+q^3/3+r\), and the absolute vertical component at most \(A+rn\). Thus its own complete ball-and-point hull has diameter bounded by \(2\sqrt{(q+q^3/3+r)^2+(A+rn)^2}+2r<4.35\). The lower diameter is at most 2.60.

One explicit closed **diameter budget for the free positions** is the convex hull of the preceding hard hull and \(B(0,1.40)\). Its diameter is below \(4.50\), by comparing the new ball with each previous generator (\(2.63+.45+1.40<4.50\)). A free bridge contained in that particular budget would keep the required initial size. This constraint is sufficient only and has not been imposed as a necessary model condition. Full bridge thickness requires its own actual tests.

## A marked bound and a true unmarked phase

The negative vertical ray meets the static lower body at \(Z=(0,0,-s)\) with \(s\ge1.08\). Use it with the four upper material labels \(z=\pm q,\pm iq\). At \(t=\pi/2\) their horizontal coordinates \(\pm x_0e_x,\pm x_0e_y\) are unchanged and their relative heights \(\pm A\) have changed sign. Give the fixed point weight \(\lambda=A^2/(H+s)^2\) and split the remaining weight equally among the four disk points. The weighted centroids agree. The centered cross covariance has nonnegative horizontal eigenvalues and zero vertical eigenvalue, since its vertical entry is \((1-\lambda)[\lambda(H+s)^2-A^2]\). Distinct axial groups have zero off-diagonal covariance. The identity maximizes the cross trace over \(O(3)\), so the optimum weighted RMS displacement and hence a lower bound on the maximum marked displacement is
\[
 2A\sqrt{1-A^2/(H+s)^2}>1.42>3r .
\]
At general \(t\) the two horizontal pairs differ from their initial positions by multiplication by the complex scalar \((q-q^3e^{-4it}/3)/x_0\). Their heights relative to \(H\) are \(\pm A\cos(2t)\). With the same weights the vertical covariance stays nonnegative, and the exact minimum RMS is
\[
 \sqrt{(1-\lambda)\{(|q-q^3e^{-4it}/3|-x_0)^2+A^2(1-\cos(2t))^2\}}.
\]
In particular every \(t\in(\pi/2-.20,\pi/2-.10)\) has marked displacement at least \(1.42\cos^2(.20)>1.35\).

For any hypothetical compact closed completion, spatially congruent copies of the upper hard disk have only finitely many possible center points in its initial image. The curvature magnitude of the hard disk is \(4/(1+|z|^2)^4\) with a strict, unique maximum at its center; leaving the embedded disk from there costs at least \(q+q^3/3\) in intrinsic length. Different such centers are separated by that intrinsic distance. The lower patch of the radius-4.09 sphere also has only finitely many possible **sphere centers** after congruence into the initial image. Each copy contains the same fixed open patch of positive area. Two different spheres intersect in a circle, a point or the empty set, so their copies have disjoint area in a fixed compact surface.

At the upper pole the two distinct tangent principal axes rotate by \(-t\). The vector from that pole to the center of the specified stationary spherical patch has horizontal component \(-1.8e_x\). Its angle in the pole's tangent plane to the unordered principal axes varies with \(t\) modulo sign and \(\pi/2\). In the initial closed image, the finitely many possible pairs of hard center points and lower sphere centers supply only finitely many such angles. Thus one can choose \(t\) in the same strict marked window whose image is incongruent to the initial image under every rigid motion, including reflection. The quotient Hausdorff distance is then positive by compactness. This invariant uses a whole macroscopic piece of one explicit stationary shell.

This establishes the hard shape, complete hard ball comparisons, closed-body diameter room, common polar metrics, and a simultaneous marked/unmarked test conditional only on completing a true phase-compatible collar with the required global bounds. It gives no isometric embedding of that remaining collar.

## Exact arithmetic and reusable spatial fields

Run **47613288707**, job **145967636770**, verified fifteen strict rational comparisons. The gap between the lowest upper signed center and the height (2r) is exactly **33049/10872500**. The allowance for the optional central ball relative to the simple upper estimate is **1/50**, and the squared four-point-plus-pole witness margin against 1.42 is **1358729732399/76016601562500**. The compiler-free source uses fractions for these comparisons and stores the binary spatial fields separately.

The reusable evaluator [for both complete hard pieces](../scripts/r940_evaluate_both_physical_two_jets_of_the_saddle_cap_and_broad_oblique_elliptic_cut_at_the_actual_static_spherical_waist.py) is commit **2233effe7b5c0bd56d07dec8fde3ead57da4c765**, blob **d4a449484ddb218e179be1edf78e258f9b50c53a**; the independent [scalar certificate and complete field exporter](../scripts/r940_certify_the_closed_hard_ball_hull_and_read_the_two_complete_material_surfaces_of_the_large_saddle_disk_and_oblique_static_bowl.py) is **fceeb12ef575a748396bd9e43aaa436309cdff04**, blob **81066ef0c4202884b9593a458780ae9c0809251c**. Artifact **15971997874**, 5,115,346 bytes, SHA-256 **880f494a458a07efee1a06493193143c25d330647bb7ac087b466a3cb9158a36**, saves all six lower-shell traces on 67 by 193 points, plus all six upper traces at four actual phases on 41 by 193 material points. The lower angular-parameter derivative cross-check used a binary central step (10^{-6}), with maximum absolute discrepancies **1.49e−6** for the sampled first position derivative and **.001335** for the sampled second derivatives. These reads do not supply curvature or diameter margins; the strict geometric estimates above apply to the exact implicit surface. No derivatives of the prospective free annulus have been included in this artifact.
