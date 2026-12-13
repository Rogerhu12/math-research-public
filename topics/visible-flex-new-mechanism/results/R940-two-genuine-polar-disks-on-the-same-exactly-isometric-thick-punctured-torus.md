# Two genuine polar disks on the same exactly isometric thick punctured torus

**Proved.** One can include both poles, each with an entire open disk about it, while retaining the moving screw and both opposite-center inequalities at $.87$ on the whole material, initial diameter below $8.655$ and both old strict material bounds above $.30D_0$. On the return and its two extensions one can retain area above $21.98$ and positive part of the curvature integral above $6.865$. The two rigid polar disks have one fixed relative pose. There is still one free boundary, including the gaps on the way from the moving screw to the back of these caps.

Use the [negative pole construction](./R940-an-exact-positive-curvature-pole-and-more-than-15-27-units-of-return-area-on-the-same-moving-handle.md) with exactly its indicated closing controls. Keep the negative side and a very thin whole waist collar. Replace the wider sectors on the positive side. In the common rigid frame from that proof, take origin $O$ and coordinates in the ordered orthonormal basis $e,N_*,J$. Thus the waist on the unaffected arc is $(0,\cos x,\sin x)$ with normal the same vector. At pitch $h$ the entire new piece uses the one rigid placement determined by this arc, which converges to the indicated anchor placement as the crossing windows shrink.

## The second end

Let $I=[86^\circ,224^\circ]$. Use the quarter circle of radius 2 and the indicated unit normal
$$
 C(t)=(2\sin t,0,2-2\cos t),\qquad
 d_t(x)=(-\sin x\sin t,\cos x,\sin x\cos t).
$$
Keep $C(t)+d_t(x)$ for $0\le t\le\pi/2$, $x\in I$. At $C(\pi/2)$ continue on the unit sphere with normal
$$
              d^+(x,u)=(-\sin x\cos u,\cos x\cos u,\sin u)
$$
for $0\le u\le\pi/2$, $x\in I$, and include the whole disk $u\ge86^\circ$ with all azimuths. The second pole is $(2,0,3)$. The first meridian derivative of the bend is $(2-\sin x)(\cos t,0,\sin t)$. The absolute principal curvatures are $1,|\sin x|/(2-\sin x)$, and on the sphere both are 1. All joins agree to first order in transverse unit length.

We describe the smoothing used below. Near $t=0$ take $t=y/(2-\sin x)$ in the bend formula and use the rigid hyperbolic waist on the other side. For the terminal join use $t-\pi/2=u/(2-\sin x)$ in the bend formula. These are nonsingular changes of charts that can be restricted to disjoint collars. For example use the two formulas $F_0,F_1$ extended across a join, and interpolate by
$$
 F_0+\eta\left(\frac{\log(v/\epsilon^2)}{\log(1/\epsilon)}\right)(F_1-F_0)
$$
on $\epsilon^2<v<\epsilon$ for the positive transverse coordinate $v$, using a smooth cutoff constant 0 and 1 near the ends and the unmodified formulas on the complementary sides. The first jets agree at zero, so the difference is $O(v^2)$ and its derivative $O(v)$. The extra second derivative terms tend uniformly to zero as $1/\log(1/\epsilon)$. The second form is a convex combination up to $o(1)$ in the common limiting metric. This gives uniform principal magnitudes below $1.01$ and uniform convergence in first jets. The negative-side smoothing is unchanged.

In particular at the waist there is a literal overlap with the original solution. Take the whole collar narrower than $\epsilon^2$, and apply the bend only on the sector with a small angular extension into the same rigid region. The actual crossing neighborhood may be taken still smaller. All smoothing choices are fixed on the material and rigidly transported, so the metric is independent of pitch. The angular sides can be slightly extended before rounding. On the sphere the full polar disk has its own regular chart.

## Self distances

First work at zero smoothing widths with the reference waist. For either center sign the bent tube and terminal hemisphere have the form $C+q d$ with $q=1\pm R$, $R=.87$. Each has distance exactly $q$ from the compact quarter circle and its indicated unique closest point there. Indeed in the first and reflected third coordinates $(a,2-j)$ the bend projects to $(2-q\sin x)(\sin t,\cos t)$, with positive factor. The hemisphere has $a>0$, $2-j\le0$, so the endpoint maximizes $a\sin t+(2-j)\cos t$ uniquely. The distance function is 1-Lipschitz. Equality at separation $2R$ would require the nearer center's closest point also to be closest for the farther center and both on the same ray, hence the same surface foot. This argument includes the whole starting ring and the full angular version of both pieces.

Against a center of either sign on the bent tube or hemisphere, the first coordinate there is nonnegative and the distance to the first axis at most $3.87$. On the negative reference neck, $0\le s\le T=1.98$, the other center, of sign $\sigma$, has first coordinate and radial distance
$$
 z=-Z(s)+\sigma R G(s),\qquad p=H(s)+\sigma R Z'(s).
$$
Here $G=H'$, $H(s)=\cosh(s/\sqrt{10})$, $Z'=\sqrt{1-G^2}$. We have
$$
 z\le-.88s,\qquad 0\le p-p(0)\le .057s^2 .
$$
Use $G\le.1067s$, $Z'>.977$, $1-Z'\le .1067^2s^2/1.977$, and $.05s^2\le H-1<.0517s^2$ for positive $s$, by the positive series. Thus moving the neck foot from $s=0$ increases squared separation by at least
$$
           (.88^2-2\cdot3.87\cdot .057)s^2 .
$$
On the negative polar sector and disk the axial coordinate of either center is at most $-Z(T)+.87G(T)<-1.74$, since the offset sphere radii are positive and tilt increases. This proves strict mixed self inequalities between distinct feet. The remaining negative self comparisons were treated in the first pole proof.

