# R1757. Two pairs of crossings for the whole three-arm platform family

**Proved with a finite cover.** No closure of the R1717 disk in the R1725 bends can satisfy the required reach and metric comparison if the three arms carry upper-plane marks in a common registration of the form (5) throughout $0\le t\le.78$. The choice of material radius and angle of the marks is free within those hypotheses. This replaces the fixed numerical platform of R1753 by an entire two-parameter family, with the actual reach threshold allowed to vary as well. The argument uses ordinary boundary crossings in arbitrary topology.

## A shorter convex upper bound

Take units of a radius no greater than the reach of a closed $C^2$ surface. For a proposed surface point $X$ and a reference mark $Q$ write $h$ for the length of the tangent projection of $X-Q$ at $Q$ and $z$ for the absolute normal component. Set
$$
 s=\sqrt{h^2+(1+z)^2},\qquad \phi=\arctan(h/(1+z)).
$$
For $s<3$ the following convex function of $X$ bounds the intrinsic distance to $Q$ from above when $X$ is on the surface.
$$
 U(h,z)=
 \begin{cases}
 2\arcsin(\sqrt{h^2+z^2}/2),&h^2+z^2\le 2z,\\
 \phi-\arccos((s^2+3)/(4s))+2\arcsin\sqrt{(s^2-1)/8},&h^2+z^2\ge2z .
 \end{cases} \tag{1}
$$
The first line fills out the tangent ball for convex interpolation. In the second line take a unit-speed geodesic step of length $t$ towards the tangent projection as in [R1741](R1741-a-forbidden-segment-from-an-inner-gap-to-the-exterior-of-the-three-arms.md). For $0\le t\le\min(h,\pi/2)$ the residual chord has squared length at most
$$
 c(t)^2=(h-\sin t)^2+(1+z-\cos t)^2=1+s^2-2s\cos(\phi-t).
$$
Where $c(t)<2$ the total cost is at most $t+2\arcsin(c(t)/2)$. On $[0,\phi]$ the minimizing step is the nonnegative part of $\phi-\arccos((s^2+3)/(4s))$. Indeed at a positive critical point differentiation gives $c^2=(s^2-1)/2$. The derivative is negative before this value is reached and positive afterwards, as seen by squaring the comparison of $2s\sin(\phi-t)$ and $c\sqrt{4-c^2}$. There is no gain by increasing $t$ past $\phi$. The computed step lies within the allowed range and proves (1). At $h=z=0$ use zero.

For convexity on the second branch write $U=\phi+F(s)$. Then
$$
 F'=\frac{3\sqrt{s^2-1}}{s\sqrt{9-s^2}},
 \qquad s^3 F' F''-1=\frac{8s^4}{(9-s^2)^2}>0.
$$
In an orthonormal radial and angular frame the Hessian has diagonal entries $F'',F'/s$ and off-diagonal $-1/s^2$. Both partial derivatives in $h,z$ are nonnegative since $sF'\ge\sqrt{s^2-1}\ge\tan\phi$. The first branch is convex and increasing in each nonnegative coordinate. At their common boundary with $s>1$ the steps agree at zero and differentiation of the cost in $t$ gives zero there. Hence both the value and the gradient agree. Restricting to lines proves convexity throughout the quadrant in the stated domain, with continuity at the origin. Composing with the norms of the two linear projections gives the claimed convexity in position.

### An exact four-radius threshold

Two marks with the same oriented normal, separated by a tangent chord of length less than $4$, have intrinsic distance at most $2\pi$. To see this apply the midpoint segment argument of [R1729](R1729-width-of-the-three-upper-platforms-and-a-smaller-return-for-joining-them.md) with $U$ in place of the earlier cost. For chord length $2a$ we need only $1\le a<2$. Take the normal segment of radius one at the midpoint. A surface intersection gives cost at most $2U(2,1)<6.20$, since the step $\pi/4$ costs at most $\pi/4+2\arcsin((\sqrt8-1)/2)<3.10$. Otherwise join the endpoint of that segment on the side of the two opposite tangent centres to each such centre. There are boundary points at distances $y_1,y_2\in[1,a]$ along these two horizontal segments, giving cost at most
$$
 U(y_1,1)+U(y_2,1)+2\arcsin(a-(y_1+y_2)/2).
