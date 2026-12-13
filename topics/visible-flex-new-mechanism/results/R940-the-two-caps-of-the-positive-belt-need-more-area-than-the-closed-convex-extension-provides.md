# The two caps of the positive belt need more area than the closed convex extension provides

Consider any closed sphere containing the [positive moving belt](R940-an-exact-positive-angular-band-at-thirty-three-percent-with-both-axial-rate-pairs-of-the-common-Jacobi-profile.md) with its given center-circle material labels. Assume the two endpoint spheres have reach at least $r$. If their metrics and a third physical metric all lie between $(1-e)g$ and $(1+e)g$ for a single material metric $g$, the third physical area obeys
$
 A_{\rm third}\ \ge\ \frac{1-e}{1+e}
                \left(2M_{\rm mix}+\frac{4\pi}{3}r^2\right),
       \qquad M_{\rm mix}>5.2544 .
$
In particular, at a spectral tolerance of one part per million and $r=.303$, every such phase needs area greater than $10.8933-0.000022$. The [closed extension with two small flat polar disks](R940-a-thick-closed-sphere-with-the-exact-positive-moving-belt-and-two-fixed-flat-polar-disks.md) can be chosen to have middle area below $10.37541$. This specific physical extension has common metric error greater than $2.43\%$, allowing arbitrary registration of the exterior disks consistent with the material waist. The bound on the required area applies also to nonconvex extensions.

## A normal contribution to the mixed boundary estimate

For any simple material separating loop on a closed oriented embedded sphere, write $f=a\cdot X_0$, $h=b\cdot X_1$ for two fixed unit world directions and the two physical embeddings. The two disks have opposite boundary orientations. Consequently
$
 2\left|\oint f\,dh\right|
 \le \int_{S^2}|df\wedge dh|_g\,dA_g .
$
This is the mixed projection method of the [two-pose boundary estimate](R940-mixed-projections-of-the-marked-boundary-add-a-full-collar-cost-even-at-one-ppm.md). There is an additional correction even when the two endpoint tangent planes are unrelated. Put $u=a\cdot N_0,\ v=b\cdot N_1$. Covector comparison and the elementary inequality between the geometric and arithmetic means give
$
 |df\wedge dh|_g\le(1+e)\sqrt{1-u^2}\sqrt{1-v^2}
                   \le (1+e)\{1-(u^2+v^2)/2\}.
$
On every such endpoint the degree of the exterior Gauss map is one and its unsigned Jacobian is at most $r^{-2}$. The area formula, or integration of the signed degree followed by an absolute value, yields
$
         \int (a\cdot N)^2\,dA_X\ \ge\
         r^2\int_{S^2}(a\cdot n)^2\,d\omega=4\pi r^2/3 .
$
Use $dA_X\le(1+e)dA_g$ in both applications. Combining and then using $A_{\rm third}\ge(1-e)A_g$ proves the inequality with $M_{\rm mix}=|\oint f\,dh|$.

For the actual belt take the first endpoint's horizontal $x$ and the last endpoint's horizontal $y$. On the first quarter let $T=\pi/2$ and let $\psi$ be the initial tangent phase, $\psi'=Q_*$. The first coordinate is $R\int_\theta^T\sin\psi(u)\,du$; the second coordinate has derivative $R\sin\psi(T-\theta)$ at the final endpoint. This latter identity uses the actual quarter-shift of the controls and the two reflection symmetries; it retains the original material angle. The four quarters give
$
 M_{\rm mix}
       =4R^2\int_0^T \sin\psi(T-\theta)
                     \int_\theta^T\sin\psi(u)\,du\,d\theta .
$
The [standalone calculation](../scripts/r940_price_the_two_long_axis_coordinates_on_the_opposite_caps_of_the_positive_belt.js) gives $M_{\rm mix}>5.25443$ on the original piecewise input with its full parameter enclosure. It uses 65536 angular intervals. At each left endpoint it sums the lower bounds $1/W_{\max}$ from the supporting-normal verifier. Since $\psi$ and sine increase on this quarter, the resulting lower value bounds the whole interval. The backward suffix sum omits its own interval to give a lower bound at every point of that interval. Each positive summation uses fewer than 65537 binary64 additions with total less than 3. The subtracted margins $2\,10^{-9}$ on the phase and $5\,10^{-9}$ on the final area dominate the resulting roundoff and the elementary operations. Uniform convergence permits a fixed analytic choice with $M_{\rm mix}>5.2544$, retaining all strict inequalities of the two-disk closure.

## The actual middle area

Choose $.303<r_c<.3032$ in the cited closure. At the circular middle waist, the center projection is the circle of radius $R-r_c\sqrt{1-p^2}<.757$, and all the centers and the two auxiliary disks lie between $z=-.01$ and $z=.15$. The positive-width retention and smoothing may be as small as desired. Thus the entire smooth middle convex core lies inside a cylinder of radius $b=.758$ and height $H=.161$. Surface area is monotone for convex bodies, by the Cauchy projection formula. The parallel cylinder of distance $s=.3032$ has area
$
        2\pi b(b+H)+2s(\pi H+\pi^2 b)+4\pi s^2 <10.37541.
$
The middle physical sphere lies within it as a convex body. The small volume-separating change can be supported away from the middle time; an arbitrarily small added saddle patch also preserves the strict area bound. Substitution proves the claimed error lower bound. It identifies an exterior area deficit even though the positive-width belt itself has exact common metric, the two auxiliary polar disks are fixed and both macroscopic displacement tests hold.
