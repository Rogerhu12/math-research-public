# Paired moving disks above thirty percent marked amplitude, with the full endpoint curvature distribution matched

There is a continuous \(C^2\) motion of closed embedded spheres of reach at least 1. Its initial diameter is \(D_0<6.26921\). At the same final time the marked displacement after arbitrary rigid alignment exceeds \(.302D_0\) and the unmarked Hausdorff displacement after rigid alignment is positive. The two endpoints have exactly the same marked intrinsic metric. Each of two genuine hard disks contains a strictly outward-convex patch, keeps its normal and both its principal curvatures at every label, and travels by a translation. The surfaces can be chosen nonrotational. Enclosed volume and integral of signed mean curvature are constant through the entire motion.

At the two endpoints, the **entire pushforward of area by the unordered signed pair of principal curvatures** is identical. This includes the outward and inward elliptic Gauss masses separately. The [single deep return](R940-two-exactly-isometric-thick-spheres-have-two-same-signed-hard-disks-and-more-than-sixty-six-percent-marked-displacement.md) had a larger material amplitude and a difference in the total outward elliptic curvature at its two endpoints. The present motion removes that integrated obstruction. Individual marked points of the nonrigid return annuli still switch elliptic sign, and the displayed intermediate metrics vary.

## The finite carrier and the two graph clocks

Let \(C=2.003,\ k=1.47,\ b=1.001,\ T=k/2+b=1.736\), and \(R_o=C+b=3.004\). Start with the solid cylinder of radius \(C\) and height \(k\) centered at the origin. Round its shoulders convexly from inside. Keep both flat end disks out to radius \(2.002\), their heights \(\pm k/2\), and an open piece of the original outer cylinder. Choose different tiny axial rounding widths at the two shoulders, so the height interval of the surviving straight cylinder has nonzero midpoint. Such smooth strictly turning meridian shoulders fit arbitrarily small corner neighborhoods: take a smooth increasing tangent angle, constant on the straight ends, and scale each rounded arc separately. Take the parallel body at distance \(b\). The axis remains the \(z\)-axis. The maximum-radius straight cylinder still has the same height interval. At horizontal radii \(\rho\le2.002\) each normal layer \(|\lambda|<1\) of the original boundary has just the top and bottom flat faces. Indeed the core contains the entire solid cylinder of radius \(2.002\) and heights \([-k/2,k/2]\), and those layers are boundaries of the convex core plus \((b+\lambda)\) times the unit ball.

