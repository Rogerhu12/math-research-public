# R1733. An exact isometric bridge between two moving platforms and its two possible sides

**Proved.** Two upper platforms of [R1729](R1729-width-of-the-three-upper-platforms-and-a-smaller-return-for-joining-them.md) admit an exact joining strip throughout their motion in a flat-core version with an actual curved polar interior. The strip is long, thin, and intrinsically flat. Its material ends join on open sets with all derivatives, despite the varying relative translation of the two platforms. In isolation the strip has a signed normal tube through $.285$. Neither choice of vertical side can occur in a closed solution at reach $.1D_0$. The obstructions involve the rest of the surface, and for one side they apply to more general turns.

## A fixed input with exact plane data

Take the $p=1$ formulas from R1729 directly, with $k_0=0$ and the smooth bend rate there. They specify a true disk with a regular planar centre, without taking any limit during the motion. On the retained core $r<.15$ one may use the graph
$$
 (x,y)\longmapsto \big(R_t(x,y),f(x,y)\big)
$$
for any small smooth fixed function $f$ of compact support there, where $R_t$ is planar rotation. The metric on this part is the fixed tensor $dx^2+dy^2+df^2$. Taking a small multiple of $x^2+y^2$ on a smaller disk and tapering it to zero gives positive curvature near the pole. The graph formula agrees on an open annulus with the rest of the moving plane. Outside this part use exactly the plane, cylinders and upper platforms described in R1729. The strict open-surface estimates there hold for this input by the same formulas and compactness under small graph changes. The coefficient $p$ and all other inputs remain fixed, with no error floor in the metric.

Identify the horizontal plane with the complex numbers. Take the two arms with unit directions $e_0=1$ and $e_1=e^{2\pi i/3}$, and write
$$
 E=(e_1-e_0)/\sqrt3,\quad T=iE,\quad
 B=2.18,\quad \tau=.39,\quad \delta=\tau-t,\quad
 A=2+\pi/3.45+.001.
$$
Ignore the common height $Z_*$ of the platforms for a moment. Their centres are
$$
 P_j=e_j(A-B e^{i\delta}),\qquad
 P_1-P_0=E(d-iL_0\sin\delta),\qquad
 L_0=\sqrt3 B,\quad L=L_0\cos\delta,\quad d=\sqrt3 A-L.
$$
Each platform has material radius $.03$. For a material displacement $\zeta$ in its own development the physical displacement is $-e_j e^{-it}\overline\zeta$. Thus corresponding frames on the two upper planes undergo the same rotation.

## The strip and its exact registration

Use a single rectangular material strip with coordinates $s,v$, $0\le s\le L_0$, $|v|\le .0005$. For each time put
$$
 u=s\cos\delta-v\sin\delta,\qquad y=-s\sin\delta-v\cos\delta .
$$
This is an orthogonal change of coordinates. Near the first end use the material chart of the first platform with displacement
$$
 \zeta_0=\overline{E/e_0}\ e^{-i\tau}(s-iv).
$$
Near the second use $\zeta_1=\overline{E/e_1}\ e^{-i\tau}(s-L_0-iv)$. These identifications are time independent. The strips meet the respective upper disks through open patches of length less than $.03$. For example keep the overlap from $s=.020$ through the disk edge and similarly from the other end. This removes the two terminal parts of the rectangle already covered by the disks. At the near phase the centreline directions leaving the disk centres make angles $120^\circ$ and $60^\circ$ with the incoming tangential approaches. Thus the exits through the edges are separate from those approaches. Piecewise smooth lateral edges suffice.

Put $b=.0315$, $\epsilon=.0005$ and
$$
 r=\frac{2L-\sqrt3 A-4b-2\epsilon}{2\pi},\qquad
 H=\pi r+\epsilon .
$$
Throughout $|\delta|\le.39$ one has $.288<r<.382$. Build a unit speed plane curve with tangent $(-\cos\theta,\sin\theta)$ in the horizontal $E$ and vertical directions as follows.

1. Keep $\theta=0$ through $u=b$.
2. On an interval of length $H$ increase the angle by $\pi$ with derivative
$$
 r^{-1}\chi(w/\epsilon)\chi((H-w)/\epsilon)
$$
in the local interval coordinate $w$, using the smooth cutoff of R1709.
3. Keep $\theta=\pi$ for length $d+2b$.
4. Repeat the second interval from angle $\pi$ to $2\pi$, and keep angle $2\pi$ for another length $b$ and beyond.

