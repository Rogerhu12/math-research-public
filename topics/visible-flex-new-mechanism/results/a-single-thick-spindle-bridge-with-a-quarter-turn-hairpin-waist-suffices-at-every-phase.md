# A single static spindle bridge suffices for every material phase on the rotational reference

Use the [released rotational reference](a-continuous-reference-from-the-released-material-clock-with-the-exact-spherical-and-waist-seams.md). Its waist has circumference $5.12$, radius parameter $R=2.56/\pi$, and a genuine product cylinder. Its cap can be any one chosen disk with the stipulated spherical scale $S=.35$ and receiving radius $P=.21$. Freeze the radial profile $p$ and write $g=ds^2+p(s)^2du^2$, $u$ of period $2\pi$. Both poles are the regular spherical poles of this metric. This is the rotational material obtained for the spindle problem. The earlier [signed-curvature belt](R938-a-periodic-shared-metric-hairpin-belt-and-two-closed-polar-receivers-preserve-all-intrinsic-distances-of-the-belt.md) has a different, generally angle-dependent coefficient.

## The terminal hairpin by itself gives the material amplitude

Suppose a single closed $C^2$ embedding $X$ on this material has the registered terminal hairpin cylinder on its waist. The quarter-turn is the smooth circle action $\rho_h(s,u)=(s,u+h)$ for $0\le h\le\pi/2$, with the usual Cartesian rotations in the polar charts. The unmarked family $X_h=X\circ\rho_h$ is strongly $C^2$ continuous. Its image, diameter and reach are constant. If $X^*e=g$ it is exactly isometric at every time. More generally the worst relative Gram error against this fixed $g$ over space and time equals the spatial supremum at $h=0$, since $d\rho_h$ is a $g$-isometry. In particular a true uniform spatial error bound on one static approximation transfers without multiplying the tolerance or interpolating the cap in time.

Write $x=Ru$ for the physical waist arclength, with the origins of the two mirror axes chosen as in the [periodic waist construction](R938-a-periodic-shared-metric-hairpin-belt-and-two-closed-polar-receivers-preserve-all-intrinsic-distances-of-the-belt.md). On $0\le x\le l=1.28$, the tangent angle $\theta$ increases from $0$ to $\pi/2$. Let
$
 C=\int_0^l\cos\theta\,dx,\qquad B=\int_0^l\sin\theta\,dx .
$
The reflection and half-turn identify two diametrical pairs having spatial lengths $2C,2B$. The material shift $h=\pi/2$ takes one pair to the other. For any ambient registration, orthogonal or improper, the triangle inequality gives a maximum point discrepancy at least half the change in the two lengths. This applies with any spatial cap and any spatial registration of that cap.

The [terminal waist estimate](R938-one-Gauss-map-torsion-equation-and-an-exact-flat-ruling-solution-for-the-registered-hairpin-cap.md) gives $C<.265$. Throughout the quarter, $0<\theta'<3.96$, so
$
 B+C-l\ \ge\ {1\over3.96}\int_0^{\pi/2}(\cos z+\sin z-1)\,dz
       ={2-\pi/2\over3.96}.
$
Consequently the registered material displacement is larger than $.858$. This compares two directions on **one** physical waist. The bound $.828$ in the terminal-waist paper instead compares different initial and terminal curves of its separately defined motion.

There is no extra diameter gate for the material ratio once this static surface passes the required thickness ratio. Indeed the [specified curvature at $x=0$](R938-a-strongly-bending-whole-material-disk-crosses-a-unit-slope-circle-for-one-fixed-analytic-metric.md) is $.002+3.898\tanh(2000a/2)>3.89$, where $a=1.566/3.898>.40$. On the true cylinder this is a principal curvature. Positive reach is at most its reciprocal, by the local normal curvature bound. Hence $\operatorname{reach}(X)\ge D/10$ implies $D<10/3.89$, and $\delta_{\rm mat}/D>.333$. The unmarked images all coincide. For the original terminal hairpin the explicit constant-curvature sector obtained by joining the two mirror copies beyond $x=1.01$ has length $.54$. That sector alone cannot carry a marked open patch through the full $1.28$ arclength shift.

