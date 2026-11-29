# R850. Both complete compressing cap disks and their full flat lips on the same R846 surface, with both signed normal balls

Fix the single plain R846 initial sphere, its actual initial first fundamental form and its phase interval \(0\le t\le .9\). Include both entire moving cap disks and the whole flat terminal portion of both rolls, as well as the already constructed complete transverse waist on \(|x|\le .02\) and both whole rigid end lobes on initial spatial \(x\ge1.92\) or \(x\le-1.92\). These are restrictions of one material field, continuous in time in the spatial \(C^2\) topology. For \(r=.1821>.03D\), each of its two open radius-\(r\) balls tangent in the surface-normal directions at any point is disjoint from the entire constructed image. This includes points arbitrarily close to the cut boundary, with either endpoint of a pair serving as the tangent point. The nontrivial new pairs consist of a point in the compressed waist and a point on one of the full moving disks or flat lips, both at arbitrary transverse heights. All estimates below are uniform in time.

## Coordinates of the whole true cap and flat lip

Use the actual \(m=(-\cos\phi,\sin\phi), n=(\sin\phi,\cos\phi)\), waist center \(C\), and half-separation \(J\) of R846. In the \(n,z\) plane the waist profile is the boundary \(\Gamma\) of the convex body \(K\). It lies between \(n=-J\) and \(n=J\). Write \(d_L=d(L_0)\), \(z_h=H-d_L\). The terminal .006 of each true roll is straight on the waist, so \(\Gamma\) has the entire vertical side segments
\[
                     (\pm J,z),\qquad |z|\le z_h .
\]
Indeed their height at the cap-disk seam is \(H-d(T)=z_h-.006\), and the remaining physical .006 of the lip extends upwards on the upper rim and downwards on the lower rim. Every normal ball of radius \(r\) tangent to \(\Gamma\) is disjoint from \(\Gamma\) in its interior, by the radius-.205 convex rolling-disk calculation of R846. Every inner such disk lies in \(K\).