$$
Convexity reduces this to the corners. Use $U(1,1)=\pi/2$, $U(a,1)<3.10$ and $\arcsin((a-1)/2)<\pi/6$. The maximum is at most $2\pi$. For data tending to the stated ones with limiting chord **strictly** below $4$, the upper bound becomes $2\pi+o(1)$ by the same segment construction. The short chords retain strict margins. This replaces the $3.97$ cutoff of R1729.

## A second pair of crossings

For a pair of marks $Q,P$ with known lower bound $L$ on their intrinsic distance, write $U_Q(v),U_P(w)$ for (1) at their respective tangent data. Declare a pair of points $v,w$ admissible when
$$
 U_Q(v)+2\arcsin(|v-w|/2)+U_P(w)<L
 \tag{2}
$$
and the two $s$ bounds and the middle chord bound hold strictly. Two admissible locations cannot simultaneously belong to the surface. If (2) holds on the four corners of a product of segments it holds on that entire product, by convexity.

Use five spatial test locations $C_Q,C_P,M,E_Q,E_P$. Require $C_Q,C_P$ interior and $E_Q,E_P$ exterior. Test the two rectangles
$$
 [C_Q,M]\times[C_P,M],\qquad [M,E_Q]\times[M,E_P]. \tag{3}
$$
If $M$ were exterior the first would contain a pair of boundary points. If it were interior the second would. If it were a surface point the common corner already contradicts (2). Thus admitting all the corners proves impossibility. In particular we can use **different starting points in the known interior** even when no single inner ball touches a useful common forbidden region.

### Using separate exits for the two labels

Suppose a finite set of points $I$ is known to be interior, for instance by testing just the first rectangle of (3) with $M=I$ and known interior starts. Take a polygonal path from one such $I$ to a known exterior point. There must be a surface point $W$ on it. On any one subsegment $[l,r]$ the intrinsic distance from $Q$ to $W$ in that subsegment has the direct upper bound
$$
 \max(U_Q(l),U_Q(r)).
$$
Alternatively choose any known interior $I'$ and exterior $E'$. Some point of $[I',E']$ belongs to the surface. Using this point first gives the upper bound
$$
 \max_{v\in\{I',E'\}}\left\{ U_Q(v)+
       2\arcsin\left(\max(|v-l|,|v-r|)/2\right)\right\} . \tag{4}
$$
Require all arguments in the open domains as before. This also follows by convexity in both positions. Select any of the valid bounds for $Q$ on that subsegment and independently do the same for $P$. The exits and the choice of direct or indirect estimates can depend on the subsegment. If the two bounds sum to less than $L$ on every subsegment we have a contradiction. This test uses the existence of intermediate points on the unknown surface without needing their tangent data.

## Application to all three platforms

Keep the R1717 arms with the R1725 bend and $T=.78$, as in [R1753](R1753-two-exits-from-one-interior-point-exclude-any-closure-of-the-three-shortened-returns.md). Use the $p=1$ input first. Put
$$
 \kappa=3.45,\qquad A=2.001+\pi/\kappa,\qquad Z=2/\kappa.
$$
The only extra data needed are **one material mark in each planar return**, with the three marks in the same registration. In the first arm their common formula, before rotating by $2\pi j/3$, is
$$
 P_t=(A-B e^{i(\tau-t)}, Z_*),\qquad
 N_{P_t}=-e_z,\qquad 0\le\tau\le T,\quad 0<B\le A .
 \tag{5}
$$
We assume the marks stay on these planar returns throughout the clock. Thus $B\cos(\tau-t)\ge A-1$. The normal in (5) is the inward one by continuation from the bend, as in R1753. There is no restriction on the plate size, its access strip, or the rest of the surface. The same result applies to any sufficiently close true polar data with these limiting marks, orientations and time registration.

Write
$$
 x=A-B\cos\tau,\qquad y=B\sin\tau,\qquad P_0=(x,-y,Z_*).
$$
The actual radius $\rho=.1D_0$ is in $(.254,.289856)$ by R1729. At $t=\tau$ the marks have common normal and pair separation $\sqrt3(A-B)$. At the farther clock endpoint the horizontal separation of any two is at least $\sqrt3 A\sin(.39)>1.91$. This exceeds $2\pi(1.0000011)\rho$. Thus
$$
 (A-x)^2+y^2\le(A-4\rho/\sqrt3)^2,\qquad
 (A-x)\cos T+y\sin T\ge A-1 . \tag{6}
