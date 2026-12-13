# A variable-axis return through an entire old arc with all mixed rolling tests

**Proved.** On the [revised physical screw](./R940-a-new-initial-screw-phase-and-meridian-fit-the-inward-hull-and-marked-displacement-after-the-four-ball-obstruction.md) write $X(w),N(w)$ for the zero-width meridian with its physical exterior normal. Keep $R=.87$, $-.245\le h\le1.557$, $w_*=121\pi/48$. Put
$$
 a=.90,\quad \gamma=X-aN,\quad T=\gamma'/|\gamma'|,\quad J=T\times N,\qquad
 Y(w,\theta)=\gamma(w)+a(N\cos\theta+J\sin\theta).
$$
Use every $\theta$ and $|w-w_*|\le .005$. Then $Y$ is an embedded annulus of reach at least $R$. With either order of signs every pair on its union with the entire old meridian satisfies opposite center separation $\ge2R$, hence ordinary rolling. The old mark $X(w)$ equals $Y(w,0)$ on that whole interval with the same normal. There are no other intersections. The union has initial diameter at most $8.654943$. Within this annulus a complete Fermi band of width $.0098$ has Gram error below $.96$ ppm at every pitch on one fixed metric.

The change from the [translated inner axis](./R940-an-actual-curved-tube-through-the-entire-return-circle-with-a-shared-fermi-metric.md) is that the offset is exactly the tube radius at every latitude. This makes possible the inclusion argument below, even though the plane of the anchor circle is now slightly different. The old object outside the annulus in this test is a curve with normal. This union is not a closed surface. We give two separate material registrations below.

## Jets and self-comparison

Run [the directed script](../scripts/r940_an_entire_variable_axis_meridian_containing_an_arc_of_the_physical_screw_with_mixed_rolling.js) in Node. It calls the second-jet code from the translated-axis calculation with radius $.90$. In axis arc length $s$ set $U=T_s\cdot N$, $V=T_s\cdot J$, $\tau=N_s\cdot J$. The same two signed pitch ranges, with 12 and 72 bins over the broad latitude window and 48 and 288 on the narrow one, give these bounds including the entire latitude intervals.

|Half width in $w$|Boxes|Speed|$\lVert T_s\rVert$|$U$|$V$|$\tau$|
|---|---:|---|---|---|---|---|
|$.20$|8400|$(5.002,5.963)$|$<.296$|$(.1929,.2774)$|$(-.1125,.0553)$|$(-.1253,.0317)$|
|$.0014$|2688|$(5.589,5.820)$|$<.260$|$(.21737,.25868)$|$(-.02176,-.01761)$|$(-.100,.004)$|

The wide axis has length below $2.386$ and $\cos(.296\cdot 2.386)>1.77\cdot .296$. Thus the projection proof in the translated-axis calculation applies to the whole wide tube and any closed axis subinterval with complete angular fibers. Explicitly, for different arc coordinates $s,t$ and $z\perp T(s)$ of length at most $1.77$, the component of $\gamma(t)-\gamma(s)-z$ along $\operatorname{sign}(t-s)T(t)$ exceeds or equals the positive difference above times $|t-s|$. Hence the distance to the axis for the radii $.03,.90,1.77$ equals the radius and the foot is unique. The distance function separates opposite centers. The component estimate makes the outgoing conormal at either end have nonpositive product with all chords from that end. Together with ordinary normal tests this gives reach including both boundary circles.

Since $N\perp\gamma'$, all old feet on the wide interval already occur on the wide tube with their two centers at the correct radii. This proves both mixed tests there with equality only for the same foot. Indeed equality in the distance Lipschitz inequality forces the same nearest point on the axis and the same radial direction.

## All remaining latitudes

Use the exact anchor $O=\gamma(w_*)$ and $E=T(w_*)$. For any old center $C$ put $v=C-O$, $p^2=(v\cdot N_*)^2+(v\cdot J_*)^2$. The minimum squared distance from $C$ to the whole opposing anchor circle of radius $b$ is
$$
        (v\cdot E)^2+(p-b)^2=|v|^2+b^2-2bp .