Fix either longitudinal side of the waist. Choose the longitudinal coordinate \(\xi\) to increase outward along the cap projection, with value zero at \(C\). Reflection of the two cap angle clocks through the midpoint reverses their sines and the direction of integration simultaneously. Consequently on either side, after subtracting \(C\), a material cap or lip point with initial planar abscissa of absolute value \(X\) and initial ordinate \(z\) has physical coordinates
\[
       q=(\xi(X),\sigma J+f_\sigma(X),z),\qquad
       \xi'=\cos\beta_\sigma,\quad f_\sigma'=\sin\beta_\sigma,\quad
       \xi(0)=f_\sigma(0)=0 .
\]
Here the first coordinate points outwards on the selected side, the second is always the same oriented \(n\) coordinate, and \(\xi\) depends on \(\sigma\). From the two actual R846 cap formulas, \(\beta_\sigma=0\) up to \(X=.05\); on \(.05\le X\le1.10\) it equals
\[
        c_\sigma A\sin^2(\pi(X-.05)/1.05),\qquad c_+=1,\quad c_-=\tfrac12 .
\]
On the remaining entry and the rigid tails it is the nonnegative entry angle or its constant extension. On the entire ray, \(0\le\beta_+<1.5,\ 0\le\beta_-<.75,\ |\beta'_\sigma|<4.489\). In particular all three functions \(\xi,\ \xi+r\sin\beta_\sigma,\ \xi-r\sin\beta_\sigma\) are strictly increasing: their derivative factors are \(\cos\beta_\sigma\) times \(1,1+r\beta_\sigma',1-r\beta_\sigma'\), respectively.

The entire flat lip, together with its cap, is the disk inside the original regular parallel at inward distance \(d_L\) in the initial \(xz\) plane. Indeed \(d\) increases at unit speed from \(d_L\) to \(d(T)\) along the lip at constant axial height, and the true parallel disks are nested. Write \(b(X)\) for its positive half-height. On \(0\le X\le.41\), the upper original parallel is parametrized by the original graph abscissa \(w\), with
\[
       X=w+\frac{d_L f_c'(w)}{\sqrt{1+f_c'(w)^2}},\qquad
       b(X)= f_c(w)-\frac{d_L}{\sqrt{1+f_c'(w)^2}}.
\]
Its tangent has slope \(b'(X)=f_c'(w)\) by regularity of the parallel. On this portion \(0\le w\le X\) and \(0\le f_c'(w)\le .40w\): the flattened portion only reduces \(f'\), and the explicit unflattened formula is \(f'(w)=.70w(5/9-w^2/9)/\sqrt{1-w^2/9}\), which is at most \(.40w\) here. Thus \(b=z_h\) up to \(a_0=.025\), and
\[
    g(X):=(b(X)-z_h)_+\le .2(X^2-.025^2)
                       \quad(.025\le X\le.41).
\]
In particular for any genuine ordinate, \(z_0=\max(-z_h,\min(z,z_h))\) satisfies \(|z-z_0|\le g(X)\) on this range. This compares with the entire available straight side of the waist, including the outer edge of each lip.

## Balls based on the waist

Let \(p\) be any point of the complete waist product. Its longitudinal coordinate \(a\) in the chosen orientation lies in \([-.02,.02]\), and its transverse coordinate is on \(\Gamma\). When \(X\le.025\) the cap or lip point is itself on the same larger product, with transverse coordinate on the true side of \(\Gamma\). Adding a squared longitudinal distance to the cross-section inequality proves both directions of the normal-ball inequality for such pairs.

Take \(X>.025\), put \(h=\xi(X)-a\). It is positive. A normal-ball center at \(p\) has longitudinal coordinate \(a\). If \(h\ge r\) we are done. Otherwise \(X<.22\), since for \(0\le v=X-.05\le.17\) the upper and lower slopes satisfy \(\cos\beta_\sigma\ge\cos(1.5\sin^2(\pi\cdot .17/1.05))>.93\), giving \(h\ge.03+.93v\) and \(.03+.93(.17)>r\). All larger \(\xi\) are strictly greater.

On \(.025<X\le .05\) we have \(f_\sigma=0\) and
\[
 \frac{g}{h^2}\le .2\frac{X^2-.025^2}{(X-.02)^2}<.56
\]
(the maximum occurs at \(X=.025^2/.02=.03125\)). On \(.05\le X\le.22\), use \(\sin\beta\le\beta\le1.5\pi^2v^2/1.05^2\). Integrating yields \(0\le f_\sigma\le4.48v^3\), hence \(f_\sigma/h^2<.89\). Also \(g/h^2\le .2[(.05+v)/(.03+.93v)]^2<.56\). The transverse displacement from the true side point \((\sigma J,z_0)\) has norm \(<1.06h^2\). This side point is at distance at least \(r\) in the transverse plane from either signed normal center of \(p\). The squared distance from the actual spatial \(q\) to that center is at least
\[
                    h^2+(r-1.06h^2)^2\ \ge\ r^2 ,
\]
using \(h<r\) and \(2r(1.06)<1\). This proves both waist-based inequalities.

## Balls based on either full cap or lip

The two signed centers at \(q\) have coordinates
\[
 (\xi+r\sin\beta_\sigma,\ \sigma J+f_\sigma-r\cos\beta_\sigma,\ z),
 \qquad
 (\xi-r\sin\beta_\sigma,\ \sigma J+f_\sigma+r\cos\beta_\sigma,\ z).
\]
Their longitudinal gaps to \(p\) are \(h_+=h+r\sin\beta_\sigma\) and \(h_-=h-r\sin\beta_\sigma\), respectively. Both are positive for \(X>.025\) by the strict monotonicity from the end of the plateau. Positivity is invariant under the longitudinal reflection already used to define \(\xi\).

For the first center only \(h_+<r\) needs consideration, so \(h\le h_+<r\) and \(X<.22\). Compare in the transverse plane with the true normal center \((\sigma J-r,z_0)\) of the straight side of \(\Gamma\). Its distance to any point of \(\Gamma\) is at least \(r\). The true horizontal discrepancy is \(f_\sigma+r(1-\cos\beta_\sigma)\). For \(0\le v\le.17\) it is at most \(4.48v^3+16.5v^4\), by \(1-\cos b\le b^2/2\) and the explicit quadratic bound on \(\beta_\sigma\). Dividing by \(h_+^2\), using \(h_+\ge.03+.93v\), gives less than \(1.44\), even with the coarser denominator \((.93v)^2\) for \(v>0\). The vertical discrepancy is \(<.56h_+^2\). On \(.025<X<.05\) the horizontal discrepancy vanishes and the same vertical estimate holds. The combined transverse error is \(<1.56h_+^2\). Thus the squared distance to the true \(p\) is at least \(h_+^2+(r-1.56h_+^2)^2\ge r^2\).

For the second center write \(F_-=f_\sigma-r(1-\cos\beta_\sigma)\). It starts at zero and has derivative \((1-r\beta'_\sigma)\sin\beta_\sigma\ge0\) globally. For the positive cap, the transverse \(n\) coordinate is \(J+r+F_-\ge J+r\), while every point of \(\Gamma\) has \(n\le J\). This proves the inequality even when the longitudinal projection of this offset lags behind \(\xi\).

For the negative cap we may restrict to \(h_-<r\). In this case \(X<.41\). Indeed with \(v=X-.05\) between zero and .36 we have \(|\beta_-'|\le .75\pi/1.05<2.245\), and hence
\[
           h_- \ge .03+(1-r\,2.245)\cos(.75)v>.03+.431v .
\]
At \(v=.36\) this exceeds \(r\), and all larger offsets have strictly greater projection. Now \(0\le F_-\le f_-\le2.24v^3<.105\), so, by \(2J>.596\), the transverse \(n\) coordinate of the center lies between \(-J+r\) and \(J-r\). For \(0\le v\le.36\) we also have
\[
   \frac{g}{h_-^2}\le .2\left(\frac{.05+v}{.03+.431v}\right)^2
         \le .2\max\{.05/.03,1/.431\}^2<1.1.
\]
For \(.025<X<.05\) the earlier bound .56 still works and \(F_-=0\).

For every \(|z_0|\le z_h\) the two closed disks of radius \(r\) centered at \((-J+r,z_0)\) and \((J-r,z_0)\) in the transverse plane both lie in \(K\), by the inward tangent-disk property at the two actual straight sides. Convexity puts their entire convex hull in \(K\). It contains a closed radius-\(r\) disk about every intermediate center on the segment between them, hence each such center is at distance at least \(r\) from \(\partial K=\Gamma\). The transverse coordinates of the actual spatial center differ from one of these only in \(z\), by at most \(1.1h_-^2\). The squared distance from this cap center to \(p\) is therefore at least \(h_-^2+(r-1.1h_-^2)^2\ge r^2\). This interior-center case uses both actual side segments and their separation. A comparison solely with the nearer cap plane need not give this bound.

## All remaining pairs and exact extent of the construction

The union of the two caps and both flat lips consists of subsets of the two genuine R846 vertical cylinders. On a single complete cylinder, strictly increasing projections of all offsets and their strict nesting at each fixed projection give both normal balls through radius .205. The two cylinders are at mutual distance \(>.435>2r\), again by the actual R846 profiles, including their straight tails. Thus every pair entirely within the added sheets is covered.

Points in one end lobe and on a cap or lip of its own rigid tail are carried by the same Euclidean motion from the radius-.201 initial sphere. For an active cap or lip point and a lobe point, monotone cap projection gives separation along \(m\) at least \((1.92-1.18)\cos(.28)-2Y\sin(.28)>.46>2r\), independently of height and of either material sign. On the opposite tail the projection continues monotonically past the far active end, so the same comparison with that tail's endpoint suffices. The two opposite lobes and the waist-lobe pairs already have the strict projected separations in R846; those arguments used entire lobe points. The estimates cover every pair, including along cap-disk/lip junctions and waist-side corners on the boundary of the constructed domain.

The sheets agree as physical maps in their open material overlaps. A point on an added sheet with \(X>.025\) is distinct from each waist point by the positive longitudinal gap; for \(X\le .025\) both belong to the same embedded product. On the rigid tails and cap disks the preceding monotonicity, separation and the original embedded sphere give injectivity. Thus the enlarged domain carries the same single embedded field, with the same initial metric, genuine area grip of diameter at least 1.28, terminal displacement \(>1.25>.2D\) from the whole initial image, and positive unlabelled Euclidean-quotient displacement as established in R846.

The known pieces now comprise both full cap disks and their whole terminal flat lips, the complete longitudinal-width-.04 meridional annulus and both entire rigid end lobes. The four curved rolled sectors and the two central parts in the nonplateau middle still require a common isometric extension with true end data. The ball estimates here are two-sided surface-normal inequalities on a material domain with boundary; the additional nearest-point directions at cut edges and the pairs involving missing surface points are outside this conclusion. A closed-sphere reach assertion needs the remaining sectors and all of their normal pairs.