$$
Also $x\le1$ and $x\ge4\rho/\sqrt3>.58$. The second condition of (6) gives $y>.30$. On the next arm the mark in local coordinates $(1.745,.293)$ has inner centre with first coordinate below $-.75$ and second coordinate above $.719$, by the formula of R1753. The distance of this centre to the inner centre of $P_0$ is at most $8\rho$. In particular $y<1.20$. These loose ranges will contain the entire possible set.

Take $P=P_0$ and for $Q$ use that same local mark $(1.745,.293)$ on the **preceding** arm. For the second exterior test on the next arm use $(1.761,-.296)$. Both choices are below the slant cut and have absolute angle below $.167$. They lie on the constant part of the turn at time zero, as does $Q$ at $T$. The final position of the first upper mark has horizontal coordinates
$$
 \big(A-(A-x)\cos T-y\sin T,\quad (A-x)\sin T-y\cos T\big).
 \tag{7}
$$
The distance to $Q_T$ from (7) supplies the lower bound for (2), after dividing by $1.0000011$ and expressing lengths in the reach units used in that test.

## Finite certificate for the application

Use the [complete source](../scripts/r1757-intermediate-ray.cpp) with the [execution record](../notes/2026-12-11-r1757-platform-cover.md). The following describes the inequalities checked. The two preliminary searches in that record have no role in the proof.

The variables in one box are $x\in[x_0,x_1],y\in[y_0,y_1],\rho\in[R,H]$. The initial boxes cover $[.58,1]\times[.30,1.20]\times[.254,.289856]$ with steps $.025,.025,.002$, adding $10^{-6}$ on either side before clipping at the upper radius. Each subdivision halves all three intervals. Use $R$ for reach bounds. Diameter tests against known inner centres can instead use $H$. In fact replacing $\rho$ by $H$ in the centres moves each through $H-\rho$, so known pairs remain at distance at most $8H$ and the body remains within $9H$ of each. The empty tests are (6) using $2.30939<4/\sqrt3$, and the distance between the first upper inner centre and the inner centre at $(1.745,.293)$ on the next arm, using only horizontal components. They compare the best possible sides over the box with slack.

In the following nominal data use $c=.0005,e=0$ in the local cylinder formula of R1753 and $Z$ for $Z_*$. Thus the errors at the known cylindrical marks are below $.0000021$ and those in the platform heights below $.0000041$. The unit normals at the known cylinder samples are given by the exact angle formula in R1753, unaffected by these position approximations. The physical terminal lower estimate uses the lower ends of the three component differences in (7) minus $Q_T$, clipping the first at zero. The second is positive and the third is the platform height minus the terminal height of $Q$. Subtract $.00004$ from the resulting nominal norm and divide by $1.0000011R$ to obtain the target.

For any test point, use the largest horizontal distance to the initial upper mark over the parameter box in $h$, and $z$ from the nominal plane, in $R$ units. The $Q$ components use the nominal chord and the two projections at $Q$. Their errors, and those in the platform projections, cost less than $.000025$ in the Euclidean norm of the pair $(h,z)$, using $R>.2539$. The code evaluates (1) from above by trying one step $g$. It uses any candidate $0<g<h-10^{-6}$ below $1.57$, or zero. Evaluate the trial formula at the nominal arguments, with $.00004$ added to the residual chord before using the short-chord bound. Here one can first bound $U$ at the actual arguments by monotonicity, then take $h,z$ enlarged by their separate possible errors. The computed step fits these enlarged arguments. A sum of less than $.00004$ for the enlargement in Euclidean norm and arithmetic errors is enough by the triangle inequality in $c(g)$. Whenever the enlarged chord is less than $2$, the corresponding $s<3$ follows since $s-1\le c(g)$. A disabled estimate of $20$ cannot be part of an accepted cost.

The sets of interior starts consist of points near the outer edges of the union of $R$-balls at the radius-$.60$ lower core circle. Their membership in the strict interior is tested directly. Exterior candidates have horizontal coordinates $(u,-v)$ and height $z_0$. Use the $H$-centres at $(1.761,-.296)$ on the next arm and at the next upper mark. For the latter the horizontal position is
$$
 (-x/2+\sqrt3 y/2,\ \sqrt3 x/2+y/2).