Let \(w_*(\rho)=\max(0,\min(\rho,2-\rho))\). Take a smooth nonnegative function \(w\le w_*\), identically zero on a small central disk and on \(\rho\ge a\) for some \(a<2\), with \(\sup w<1\), \(\sup|w'|<1\). Such examples approach \(w_*\) everywhere on \((0,2)\): convolve the positive part of \(\min(\rho-2\epsilon,2-2\epsilon-\rho)\) with a nonnegative smooth kernel of radius \(\epsilon\), then multiply by \(1-\epsilon\). For \(-1\le t\le1\) set
\[
 h_t(\rho)=\int_\rho^\infty
             \frac{t\,w(u)}{\sqrt{1-t^2w(u)^2}}\,du .
\]
The limiting integrand for \(t=1\) is integrable even at \(\rho=1\). Its integral is 2. Choose and fix one positive smoothing width so that \(H=h_1(0)>1.995\).

Replace the two planar disks of radius \(a\) on the parallel body by the world graphs
\[
                       z=T+h_t(\rho),\qquad z=-T+h_t(\rho).
\]
Run \(t\) from \(+1\) to \(-1\). The graphs are identical up to vertical translation and they have opposite outward orientations. Their meridional and circular principal curvatures in absolute value are \(|tw'(\rho)|\) and \(|tw(\rho)/\rho|\), both uniformly below 1. Their planar collars join their respective old faces exactly. On the moving annuli the first fundamental form is
\[
               (1-t^2w(\rho)^2)^{-1}d\rho^2+\rho^2d\theta^2.           \tag{1}
\]
In particular the same end labels are exactly isometric.

Inside each constant-height central patch add a fixed smooth graph of arbitrarily small height, with a strictly convex outward patch at the center. Use \(+b_0(x,y)\) on the upper disk and \(-b_0(x,y)\) on the lower one. For example take a positive bump with strict anisotropic quadratic maximum at zero, compactly supported well inside the plane patch and having Hessian operator norm below \(0.1\). Choose its maximum below \(10^{-6}\) and let its support stay strictly inside the core flat patch for every clock. Both central patches, including their marks and normals, now travel as rigid disks. The anisotropy removes continuous rotational symmetry. The oriented shape of each central bump is the same at the two endpoints.

## A single all-time normal tube for the opposed graphs

For the upper radial graph before addition of the small bump, the signed normal layers of radii \(|\lambda|\le1\) are global graphs. The horizontal radius on such a layer is \(\rho+\lambda t w(\rho)\); it has positive derivative and maps \([0,a]\) onto itself. At fixed horizontal position the layer height increases at rate \(1/N_z>0\). The same statements apply to the negative clock, with the signs reversed as appropriate for the lower sheet. For a complete graph, extended flat over the whole plane, its upper and lower unit parallel heights at horizontal point \(x\) are
\[
 h_{t,+}(x)=\max_{|x-y|\le1}\{h_t(|y|)+\sqrt{1-|x-y|^2}\},\qquad
 h_{t,-}(x)=\min_{|x-y|\le1}\{h_t(|y|)-\sqrt{1-|x-y|^2}\}.
\]
These are the upper and lower boundaries of the union of unit balls with centers on the graph, equivalently the two regular unit parallel graphs just described.

For any two participating radii \(u,v\), the absolute height difference \(|h_t(u)-h_t(v)|\) is at most the difference in absolute value for \(w_*\) and \(t=1\). In the double extremum for \(h_{t,+}-h_{t,-}\), one may interchange the two witnesses to put the higher limiting height first, since the two square-root terms are symmetric. The limiting upper and lower parallel heights are
\[
 1+\sqrt{4-\rho^2},\quad 1-\sqrt{4-(2-\rho)^2}\qquad(0\le\rho\le2);
\]
outside this disk they equal \(+1,-1\). To see these formulas, the generating graph consists of the two unit quarter-circles \(1+\sqrt{1-\rho^2}\) on \([0,1]\) and \(1-\sqrt{1-(2-\rho)^2}\) on \([1,2]\). Their unit offsets are the radius-two arcs and the corresponding single arc centers. The limiting formulas also follow by uniformly converging from the ordered strictly subcritical offset graphs; the above max/min operators are contractions in the uniform norm. By concavity of \(y\mapsto\sqrt{4-y^2}\) on \([0,2]\), the width is everywhere at most \(2\sqrt3\), attained at \(\rho=1\). The two real graph layers therefore have a remaining vertical gap of at least
\[
                         2T-2\sqrt3>.00789.
\]
The two small central additions reduce this gap by less than \(2\cdot10^{-6}\): each max/min convolution changes by at most the uniform size of its own perturbation. For each single nonradial bump the normal layer remains a regular graph. Its horizontal normal displacement has derivative bounded by \(0.1\) for \(|\lambda|\le1\); it extends as the identity off its support and maps the initially flat subdisk onto itself. Thus its layers and the adjoining radial graph retain their full ordered graph property. Outside the modified horizontal radii the two old faces and the convex parallel layers already give injectivity. The complete normal tube on the closed sphere is single-valued for the entire time interval, proving reach at least 1.

Over the common aperture the two vertical graphs have time-independent difference \(2T+2b_0\). The outside region is fixed, giving exact volume conservation. The translations of the two unmodified radial annuli have opposite signed shape operators at matching radii at each time, so their integrals of signed mean curvature cancel. The rest consists of rigid regions. At \(t=-1\), the first fundamental form (1) returns and the signed curvatures on the upper annulus become those on the lower annulus at \(t=+1\), and conversely. Their area elements agree at matching labels. This proves the full joint endpoint distribution assertion, without imposing a choice of ordering of the two principal directions.

## Diameter, both alignment signs, and the changing image

All old points and the initial depressed lower radial disk lie in the original convex parallel body. The additional lower bump stays inside it as its height is less than the initial raised central value. Two points in that body cost at most
\[
              2b+\sqrt{4C^2+k^2}=6.2691929883\ldots .
\]
For the raised upper disk and a point of the convex body, add \(b\) to the distance to the farthest core point. Bound the upper graph by the limiting two arcs just used. On the first arc the result is at most \(b+1+\sqrt{C^2+(k+b+1)^2}<6.009\). On the second arc the squared distance before adding \(b\) is bounded by \((C+2-\sin\alpha)^2+(k+b+1-\cos\alpha)^2\). Its maximum is at the endpoints by concavity of the positive combination of sine and cosine that occurs with a minus sign in the expansion. Its rim endpoint gives \(b+\sqrt{(C+2)^2+(k+b)^2}<5.706\). Two upper feet cost at most \(\sqrt{4^2+2^2}+2\cdot10^{-6}\). These bounds include ample room for the upper bump, proving \(D_0<6.26921\).

Let \(M\) bound the marked displacement under a candidate alignment \(O x+v\). Put \(e=(0,0,1)\). All horizontal antipodal pairs on the static equatorial circle of radius \(R_o\) give \(\|(O-I)|_{e^\perp}\|\le M/R_o\). The two unchanged full planar rim circles have barycenters \(\pm Te\), yielding \(|(O-I)e|\le M/T\) and \(|v|\le M\). If \(\det O=-1\), then \(\|O-I\|=2\) and \(M\ge2/\sqrt{R_o^{-2}+T^{-2}}>3.006\). For a proper rotation its rotation plane meets \(e^\perp\), so \(\|O-I\|\le M/R_o\). The barycenter of the two moving center marks changes from \(He\) to \(-He\), since their small permanent bumps have opposite world heights. This gives \(H|Oe+e|\le2M\). Using \(|Oe+e|^2=4-|Oe-e|^2\) proves
\[
                 M\ge \frac{H}{\sqrt{1+H^2/(4R_o^2)}}
                   >1.89334>.302\,D_0 .
\]

The two images have a unique maximal open straight cylindrical belt of radius \(R_o\). The strictly turning carrier shoulders have no such patch, the moving radial parts are graphs with finite slope, and the small central perturbations have both curvatures below \(0.1<1/R_o\). Any ambient congruence must preserve the axis and the height interval of this belt. A height-preserving congruence cannot match the highest points of the two endpoints. A height-reversing one would have to reverse about height zero, since the initial highest and final lowest heights are opposites and the initial lowest and final highest are \(-T,T\). The retained straight belt has a nonzero height midpoint. Hence the endpoint images are not congruent, and compactness under bounded translations gives strictly positive unmarked Hausdorff separation.

The individual positive-curvature material in the rising and falling parts of a return annulus still reverses its elliptic sign. Thus these actual endpoints under the original labels do not have a continuous exactly isometric realization. Matching every unmarked signed curvature histogram, keeping the two traveling elliptic hard disks intact, and conserving both volume and total mean curvature leave a genuine material return problem.