$$
Take the larger of the two directed lower bounds. Use $b=1.77$ for $C=X-RN$ and $.03$ for $C=X+RN$. The [relative frame integration](../scripts/r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js) starts at index $121 F/192$ and integrates both ways for half a period each. Only full latitude intervals within $.20$ on the central arc can be skipped. The script checks this against the upper directed step.

The table uses pitch times 1000. Split in half before calling the integral until the width in those units is at most 47, 20 or 10 as the row's right endpoint is below 1250, from 1250 to below 1460 or above. At depths through 4 use $(F,m)=(1152,16)$, through 6 use $(1536,20)$ and subsequently $(1920,32)$, with $m$ directed integral subdivisions per latitude. Bisect a tested pitch interval whenever either lower bound fails to exceed $1.788^2$ on any remaining latitude. Visits count the actual integrations.

|Pitch|Visits|Final pieces|Old minus, new plus squared|Old plus, new minus squared|
|---|---:|---:|---:|---:|
|-245 to 0|8|8|3.3511|3.4674|
|0 to 300|8|8|3.3318|3.4667|
|300 to 600|8|8|3.2759|3.4258|
|600 to 900|8|8|3.2146|3.3831|
|900 to 1100|8|8|3.2446|3.407|
|1100 to 1250|8|8|3.2614|3.4226|
|1250 to 1350|8|8|3.2943|3.4497|
|1350 to 1420|10|7|3.2073|3.4189|
|1420 to 1470|8|8|3.3194|3.4831|
|1470 to 1510|12|8|3.2835|3.4905|
|1510 to 1540|12|8|3.2835|3.4988|
|1540 to 1557|10|6|3.2082|3.4947|

All 93 final pieces are positive in 108 visits. To pass to every new axis foot parallel translate the normal direction from the anchor. The center velocity in arc length has norm at most $1+1.77\cdot .296$, so its displacement is below
$$
               .005\cdot5.963(1+1.77\cdot .296)<.04544 .
$$
This leaves more than $1.74256$ in both orders. These inequalities also exclude an extra intersection, since coincident surface positions give opposite distances at most $2R$. At the initial pitch the [old circle bound](./R940-a-complete-rolling-meridian-on-the-moving-screw-forms-a-punctured-torus-with-an-embedded-compressing-disk.md) uses $|C_--O|+.03<6.571$, independent of the plane. Add $.04544$ here. Two new inward centers are at most $.06+2(.04544)$ apart. The original inward diameter $6.914943$ still controls the union. Add $2R$ for the stated initial diameter.

## Two usable strips on this same physical tube

In a parallel normal frame let $\theta_0$ denote angle, $d$ the radial direction, $D=T_s\cdot d$, $\lambda=1-aD$. The tube metric is $\lambda^2 ds^2+a^2 d\theta_0^2$ with curvature $K=-D/(a\lambda)$. Take Fermi distance $y$ off a unit-speed reference curve of parameter $q$. Its first form is $dy^2+H^2dq^2$ with $H_{yy}=-KH$, $H(0)=1$, and $H_y(0)=c$ the signed negative geodesic curvature in the chosen side.

First take the central circle, $q=a\alpha$, $c=0$. Use $|y|\le .0049$. Then $\lambda>.766$ in the narrow window and
$$
 |s|<.00640,\qquad |\theta_0-\alpha|<.0000047
