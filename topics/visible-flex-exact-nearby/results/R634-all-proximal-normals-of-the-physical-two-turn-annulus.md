# The normal cones of the full physical annulus, including its boundary

For the [spatially closed true solution](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) on the compact annulus between the two true turns, use the center of that proof. The map into the unit sphere given by dividing by the Euclidean radius is one-to-one, and the image in Euclidean space has reach at least $.127$. In particular it is an embedding. This assertion includes nearest points lying on either of the two boundary circles.

## Cross sections of the complete normal cones

Use increasing material time from south to north and the positively oriented orthonormal frame $(U,V,N)$ of the spatial proof. Take $s=-1$ on the south rim and $s=1$ on the north. Here $sU$ is the outward conormal. In addition to $X+hN$ on the closed annulus, take the two strips
$$
 Y(\theta,y,h)=X(\theta)+s y U(\theta)+h N(\theta),
 \qquad 0\le y\le .127,\quad |h|\le .127 .
$$
The position, angular derivative and their coordinates in the frame are
$$
 Y=(z_1+s y,z_2,z_3+h),\qquad
 Y_\theta=(-hP,\ w+s yu-hQ,\ s yP).
$$
Here $z=(v_\tau/w,v_\theta/w,-\sqrt W)$ is the actual support vector at the corresponding turn, $Q=w\,II(V,V)$ and $P=w\,II(U,V)$. The vector $a=V(0)\times V(\pi/3)$ is constant at both rims, since the mixed entry vanishes along the two reflection meridians. It has length $\sqrt3/2$. Use this axis with the given orientation. The [mirror-plane comparison](R634-fixing-the-actual-latitude-on-the-two-closed-angle-meridians.md) gives $V(0)\cdot V(\pi/3)=1/2$.

On the compact band let $S$ denote its shape operator. We have $\|S\|<7.5$. Indeed at the reference scalar $v_A$ the R494 transfer gives a Hessian discrepancy relative to the R489 reference below $.014749+.000101$ on the negative band (the R607 changes of the three entries are smaller than $.000100072,4.022\,10^{-9},4.998\,10^{-9}$). The radius and derivative tolerances for $v_A$ were verified in the mirror-plane proof. The R489 interval shape test, charging $.25$ before division by absolute support, therefore gives $\|S_A\|<7.078$ for this algebraic shape, without any immersion hypothesis on $v_A$. The [actual comparison](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) adds less than $.082571$. The true support satisfies $z_3<-.7809$. Consequently $I-hS$ is positive definite and $z_3+h<0$. These give the corresponding nonzero Jacobians of the three-dimensional normal map and the radial projection of each two-dimensional level.

The following table gives uniform lower bounds on the **actual** boundary strips. The quantities are unnormalized. Put $A=(Y_\theta)_2$, $B=-(z_3+h)A+z_2s yP$, $J=a\cdot(Y\times Y_\theta)$.

Use also
$$
 D=(Y\cdot Y_\theta)\,a\cdot(Y\times N)-(Y\cdot N)J.
$$
The last two columns are the tests of the two mirror half-spaces described below. Their bounds apply to the maxima involving integrated signs of the derivatives, not positive lower bounds for the positions at their zero endpoints.

|rim|$A$|$B$|$s\,a\cdot Y$|$J$|$D$|start test|end test|
|---|---:|---:|---:|---:|---:|---:|---:|
|south|.7042|.6064|.8973|.4975|.3520|.5628|.6022|
|north|1.4464|1.4085|.4954|1.7501|1.6111|1.0005|1.0246|


The signs of $A$ and $B$ give the corresponding Jacobians in the adjoining strips. In fact when the outward coordinate is used with its correct time sign the transverse derivative is $U$, so the two determinants are $A$ and $-B$ (the second before positive radial normalization). Along a rim the common angular and $h$ tangents agree on the two pieces. The one-sided Jacobians have matching orientation. Thus both the three-dimensional map and each radial projection at fixed $h$ are local homeomorphisms there. This follows in a chart straightening the image of the common face, since the two one-sided inverse functions cover opposite sides. At exterior faces and corner values one uses the corresponding one-sided assertions, or extends the explicit strip formulas locally. In particular $A,B>0$ suffice without matching the derivatives transverse to the interface.

