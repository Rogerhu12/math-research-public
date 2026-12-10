# A nonround material disk with a straight moving rim and a nonrigid curved finger

The rounded material polygons in [the fixed input](../computations/20261210-nonradial-rounded-material-polygon-with-a-whole-moving-straight-rim.json) use the curves and signed-distance proof of [the rolled construction](R940-a-short-rolled-disk-carries-a-moving-nonradial-cap-of-finite-positive-and-negative-curvature-with-a-complete-two-sided-tube.md). The planar clock $p\mapsto R_\tau p$ is defined on a whole neighborhood of each swept polygon. Its material domain is fixed and its image boundary moves. There is no circular material boundary assumption.

Let the literal rational vertices $A_j$ be oriented counterclockwise. On the initial straight edge use polygonal arclength $s$ and the unit tangent $E_j$. In the interval $|d|<\delta$ about the vertex at $s_j$, put
$$
 P(s)=A_j+dE_{j-1}+2\delta P_5((d+\delta)/(2\delta))(E_j-E_{j-1}),\qquad d=s-s_j,
$$
where $P_5(z)=(5/2)z^4-3z^5+z^6$, $\delta=.0005$. This is convolution with the nonnegative derivative of the symmetric smoothstep, so each rounded point belongs to the polygon. Tangents are positive blends of consecutive unit tangents and never vanish. Differentiating shows nonnegative turning, preserving a single convex Jordan boundary. The displacement is bounded by $2\delta$; supporting-line distances verify that all material witnesses and the entire moving dent remain inside. Straight subedges outside the corner intervals are retained exactly.

In the initial tangent frame of the directrix let $Y=\Gamma-rN$ and $O=(.92,0,1.38)$. For each phase the maximum squared distance of $(Y_X(x),y,Y_Z(x))$ from $O$ on the rotated polygon occurs on a polygon edge, by holding $x$ fixed. This rolling-center map is one-Lipschitz in the material plane. On an edge cell of fractional halfwidth $a$ and a phase interval of halfwidth $b$, the possible distance increase is at most $a|A_{j+1}-A_j|+b\max(|A_j|,|A_{j+1}|)$. The interval computation checks this sphere test and the two available ends of the directrix on every box. The tube proof for the dent is repeated on each new kernel, including its triangular core prism. The angular material generator extends by a smooth cutoff equal to one on a neighborhood of the entire compact swept polygons, dents and the required exposed collar neighborhoods. Hence the same closed-movie construction and the same-plane centroid argument apply.

The variable $v$ in [the evaluator](../scripts/r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side.py) is $s$ divided by the polygonal perimeter before rounding, with period one. The phase parameter is in radians. For material unit tangent $(a,b)$ after rotation, the exterior unit conormal is $(b,-a)$. Its world normal is $T\times V$. The curve field supplies the actual position, its two spatial jets in normal and tangential directions, and the two derivatives in phase and mixed phase/tangent derivative for the unextended polygon. If $C=|X_v|$ and $k_g$ is the signed planar geodesic curvature toward the interior, the outward Fermi derivative is $q=Ck_g$. On the protected straight side all phases are in the same physical plane. Thus an open rigid patch with this material edge and its planar matching jets can be attached throughout the motion.

## A moving curved port

On the fifteen-sided version with curvature changes at indices 2 and 7, subfractions $.700$ to $.725$ of edge 12 sweep within one exact circular-cylinder band of curvature $\kappa=.9995$. Let $\eta$ be material arclength along that subedge from its midpoint and $\sigma$ its outward normal coordinate. At phase $\tau$ its unit material tangent has components $(a,b)$ in the rotated $(x,y)$ chart, with $|a|>.90$. Write $\omega=\kappa a$, $R=1/\kappa$ and $J=1+.8\sigma^3$, $0\le\sigma\le .12$. Put
$$
 \rho=\frac{\sqrt{J^2-b^2}}{|\omega|},\qquad
 z'=-\frac{\omega\rho}{J}\sqrt{1-\rho'^2},\qquad
 \beta'=-\frac{bz'}{\omega\rho^2},\quad z(0)=\beta(0)=0.