The turn integrals are exactly $\pi$ by reflection of the cutoff. Each turn has zero total horizontal displacement by the symmetry of the rate, and the vertical displacements cancel. The total parameter length through the last specified straight section is
$$
 4b+2H+d=L.
$$
Integrate the tangent from $(X(0),Z(0))=(0,0)$, extending the first and last lines if necessary. Then $X(L)=d$ and $Z(L)=0$. The two choices of bridge are
$$
 F_t(s,v)=P_0+X(u)E+yT+\big(Z_*\pm Z(u)\big)h ,
$$
where $h$ is the vertical unit vector. The metric is exactly $du^2+dy^2=ds^2+dv^2$. The motion is strongly continuous in spatial $C^2$.

Where $u\le b$, the horizontal displacement from $P_0$ is $-E e^{i\delta}(s+iv)$, exactly the platform formula with $\zeta_0$. Similarly where $u\ge L-b$ the displacement from $P_1$ is $-E e^{i\delta}(s-L_0+iv)$. All of either overlapping platform disk lies within the corresponding straight range since $b>.03$. This establishes true matching on both joins. The resulting immersed surface has a new circuit through the two original arms. No agreement at just one instant or to just one order is being used.

In each straight-turn-straight half of the strip, injectivity of the normal map through $.285$ follows by the projection argument in R1709, since the turn is monotone, its total angle is $\pi$ and its rate is at most $1/r$. For points belonging to different turns, the horizontal coordinates $X$ of their offsets are at most $-b$ in the first turn and at least $d+b$ in the second. For example on the first half of the first turn integrate $\cos\theta$ against the nonnegative weight $1-\sigma\theta'$ for $|\sigma|\le.285$. On the second half integrate backwards from $X=-b$. The same works on the next turn. The initial straight piece is separated horizontally from the second turn and last straight piece, and the last straight piece from the first turn. A comparison with the middle segment uses just one turn. The tiny extensions allowed by $|v|\le.0005$ at the extreme ends cannot bridge the gap $d>1.26$. This proves regularity and injectivity on the isolated strip. Possible intersections with other parts of the full immersion have to be considered separately.

## The upward choice fails at the first vertical tangent

Suppose a closed continuation met the reach requirement with $\rho=.1D_0$. As in R1729, $.254<\rho\le1/3.45$. The inward normal must point upwards on the original planar part. Otherwise the two vertical-ruling samples there give
$$
 D_0\ge\sqrt3(1+1/3.45+\rho)+.24+2\rho>2.90 .
$$
Consequently the inward normal at the upper platforms is $-h$. In the upward strip it becomes $-E$ at the first vertical tangent. That point on $v=0$ has $X\le-\rho$, since at least $\rho$ of leftwards horizontal travel is needed to turn through $\pi/2$ under the curvature bound. This also follows by integrating $\cos\theta$ from zero to the vertical with $\theta'\le1/\rho$.

At $t=0$ we have $P_0\cdot E<-1.18$. Thus the corresponding inner ball centre has projection on $E$ at most $-1.18-2\rho$. On the second lower arm, take the R1729 vertical-ruling sample with transverse coordinate $+.24$. Its inner centre has projection at least
$$
 (\sqrt3/2)(1+1/3.45-\rho)+.12 .
$$
The two balls give
$$
 D_0\ge 1.18+4\rho+(\sqrt3/2)(1+1/3.45-\rho)+.12>2.90,
$$
a contradiction. This test needs only the indicated direction of the first projected segment, the inward normal at its start and the upward first vertical tangent. The shape of the later turn is immaterial.

## The downward choice conflicts with the core

At the near phase $t=\tau$ take $v=0$ and the middle of the central straight segment. Its horizontal position is $(P_0+P_1)/2$, at radius $(A-B)/2$ between $.36$ and $.37$. Its height is $Z_*-J$, where
$$
 2/3.45\le Z_*\le2/3.45+.001,\qquad 2r\le J\le2r+\epsilon
$$
by integrating the sine over the turns. Here $.378<r<.382$. The point therefore lies strictly below the plane and less than $.19$ from it. Its vertical projection belongs to the retained flat core, outside the optional graph. The ball of radius $\rho$ tangent below that core point contains the new point in its interior. This is impossible at the required reach.

The two exclusions distinguish the frame-matching task from the placement of a thick closed surface. In particular they leave open bridges with different developed directions, more than one transverse axis or genuinely varying Gaussian curvature.