$$
by integration of $|d(a\theta_0')/dy|\le .260/.766$. The narrow window extends past $.0078$ in each direction. Up to the same $s$-stop $.0065$ as in the translated-axis proof, $|K|<.38$ and $ds/dy>.79$, so the Jacobi and degree-one argument there gives injectivity. Put
$$
 D_*=.238\cos\alpha-.01969\sin\alpha,\qquad
 K_*=-D_*/(.90(1-.90D_*)),\qquad H_*=1-K_*y^2/2 .
$$
The rotating frame differs by at most $.100|s|$. Hence
$$
 |D-D_*|\le\sqrt{.02068^2+.00208^2}+.260(.00065+.0000047)<.020955 ,
 \qquad |K-K_*|<.03969 .
$$
With $L=.0049$, $|H-1|\le .38L^2/(2-.38L^2)$. Consequently
$$
 |H-H_*|\le (L^2/2)(.03969+.38^2 L^2/(2-.38L^2)).
$$
The relative squared error against $dy^2+H_*^2dq^2$ is below $.96$ ppm.

Next take the old curve itself with $|w-w_*|\le .0041$. Its speed and $c(q)$ are fixed, since the tangent, the ambient acceleration and the oriented tangent plane on this curve are those of the old isometric screw, with a consistent choice of side. Specifically $c$ is obtained in the original common metric by taking the signed geodesic curvature of the parameter line. We use $|c|<.381$. To reproduce the latter loose bound in the script, include the following inside the broad-window loop immediately after the call to push, using the same jets and directed arithmetic.

~~~js
const D=jets(w,ph), {norm}=makeSpine(b,cfg);
if(!(div(norm(D.X2),b.g.sq(norm(D.X1)))[1]<.381))throw Error('curve');
~~~

Take $|y|\le L=.00315$. One has $\lambda\ge .7336$, so $|\Delta s|\le L/.7336<.00430$. This stays within $.005$ in latitude by the speed lower bound. In the rotating frame the absolute angle is below $L/.90+.126(.00430)<.0041$. Hence $D>.1924$ and $-.449<K<-.258$. Use
$$
                  H_*=1+c(q)y+.3535\,y^2/2 .
$$
By two integrations $|H-1|\le (.381L+.449L^2/2)/(1-.449L^2/2)<.00121$. Thus
$$
 |H-H_*|\le L^2(.0955+.449\cdot.00121)/2,\qquad
              |(H/H_*)^2-1|<.96\cdot10^{-6}.
$$
These coordinates are one-to-one. Indeed the unit $q$ direction is parallel along the transverse geodesics since it is the normalized orthogonal Jacobi field with $H>0$. Its scalar product with $T$ starts above $.927$ by the broad-window cos bound of the jet routine and changes by at most $.296(.00430)$. Thus $s$ strictly increases with $q$ at fixed $y$. Extend the initial curve to $|w-w_*|\le .006$ using the wide tube, on which all the same estimates apply. Every $s$ attained on the desired rectangle is now attained for every $y$ in the extended one since $.001(5.002)>.00430$. At fixed such $s$ the angle varies strictly monotonically with $y$ by the nonzero coordinate determinant. Its range in the rotating frame is shorter than a full turn. This proves injectivity on the original rectangle. Both geodesic constructions vary smoothly with pitch.

## Why the two labels cannot simply be identified

Even if speeds on the two curves can change, fixing both as transverse material curves on one surface forces a large error at their crossing. Along the original arc, $dX/ds=(1-aU)T+a\tau J$, while the circle points along $J$. The endpoint jet intervals in the script give $U>.2573$, $\tau<-.09823$ initially and $U<.221$, $0<\tau<.00075$ finally. With consistent orientations the two unit-tangent cosines are respectively below $-.114$ and above zero. For the unoriented comparison, the first absolute value exceeds $.1142$ and the second is below $.00085$, giving a difference above $.113$.

If a Gram form is within relative $e<1$ of $g$, its cosine for any two vectors differs from the $g$ cosine by at most $2e/(1-e)$ by scaling to $g$ unit vectors and bounding the product of their new norms between $1-e$ and $1+e$. Thus even using $.113$ the joint material error must exceed $.027$. The two separate strip estimates cannot supply such a joint labeling. The distinction concerns specifically the physical curves just constructed. It leaves open a different return profile or a moving cut across the tube.