## A nearby explicit waist with both a macroscopic shift and a rigid marked patch

This option keeps exactly the same rotational reference, complete meridian, receiving radius and chosen spherical disk. It prescribes a different physical inlet. On the physical quarter interval take a smooth nonincreasing cutoff $w(x)$ equal to one through $.39$ and zero after $.41$, with complementary values about $.40$ on the transition. Set
$
 k_c={\pi/2-3.9\cdot .40\over .88},\qquad
 k(x)=k_c+(3.9-k_c)w(x),\qquad
 \theta(x)=\int_0^x k(y)\,dy .
$
The complementary step gives $\int_0^{1.28}w=.40$, so $\theta(l)=\pi/2$ and $0<k_c<.013$. Reflect evenly about $0,l$ and periodically extend the curvature. Integration of the tangent defines a closed, strictly convex, centrally symmetric unit-speed curve of perimeter $5.12$. In fact the half-period tangent is the negative of the original tangent and its normal winds exactly once. At each prescribed normal direction there is exactly one supporting point. The four axis points and the quarter shift therefore have the chord relation above.

Here $C<.263$. The first contribution is $\sin(3.9\cdot.39)/3.9\le1/3.9$. The transition contributes at most $.02\cos(1.521)<.001$. On the tail $\cos\theta=\sin(k_c(l-x))\le k_c(l-x)$, giving at most $.013(.87)^2/2$. Thus $B-C\ge1.28-2C+(2-\pi/2)/3.9>.86$. The full world cylinder $X(s,u)=(\gamma(Ru),s)$ has precisely the prescribed metric $ds^2+R^2du^2$ and a principal curvature $3.9$. For any static extension with reach at least $D/10$, one again obtains $\delta_{\rm mat}/D>.33$.

The true low-curvature circular sector has length $2(1.28-.41)=1.74>1.28$. A small material disk on its open cylinder, slightly off the equator, stays within one circular cylinder throughout the quarter turn and moves by genuine Euclidean rotations about its axis. Use the [one transported disk theorem](one-transported-material-disk-suffices-to-turn-macroscopic-isometric-motion-into-shape-change.md). Whenever the complete static embedding has strictly more reach than $D/10$, one arbitrarily small fixed $C^2$ marking produces an exact family with positive registered Hausdorff displacement, the same strict thickness ratio, and material displacement $>.3D'$ with its own initial diameter $D'$. The final common metric $g'$ equals $g$ away from the marker and equals the fixed marked patch metric on its support. It need not equal $g$ there. For a fixed-g numerical refinement with identical exact cylinder and material labels at all levels, one may choose that same marker on every level. On the complement its full-time estimate is the static bound above. The ratio, embedding and reach margins must hold for the actual complete positions.

A second available inlet is the [previously certified turning-density plateau](a-broad-turning-mass-plateau-supports-the-entire-marked-quarter-phase-with-both-poles-free.md) scaled in its waist plane by $R$. Its axial difference exceeds $.942R>.767$, the flat-stage radius of curvature is at least $.36R>.293$, and its circular arc length exceeds $1.782R>1.45$. The same marking works, for instance if $D\le2.50$ and the whole static surface has reach strictly larger than $D/10$. Uniform scaling of this curve leaves the normalized angle $u$ and the stated cylindrical first form unchanged. Its previous complete sphere and geometric certificate used different exterior data.

The remaining existence condition in these alternatives is **one** embedded static realization of the chosen inlet, one true bridge and one chosen cap on $g$, with the required full-surface normal tube. Reflection may supply the second hemisphere if both the material reference and the physical seams are so chosen. No current bridge meets that condition. Separate spanning surfaces at nine, thirteen or all externally indexed spindle parameters are unnecessary for this sufficient route. They remain valid independent approaches when the intended motion is the original deformation between distinct waists.