$$
Take the original center point $X_c$, outward cylinder normal $N_c$, directed unit tangent $E_x$ of its generating curve, and ambient generator $e_y$. In fixed material coordinates the new position is
$$
 X_c-RN_c+\rho\,[N_c\cos(\omega\eta+\beta)+E_x\sin(\omega\eta+\beta)]+(b\eta+z)e_y .
$$
Direct differentiation gives the same $d\sigma^2+J^2d\eta^2$ for every phase. At $\sigma=0$ it has the full two jets of the original cylinder because $J(0)=1$ and $J'=J''=0$. The open protrusion has depth $.12(1-(\eta/h)^2)_+^4$ with $h$ half the subedge length. Its sides close to the original material edge with matching jets. Its Gauss curvature is $-J''/J$. In the orthonormal frame ordered along $\eta$ and then outward, the signed shape entries are
$$
 k=\sqrt{\omega^2(1-b^2/J^2)-J'^2}/J,\qquad m=\omega b/J^2,\qquad n=(K+m^2)/k.
$$
For example, $|\partial_\eta T|^2=\omega^2(1-b^2/J^2)=J'^2+J^2 k^2$; continuity from the actual cylinder fixes the positive root. These formulas also verify the reality of the defining quadrature. Both focal determinants $1\pm r(k+n)+r^2K$ and leading minors $1\pm rk$ are strictly positive on the entire phase-depth rectangle. The marked initial $k=\kappa a^2$ changes by more than $.10$ between phase zero and the midpoint. Consequently the curved family is not a marked rigid transport. The evaluator includes the world position and all six jets of its protruding rim. The proof of the whole tube above belongs to the rolled body before adding this maximal finger; the finger has its own exact common metric and local focal bound.

The wider tube below uses the mixed-curvature strip. The displayed larger negative-curvature strip is a separate attachment whose local radius has been checked at $.8555$.

| Rounded input | Convex-core ball radius | Whole closed diameter bound | Whole reach before the curved finger | Signed marked lower bounds |
|---|---:|---:|---:|---:|
| Ten sides retaining the earlier marks | 3.77 | 9.430 | .9450 | 3.53808675, 2.92442028 |
| Fifteen sides with phase .86 | 3.405 | 8.521 | .8555 | 2.94206583, 2.92566900 |
| The same domain with the true circular-cylinder band | 3.405 | 8.521 | .8555 | 2.94394851, 2.92781467 |

The whole-phase core tests respectively use 1423, 7228 and 7232 successful boxes. The maximum-depth subarc is completely inside the stated cylinder band. The minimum determinant certified for the larger strip at radius $.8555$ exceeds $.11972908$, the endpoint curvature is below $-.57520483$, and its initial signed tangential curvature changes by more than $.17097326$.

## A closed carrier with a moving nonrigid patch

Use the fifteen-sided material domain with the same changed curvature cells, the smaller core ball $S=3.39$ and the larger initial rolling radius $r_* = .97$. On the narrower subfractions $.708$ to $.716$ of edge 12 take
\[
 J=1-\lambda f(\sigma),\qquad f(s)=s^3(1-20s/3),\qquad \lambda=.002 .
\]
The Bour formulas above hold with this $J$. Its strictly positive and strictly negative Gauss curvature regions meet at $s=.075$, and $K(.12)<-.00086400059$. The two-jets still match the starting cylinder and $J\le1$ gives $\rho\le R$. The marked change in curvature at the adjoining original side persists.

On $s\le .12$ use $H(s)=s$. On $.12<s<.14$ take $H'=1-S_5((s-.12)/.02)$, where $S_5$ is the quintic step, and continue $H$ constantly thereafter. Then $H\le .13$, $|H'|\le1$ and $|H''|\le93.75$. The material tangential cutoff equals one on fractions $[.708,.716]$ and zero outside $[.706,.718]$, with the same quintic transitions. The outward cutoff equals one up to $.14$ and zero from $.16$ onwards. At $s\ge0$ rotate the difference between the new and the old Bour positions at $H(s)$ around the cylinder generator by the angle $\kappa b(s-H(s))$ in the oriented $(N_c,E_x)$ plane. Multiply it by both cutoffs and add it to the original position at $s$. At negative $s$ keep the original position. The rotation places the reference horizontal radius vector at the true $s$ before the cutoffs are applied. Therefore convex interpolation preserves the upper bound $R$ on horizontal distance to the cylinder axis throughout the cutback. The new position and its first two material derivatives agree at $s=0$.

The [directed estimates](../scripts/r940_enclose_the_finite_mixed_bour_finger_on_a_complete_thick_moving_surface.py) enclose this entire rectangle inside the circular-cylinder band and its inner centers inside the prescribed core ball. The verified supremum of the cutback core-radius bound is below $2.716420$, compared with the available $3.39$. The four other openings on edges 2 and 12 listed in the input each have outward depth $.15$ available in the original physical chart throughout all phases. These are geometric neighborhoods for prescribed changes, and the mixed Bour patch occupies a disjoint part of edge 12.

For clarity, let $W$ denote the entire compactly supported difference from the old position in the orthonormal flat coordinates. To bound it without subtracting nearly identical interval evaluations, use
\[
 (\rho-R)/\lambda=-R f(J+1)/(a^2(1+\rho/R)),\qquad
 (z'^2-a^2)/\lambda=-b^2 f(J+1)/J^2-(1-b^2/J^2)\rho'^2/\lambda .
\]
Use $\beta'=-bz'/(\omega\rho^2)$, differentiating once for the second derivative. The maximum absolute values of $f,f',f''$ on $[0,.13]$ are below $.00036,.008,.573$ respectively. Integrating the derivative differences on an interval of length at most $.13$ bounds the two angular and axial offsets. For each cutoff of width $w$, use $1.875/w$ and $6/w^2$ for the first and second derivatives. Minkowski's inequality bounds each Hessian component by a nonnegative real matrix entry, and its largest eigenvalue bounds every unit second directional derivative. The resulting uniform displacement $d$, differential norm $a_1$, and covariant Hessian norm $b_2$ obey
\[
 d<.0000011,\qquad a_1<.00019,\qquad b_2<.046 .
\]

Here is the passage to *all* normal feet. For any two original points with chord length $c<2r_*$, an intrinsic minimizer has length $L\le 2r_*\arcsin(c/(2r_*))$ by the reach distance comparison. If the changed chord is shorter than $2(.873)$, then $c\le2(.873+d)$, hence $L/c<1.26$. Along the original unit-speed geodesic its world acceleration is normal with norm at most $1/r_*$. Taylor's formula along this path and perpendicular projection $P$ at the initial point give
\[
 |W(q)-W(p)-dW_p P(X(q)-X(p))|\le (b_2+a_1/r_*)L^2/2 .
\]
The vector $P(X(q)-X(p))+dW_p P(X(q)-X(p))$ is in the changed tangent plane, while the original perpendicular component has norm at most $c^2/(2r_*)$. The changed chord has norm at least $(1-1.26a_1)c$. Consequently its two-sided inverse tangent-ball ratio is bounded above by
\[
 \frac{(1+a_1)/r_*+(b_2+a_1/r_*)1.26^2}{(1-1.26a_1)^2}<1/.873 .
\]
Using the unrounded directed bounds gives $L/c<1.244190$ and a close-chord ratio below $1.101854$. Longer changed chords satisfy the tangent-ball inequality by their length alone. The differential is injective and the same short-pair comparison gives global injectivity. Thus the entire changed closed movie has reach at least $.873$.

The changed patch stays inside the original convex body. Every cylinder point which it leaves is in the convex hull of two unchanged points on its straight ruling: the whole cutback is in the interior of the circular part of a product cylinder, where it has compact support. The inner centers and the surrounding open straight ruling segments used here are unchanged on both sides of the patch. The only missing relatively open planar patch of the original hull boundary remains the dent disk. Its plane-face centroid argument therefore still gives positive distance between the unmarked images modulo $O(3)$. The change is entirely outward of the supporting edge in material coordinates and leaves the original marked positions intact. The initial diameter is at most $2(S+r_*)=8.72$ by containment, and the two terminal marked bounds exceed $2.94394851$ and $2.92781467$.

The full induced metric is fixed on the rounded active domain together with its mixed-curvature finger, and on the static portion away from the supporting motions. The interposed complementary surface has a definite embedded closed continuation and a full tube, but its metric still varies. Allowing its initial shape and metric to change while keeping the established boundary traces is the remaining extension problem.