## Global degree and change of level

At each fixed $h$ the extended annulus projects onto the belt between its exterior boundary curves on the unit sphere. To see this, both boundaries have strictly increasing azimuth by $J>0$. Each reflection sector stays strictly inside its corresponding open azimuthal sector except for its endpoints, since
$$
 V(0)\cdot Y>0,\qquad V(\pi/3)\cdot Y<0
       \qquad (0<\theta<\pi/3).
$$
The endpoint dot products with their respective normals vanish by reflection. The two planes meet at angle $\pi/3$, and their indicated half-spaces select a sector of opening $\pi/3$. Hence each curve is a simple graph winding once. The sign of $s\,a\cdot Y$ separates them into opposite hemispheres. Fill their exterior components on the unit sphere by disks mapped homeomorphically onto these components. In increasing time and angle the projected orientation is negative, since the determinant on the body has the sign of $z_3+h$. In latitude and azimuth coordinates on the target this means increasing latitude at fixed azimuth for increasing time. Thus the fills lie on the opposite sides from the adjacent annular collars. They give a local homeomorphism from a sphere to a sphere. Compactness and simple connectivity make this a homeomorphism. This proves the belt assertion and injectivity on each level.

Fix a unit direction in any of these belts. It cannot be an axial direction. On the closed set of levels where it occurs, the radial distance is continuous by compactness and the uniqueness just proved. It is locally strictly decreasing in $h$. In fact in a smooth body chart its logarithmic derivative at fixed direction is $1/(z_3+h)$ by taking the scalar product of the velocity with $N$. In a strip the same computation with $U\times Y_\theta$ gives $-A/B$. At a seam the inverse in direction and level coordinates is piecewise smooth and locally Lipschitz with these two negative one-sided bounds. One way to see the strict decrease is to extend the two local inverse branches smoothly across the interface to a neighborhood, where both radial values decrease along the level line. A continuous selection between two decreasing functions is decreasing, since a switch must occur at an equality. At an exterior edge extend the strip a little across that edge. This also proves local strict decrease on the closed set of levels, including any levels of boundary tangency.

An intervening gap of levels has endpoints on the **same** exterior boundary by separation into opposite hemispheres. Along that boundary at fixed azimuth the squared radius has derivative
$$
 \frac{d}{dh}|Y|^2
 =2\left(Y\cdot N-(Y\cdot Y_\theta)
         \frac{a\cdot(Y\times N)}{J}\right)=-2D/J<0 .
$$
This uses only the azimuth equation, so it holds also when the direction considered is outside the belt. Fill each gap by that decreasing value of the radius. The filled function is continuous, since this boundary-radius function is continuous on the full interval and agrees at the gap endpoints. It is locally decreasing everywhere by the preceding local comparisons and the decreasing gap values. This proves strict decrease across the full set of levels. In particular distinct levels cannot meet. The argument on the chosen direction concerns ordinary radius, with the squared and logarithmic derivatives used just for signs.

For any point at distance less than $.127$ from the compact band a nearest point exists. In the interior its difference vector is normal. At a boundary point its difference vector is orthogonal to $V$ and has nonnegative component along $sU$ by one-sided minimality. It therefore belongs to the strip above, since $y^2+h^2<.127^2$. The injectivity on levels and their separation give a unique nearest point, counting the common edge only once. This proves the stated reach.

## Reproduction of the root inequalities

The [boundary computation](../notes/r508_physical_material_integral/r634_physical_outer_skirts.py) uses the same scalar, metric and angular interval consumer as the [two-axis calculation](R634-opposite-axial-curvature-signs-on-the-closed-angle-body.md). It intersects its radial partition with both root brackets, retaining **all** cells that meet either bracket. The program reuses the original evaluation through $C,M,W$ verbatim. These bound the explicit R607 field, with both clock prices and the signed second-derivative allowances included. For $v_t/w,v_\theta/w$ enlarge each original scalar component by $.0000021$ before adding the true support-coordinate errors. This covers the negative-band R607 change by the seven narrow slots, the $t$ slots, the pulse and the log-radius change in the mirror-plane comparison. Use $-\sqrt W$ directly for the last entry.