## All mixed comparisons with the screw

Run [the directed checker](../scripts/r940_fit_a_bent_second_polar_disk_to_the_isometric_return_under_the_original_diameter_budget.js) with Node. For a fixed old center write its coordinates $(a,n,j)$ and $D=2-j$. For maximum projection of $(p,q)$ on the unit circle over an angle interval $A$ use $m_A(p,q)$. Write $Q=[0,\pi/2]$. Let $r$ be the new center radius $1\pm R$ with the opposite sign. On the bend take $c=m_Q(D,a)$. The squared minimum over the whole two-dimensional sector is
$$
  n^2+r^2+a^2+D^2+4-4c-2r\,m_I(n,2-c).
$$
Indeed the coefficient of the projection in the squared distance is $-2(2-r\sin x)<0$, independent of $t$. On the hemisphere take $k=m_I(n,2-a)$. The squared minimum is
$$
 n^2+(2-a)^2+D^2+r^2-2r\,m_Q(k,-D),
$$
using $\cos u\ge0$. For the extra polar disk replace $k$ by $\sqrt{n^2+(2-a)^2}$ and $Q$ by $[86^\circ,90^\circ]$. For the initial inward diameter use both minus signs, replace all projections by minima, and use the negative norm in the last replacement.

The old coordinate box is obtained as in the [sector proof](./R940-more-than-7-537-units-of-exact-return-area-on-the-rolling-punctured-torus.md) from the midpoint and the projected derivative on the cell. Use the rounded midpoint of this box as an exact point and bound the distance perturbation by the norm of the box relative to it. For each arc of length less than $\pi$ the maximum projection is the larger endpoint value unless the direction lies in the arc, in which case it is the norm. The two oriented determinants test membership, retaining both bounds in uncertain cases. Minima use negation. Arithmetic inside these tests and in the distance enclosure is outward as in the common latitude code.

The twelve pitch blocks have the same endpoints in thousandths as in the negative pole proof. The number of equal subintervals per block, and strict lower bounds on the two distances in order old minus and old plus, are as follows.

|Block starting at|Intervals|Old minus|Old plus|
|---:|---:|---:|---:|
|-245|8|1.81743|1.84367|
|0|8|1.82058|1.84141|
|300|8|1.81792|1.83305|
|600|8|1.81269|1.82214|
|900|8|1.81902|1.82726|
|1100|8|1.82253|1.83044|
|1250|8|1.8273|1.83605|
|1350|4|1.82202|1.82766|
|1420|8|1.83156|1.84179|
|1470|4|1.8285|1.83657|
|1510|4|1.83045|1.83954|
|1540|2|1.82946|1.83782|

All $78\cdot1152\cdot 2\cdot3=539136$ comparisons resolved at the first indicated depths with 16 integration subdivisions. At the initial pitch 3072 old cells with 16 subdivisions each gave 9216 comparisons and maximum distance below $6.90577$. Every inward center of this new extension is within $2\sqrt2+.13<3$ of $O$, and those of the negative return are within 3 by the first pole proof. Thus the old limiting inward diameter bound $6.914943$ suffices.

## Transfer and area

These old-to-new bounds have strict slack on the full product. The self comparisons just proved are strict off the diagonal. For distinct limiting feet they transfer by uniform convergence in position and normal, using also the uniform first-jet convergence of the hyperbolic waist. Near either new join there are uniform extended graphs on a small fixed tangent disk by first-jet convergence, with uniform shape bound $1.01$. Short geodesics joining two nearby feet there have lengths tending uniformly to zero, by comparison with lifted line segments and restriction to a compact larger disk. The chord and opposite-ball midpoint estimates of the [wide waist](./R940-the-exact-hyperbolic-return-continues-through-a-full-width-of-3-10-with-reach-at-least-0-99.md) apply verbatim with $k_1=1.01$ and $r=.87$. Near the pole use the full sphere chart. The original screw crossing and the remaining waist pairs are unchanged. In particular no pair shrinking to a join requires uniform continuity of second derivatives over the smoothing widths.

Choose sufficiently small fixed widths, then thicken the old core and round free corners using the strict margins as before. The actual family is continuous in $C^2$ and embedded with both rolling signs. Each polar extension is a disk attached along a connected arc of the respective side of the collar. The whole polar neighborhood fills the tip of its sector and adds no identification along the free sides. The topology and the inward compression disk of the first construction persist. All old endpoint marks and the initial diameter bound persist as well.

For the area count take $\kappa=1/\sqrt{10}$ and $w=138\pi/180$. The retained negative panels, the continued negative neck and its sphere, the bend, and the terminal sphere give disjoint interiors. In that order their limiting areas are bounded below by
$$
 \frac{\pi}{90\kappa}\big(97\sinh(1.55\kappa)+5\sinh(.32\kappa)\big)>5.5168,\qquad
 1.6551,\qquad 6.0790,
$$
$$
 \frac{\pi}{2}(2w+\cos224^\circ-\cos86^\circ)>6.3271,\qquad w>2.4085 .
$$
The bend area element is $(2-\sin x)\,dt\,dx$ and its signed curvature measure is $-\sin x\,dt\,dx$. Hence the positive curvature integral on the two spherical sectors and the part $x>\pi$ of the bend exceeds in the limit
$$
 4.0164+w+\frac{\pi}{2}(1+\cos224^\circ)>6.865 .
$$
The numerical inequalities also follow by truncating the positive series for the hyperbolic sine after degree 7 and using alternating bounds through degree 12 for the cosines reduced to $[0,\pi/2]$. Discarding small neighborhoods of the joins preserves the announced strict estimates for the fixed smoothed moving surface. This treats the two ends with a single rigid relative placement, leaving the extension across the long free edge open.
