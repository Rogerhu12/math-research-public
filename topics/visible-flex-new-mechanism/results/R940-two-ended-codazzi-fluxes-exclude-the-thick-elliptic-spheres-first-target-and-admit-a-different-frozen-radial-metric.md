# Two-ended Codazzi tests for the thick elliptic sphere

The [fifty-step physical sphere](R940-the-current-entire-elliptic-waist-world-has-a-continuous-metric-and-reach-test-on-its-actual-spline-and-periodic-shoulder-functions.md) has a full tube of radius $r=19/20$ and a circular planar polar disk of radius $r_p=3/10$. Its waist is the normal offset by $26/25$ of the ellipse with semiaxes $73/20,3/5$. The proposed rotational metric has a genuine obstruction even when its pointwise curvature passes both focal bounds. All the numerical exclusions in this note concern **exact** matching with those specific end data.

### The two necessary inequalities

Use arclength $x$ along the meridian increasing from the waist toward the pole, $u$ of period $2\pi$, and $g=dx^2+C(x)^2du^2$. In the orthonormal angular and meridian frame write $k,m,n$ for the angular, mixed and meridian second form. Periodic integration of Codazzi gives $Q' = C'\bar n$ for $Q=C\bar k$, where the bar denotes the angular average. This follows also distributionally for a $C^2$ immersion by integrating $(Ck)_x=m_u+C'n$. Choose the waist normal so $Q(0)=1$ by total turning $2\pi$ of the waist. At the planar polar edge $Q=0$. A regular pole with bounded second form also has limiting $Q=0$ as $C\to0$.

At positive intrinsic curvature $K=-C''/C$, both principal curvatures have the same sign on the connected circle, each of magnitude at least $rK$ since the other is bounded by $1/r$. Consequently $|Q|\ge rCK$ there. Everywhere $|\bar n|\le1/r$. Comparison with the actual endpoint values gives
$$
-r^2 C''(x)\le r+\mathrm{TV}_{[0,x]}C,\qquad
-r^2 C''(x)\le\mathrm{TV}_{[x,x_p]} C.
$$
When $C''\ge0$ the inequalities hold immediately. The stronger pointwise constraints $-r^2C''+C\le r+R$ and $-r^2C''-C\le-r_p$ suffice for these inequalities, since variation dominates signed end differences. Here $R$ is the waist perimeter divided by $2\pi$.

There is a further coupled necessary test. From $\det(I\pm rS)\ge0$ one gets $|k+n|\le 1/r+rK$. Thus
$$
 Y=CQ,\qquad B=\tfrac12(C^2/r-r(C')^2),\qquad
 |Y'|=|CC'\,\overline{k+n}|\le |B'|.
$$
The identity $B'=C'(C/r-rC'')$ and $1+r^2K\ge0$ justify the absolute value, including a zero of $C'$. The waist and polar endpoint values of $Y$ are $R$ and zero. At $K>0$ the necessary lower bound is $|Y|\ge-rCC''$. The two total variations of $B$ therefore give additional necessary bounds. The directed computation below first prices the two inequalities involving $Q$.

### The two actual metrics

Both use $C^2$ joining to $J^2=1+(3z/25)^2z^2/6$, $dx=dz/J$, $C=RJ$ on the entire shoulder of meridian width $2/25$, and the unchanged waist cylinder of half-height $2/5$. On the free annulus set $\xi=x_{\rm free}/L$. Physical arclength $L=5.392686272331862$ to the displayed precision is defined exactly by integrating the stored clamped cubic speed on $[0,1]$. The interior quintic controls and knots for $C(\xi)$ are binary rationals from the respective artifact. The three controls at each end are dependent and must be rebuilt. At the shoulder endpoint the meridian value and its two arclength derivatives are $(RJ,R\lambda^2 z^3/3,R\lambda^2z^2J)$ with $\lambda=3/25$. At the flat disk they are $(3/10,-1,0)$. Extend the metric by the Euclidean disk on that side and reflect the north cap to obtain the full sphere. These definitions specify the target independently of any comparison material chart and of later world changes.

[The exact endpoint and Bernstein kernel](../scripts/r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere.py) encloses the actual ellipse arclength, physical shoulder endpoint and all six dependent controls. On each of eight subintervals per knot span it recovers Bernstein polygons by rational interpolation and interval arithmetic. Control differences give an upper bound on the variation. The pointwise necessary left sides have lower interval endpoints, hence positive differences against variation upper bounds really exclude the specified metric. There is no passage from small metric error in $C^0$ to curvature error here.

| Actual free target | Whole $|K|$ upper bound | Waist and polar result | Whole northern intrinsic area |
|---|---:|---|---:|
| Thirty-two comparison steps, artifact 16259489231 | 1.036814 | Violations $>1.2776920$ at $\xi=.20625$ and $>.1901398$ at $\xi=.85625$ | $[93.2258556,93.2258741]$ |
| Newly selected target, artifact 16260881884 | 1.015988 | Both stronger pointwise $Q$ inequalities hold everywhere, including exact equality at the polar edge | $[91.7833566,91.7833750]$ |

The new free annulus has target area in $[81.0991197,81.0991263]$. On the certified physical surface, two whole-angle quadratures gave $81.09912299986$ and $81.09912299668$. This is a physical area estimate. With the restored material registration the new target gives finite upper/lower ordinary Gram deviations $.295496/.254664$. It is a new choice of fixed $g$, independent of the physical shape variables. Whether the full cap attains it remains open.

Reproduction uses source commit 8c84a070b9b840f488600c16ef18364bd33d6141, [request](../computations/screen-and-refit-the-two-physical-end-fluxes-before-freezing-the-elliptic-target-20261209/request.json), trigger 020cfcebdc0e850c00f75556e216b2df135c7bb8, run 48255008509/job 148134441804, artifact 16260881884 (4945 bytes, SHA-256 affb734ba9b8203687a76aa4a408184b770d0168730bb91b517f7c04be51c299), member complete-frozen-elliptic-target-selected-with-both-end-fluxes.npz. The unchanged physical input is cited in the geometry result. All output arrays remain in Actions storage.

### The coupled trace test on the second target

Run 48256448068/job 148139264342, trigger 22c009dfd18c251791e0d272e7912570da99afbe, used the exact degree-ten Bernstein product formula for $B$ on the full radial partition. At $\xi=7/8$ it certified $-rCC''-\mathrm{TV}_{[x,x_p]}B>.27492300098$. This strictly excludes the second frozen metric as an exact solution with the stated polar face and focal bound. Its two separate $Q$ inequalities and area enclosure remain correct. The run stopped before the physical cone. Artifact 16260667883, 386 bytes, SHA-256 631d7ea3f339a3edecd23762c49a5a9861a57493d07bd8cf552c4cc7bd8d9b55. The successor constructs $C$ together with a genuine complete round-waist reference cap, then tackles the fixed nonround waist separately.