Take $n=16384$ equal cells centered at $2\pi j/n$ in the balanced angle, intersected with $[0,\pi]$. The first and last have half length. The physical derivative of the balanced angle is the positive function $J_b=3(1+a_b^2+2a_b\cos y)/(1-a_b^2)$, $a_b=\operatorname{binary64}(.43)$. In this paragraph $y$ denotes the balanced angle. In this coordinate the auxiliary angular ODE rotates by the skew generator with axial vector $(Q_A,-P_A,u)/J_b$. Start with identity at angle zero, in coordinates where the unrolled reference of the spatial proof has this initial frame. Add $2\,10^{-7}$ to that proof's true frame errors to cover the angular connection defect over length $\pi/3$. In particular the initial and terminal angular tangents for $a$ include the true frame allowance, and the terminal one additionally includes the full integration error. All products in the tests of $Y$ and its angular derivative use the **true** $z,Q,P$ allowances as well.

For clarity, the three-by-three integration check uses the following error bounds. Each cell has length $\delta\le 2\pi/n$ and the sum of component magnitudes including radii is below 20. Replacing the generator by its center changes the exact endpoint by at most $\delta$ times the sum of the three radii by orthogonality. Use degree four for the exponential of the centered skew increment. Its omitted norm is bounded by $(20\delta)^5/120$ by the real orthogonal integral remainder. For the rounded update the code uses the larger additive allowance $2\,10^{-11}$ per step. Indeed the stored matrix entries have absolute value below $1.01$, the increment entries have magnitude below $.008$, the three nested polynomial products have intermediate entries below $1.1$, and each three-term dot product costs below $10^{-14}$ per entry including its following addition (using unit roundoff $2^{-53}$). The rounding of the increment and step adds less than $10^{-15}$ per entry. Even propagating each of these component errors by 100 in operator norm and charging four times the exponential remainder stays within the allowance. Errors from previous steps propagate against the exact orthogonal update with factor one. Cell interiors use the additional maximum generator times the whole cell length. The nonnegative radius sums use a factor $1.000001$ and a terminal $10^{-10}$ pad, covering fewer than $10^5$ operations at unit roundoff. The printed ball infima are lowered by a further $10^{-12}$.

For the mirror half-space tests, from either endpoint take the larger of the signed position lower bound and the running minimum of the angular velocity dotted with that endpoint normal, starting from that endpoint. If the second term is positive, integrate from the corresponding exact zero, reversing direction for the terminal endpoint. This proves the strict position signs in the open sector, including the first and last angular cells. The final test splits $[0,.127]$ in two and $[-.127,.127]$ in four, padding each half width by $10^{-9}$. All the reported inequalities concern the full products of those intervals and all retained angular and root cells.
 
The [workflow](../../../.github/workflows/exact-nearby-e68-r634-boundary-skirts.yml) at ce1735201fa43d76902c2fae93f539fd394168ca reads the two pinned archives 16274223312 and 16237197415 and verifies the outer and inner SHA-256 digests before execution. [Run 48641427017, job 149491722292](https://github.com/Rogerhu12/math-research-public/actions/runs/48641427017/job/149491722292) gave one retained root cell per side, respectively $[4.671418214842624,4.671422902342671]$ and $[6.230913831389319,6.230920331080978]$ in binary64. Its two angular integration errors including the cell ranges were below $.009417,.008775$. The two rows above round down the first seven columns of `subdivided full skirt`. Full standard output file `boundary.txt` SHA-256 `b159b278652b5fe1bf29fd8a6a32c1096cfa23cf85060bb2be9f34bdcbc2a501`, also verified by hashing these LF-terminated lines from the job log.