$$
Use the smallest absolute first difference over its coordinate interval and the smallest second coordinate. For each of the two centres solve the lower distance test for a large positive $v$, and select the smaller $v$. The assertion checks that at least one of those two lower bounds exceeds $9H+.00002$. The resulting point is exterior.

The source tests (3) with all corners, or uses the first rectangle to generate an interior set. In the latter case it then tries paths with two straight segments from one of those points to a known exterior endpoint. Each segment may be halved up to six times. For (4) the minimizations over $I'$ and $E'$ are independent because the final operation on their costs is maximum. All estimates used on a subsegment, including the direct ones, cover the whole subsegment. Dropping a trial from a minimization can only lose a certificate.

### Arithmetic and cover counts

The source requires at least 64 significand bits for long double. The trigonometric inputs to the geometric formulas are reduced to absolute value below $1.6$. Sine and cosine use degrees $25,24$, respectively. The absolute Taylor errors are less than $10^{-19}$ there. For the inverse sine upper estimates the machine inverse routine only proposes a number. The code checks the angle range and the sine inequality with slack $10^{-12}$ by the series. The other machine inverse functions only propose a geodesic step. All trial coordinates and segment bisections can be taken as the actual stored numbers. Proving a ray worked requires only bounds at the stored test positions. For a bisected segment, the rounded midpoint differs by less than $10^{-17}$ in position. One may use the exact dyadic positions instead, since this error accumulates through at most six levels and is absorbed in the same allowances.

Here are more details on rounding margins. With unit roundoff at most $2^{-64}$ the initial constants, box endpoints, angle arguments and the local coordinates before any square root have absolute errors below $10^{-14}$. For example the sum of absolute terms of either series is below $5$, each term uses fewer than $70$ rounded elementary operations, and the arguments in the cylinder formulas use fewer than $20$ operations on magnitudes below $10$. The polynomial tests on squared distances prior to roots, including distance to a centre and the norm of a projected chord with $R>.2539$, have absolute arithmetic errors below $10^{-13}$. This also follows by carrying the series errors through the planar rotation, with coordinate errors below $10^{-16}$ before dividing by $R$, followed by the three-coordinate products and sums with normalized coordinates below $16$. The root wrapper checks a squared residual below $10^{-13}$, giving error below $.0000005$ even at a zero radicand with these allowances. For the normalized short chord between two stored test positions the squared position difference uses only three subtractions, squares and a sum on coordinates of magnitude below $4$, with absolute error below $10^{-16}$. Thus the root check costs below $.00000032$ before division by $2R$, covered by the $10^{-6}$ padding of that quotient. The reach-unit trial residual uses one root in the tangential projection and one in $c(g)$, with total numerical error below $.000004$ including division by $R$ and the second sine and cosine evaluation. The trial range checks ensure that omitted or sentinel values do not prove any comparison. The positive biases in the inverse sine estimates and final $10^{-6}$ cost margin cover the scalar summations. The position and centre checks have the stated separate allowances. Overlap by $10^{-6}$ at the initial box faces is ample for their construction and the shared bisection endpoints coincide exactly between children.

The resulting counts are as follows.

| Depth | Empty | Two pairs | Further subdivisions | No interior start | Intermediate path |
|---|---|---|---|---|---|
| 0 | 9579 | 1415 | 8 | 0 | 14 |
| 1 | 50 | 1 | 3 | 0 | 10 |
| 2 | 21 | 0 | 0 | 0 | 3 |

The first row covers $17\cdot36\cdot18=11016$ boxes. Each subsequent row accounts for eight children per subdivision. No terminal box remains. All tests use inequalities valid for the whole box, including the common lower bound for the material length. For sufficiently close polar inputs one can otherwise take a sequence tending to the stated data, pass to a subsequence of the three parameters and repeat the fixed finite witnesses in a box containing the limit. The geometric strict inequalities persist. The initial restrictions (6) are necessary in the limit by the four-radius threshold and the lower phase comparison. No limiting closed surface is needed.

This excludes an arbitrary closure for this registered family, even when only the three marked positions and normals on the upper branch are prescribed in addition to the lower disk. It leaves open other clock laws, different registrations on the arms and motions that leave the planar part before the end of the sweep.
