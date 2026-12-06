# Two unrolling Euclidean disks and a separate eccentric equator with a full hard unit tube

Take a material disk \(x^2+y^2\le S^2\) with \(S=3.2\), and write \(c\) for a time-dependent bending radius increasing continuously from 1.45 to 5. The disk is exactly isometric throughout this large unrolling. Place its reflected copy across \(z=h=-1.025\). A separate vertical cylinder with a full two-sided height .40 lies above and below the same plane. The three pieces satisfy all ordinary and opposite unit-ball comparisons throughout the motion, and the initial convex hull of their compulsory interior balls has diameter below 9.701. Four actual endpoint markers give distance greater than 3.0786 modulo the full group of Euclidean isometries. On suppressing the material rotation entirely, the genuine unrolling itself gives a displacement greater than 2.249 even after optimal translation and orthogonal alignment of the four axial marks and their reflected positions. These estimates specify three actual components with exact common metrics. A continuous family of connecting annuli satisfying the same requirements remains to be constructed.

## Disk and equator

For each \(t\in[0,\pi/2]\), choose \(c=c(t)=1.45+(5-1.45)2t/\pi\). In the reference axes set
\[
 F_c(x,y)=(c\sin(x/c),y,c(1-\cos(x/c))),\qquad
 N_c=(-\sin(x/c),0,\cos(x/c)).
\]
The upward native normal \(N_c\) points toward the prescribed inside. The upper map is \(R_{-t}F_c(R_t(x,y))\), with \(R_t\) about the vertical axis in both the Euclidean material plane and space as appropriate. Horizontal reflection gives the other disk. Direct differentiation gives the single metric \(dx^2+dy^2\) and principal curvatures \(0,1/c\), up to normal sign. The patch is one-to-one because \(S/c<\pi\) for all permitted \(c\).

In the axes before common rotation, the receiver is the radius \(a=1.15\) vertical cylinder centered horizontally at \(d e_x,\ d=5.65\), extending from \(h-L\) to \(h+L,\ L=.20\). Its outward normal points radially away from the cylinder axis. A fixed angular material registration, or any time-dependent rigid angular shift, gives the exact metric \(dz^2+a^2du^2\). A common rotation \(R_{-t}\) in space puts it in the axes of the two moving disks. Its interior signed centers have horizontal radius \(a-1\).

## Complete ball comparisons and intrinsic short chords

Each upper disk lies on a complete round cylinder of radius \(c>1\). Every ordinary unit tangent ball misses the complete cylinder, and the two oppositely signed centers at arbitrary base points have distance at least two, since their cylindrical radii differ by two. Its open unit normal strip is injective. The same statements hold on the reflected disk and the separate cylinder of radius \(a\).

For the two opposite disks, the upper bare surface has height at least zero. The signed centers \(F_c+jN_c\) have height \(c-(c-j)\cos(x/c)\ge j\). Reflecting the corresponding inequalities across \(z=h\) gives bare separation at least \(-2h=2.05\), all ordinary distances at least \(1.05\), and opposite-center distances at least \(2.05\).

For the upper disk against the receiver use \(j=0,\pm1\) towards the inside of the disk and \(k=0,\pm1\) towards the outside of the receiver. Physically opposite centers thus have \(j=k\). The hard signed horizontal \(x\) coordinate is \((c-j)\sin(x/c)\) and is at most \(S+\max(0,-j)\). For each required \((j,k)\), the value \(d-a-k\) exceeds this bound. Minimizing over both the true material \(y\) and all receiver angles therefore gives at least the planar distance from the hard signed point to \((d-a-k,z)\) in the \(xz\) plane. The hard signed point in that plane belongs to the circle of center \((0,c)\) and radius \(c-j\). Thus an all-pair lower bound at any height \(z\in[h-L,h+L]\) is
\[
  \sqrt{(d-a-k)^2+(c-h-L)^2}-(c-j).
\]
Its derivative with respect to \(c\) is negative, so the entire closed phase interval is covered by substituting \(c=5\). The resulting excess over the required radii is bounded below by the following numbers.

| Disk \(j\) | Cylinder \(k\) | Required distance | All-phase excess |
|---:|---:|---:|---:|
| 0 | 0 | 2 | .36074 |
| 1 | 0 | 1 | 2.36074 |
| −1 | 0 | 1 | .36074 |
| 0 | 1 | 1 | .79563 |
| 0 | −1 | 1 | 2.01128 |
| 1 | 1 | 2 | .79563 |
| −1 | −1 | 2 | .01128 |

Reflection gives the same bounds for the lower disk. In particular, on all time slices pairs from separate pieces have bare distance at least two. On a single disk, two material points at plane distance \(l\) have bare distance at least \(2\sin(\min(\pi/2,l/2))\). For \(l\le\pi\) integrate the turning bound along their straight material segment, whose spatial curvature is at most \(1/c<1\). For \(l\ge\pi\), write \(x_*=|\Delta x|\). If \(x_*\le\pi\), then \(2c\sin(x_* /(2c))\ge2\sin(x_*/2)\). Adding \((\Delta y)^2\ge\pi^2-x_*^2\) gives squared length at least four, using monotonicity of \(x^2-4\sin^2(x/2)\). For \(x_*\in[\pi,2S]\), the smaller of the two endpoint values of \(2c\sin(x_*/(2c))\) bounds the entire interval from below. At \(\pi\) this is at least two. At \(2S\) it increases with \(c\) and is already above 2.33 for \(c=1.45\). These are the within-disk necessary comparisons for an eventual common-metric completion with reach one.

## Interior balls, true shape change and four marks

At the initial time, an interior disk center is
\[
 ((c-1)\sin\theta,\ y,\ c-(c-1)\cos\theta),\qquad c=1.45,\quad \theta=x/c.
\]
To bound its squared distance from \((0,0,h)\) substitute \(y^2\le S^2-c^2\theta^2\). The right side decreases for positive \(\theta\), since \((c-1)(c-h)<c^2\) and \(\sin\theta\le\theta\). Hence the two complete sets of hard interior balls have convex-hull diameter at most \(2+2\sqrt{S^2+(1-h)^2}<9.574\). The reflection only negates the vertical coordinate relative to the chosen plane. The same bound holds for these two pieces throughout the motion because \((c-1)(c-h)<c^2\) for all \(c\le5\). The two extremizing centers at \(x=0,\ y=\pm S\) on opposite disks actually attain this bound for the union of their balls.

For the required **initial** diameter between the disks and receiver, the horizontal center distance is bounded above by \(\sqrt{(d+c-1)^2+S^2}+a-1\), and the vertical one by \(2c-1-h+L\). The resulting Euclidean norm plus two is below 9.701. Two receiver balls have joint diameter at most \(2+2\sqrt{(a-1)^2+L^2}=2.5\). Taking the convex hull preserves diameter.

Let \(A_0=c_0\sin(S/c_0), Z_0=c_0(1-\cos(S/c_0))\), and analogously \(A_1,Z_1\) at \(c_1=5\). Take the two antipodal \(x\)-axis marks on each disk, and center all coordinates at \((0,0,h)\). Initially these four marks are \((\pm A_0,0,\pm(Z_0-h))\). Their corresponding endpoints are \((\pm S,0,\pm(-h))\): the material quarter-turn selected the initial \(y\)-axis coordinates of the physical unrolled disk, and the inverse spatial rotation put them back on the \(x\)-axis. The signs agree independently. The two centered covariances give a positive diagonal cross-covariance on the \(xz\) plane, so the orthogonal Procrustes minimum of the mean squared error is attained at the identity. Translation also minimizes at zero. Every one of the four errors there is equal. The supremum quotient distance on this four-mark subset is consequently **exactly** \(\sqrt{(S-A_0)^2+Z_0^2}>3.0786\). This exceeds \(0.3(9.701)\).

The actual unrolling changes the image as well. If material phases and spatial yaw are removed on both ends, the same four original \(x\)-axis marks now have optimally aligned error \(\sqrt{(A_1-A_0)^2+(Z_1-Z_0)^2}>2.249\) by the same positive-covariance argument. More intrinsically for unmarked images, the open disk has constant absolute mean curvature \(1/(2c(t))\). For a fixed compact \(C^2\) completed initial image the set of absolute mean-curvature values whose level sets have positive area is at most countable. Every later closed image congruent to that initial one must contribute its current disk value to this set. Strict monotonicity of \(c(t)\) and continuity of the four-mark bound therefore leave a phase with strictly positive full unmarked Hausdorff quotient distance in any terminal open interval where the strict material-amplitude inequality persists. This conclusion is conditional on an actual completed family and its actual initial diameter.

The two endpoint traces do not supply the missing common metric on the long connecting annulus or diameter control for its free points. In particular, exact isometry of the Euclidean disk is not an asserted global solution of the closed problem.

The [directed scalar check](../scripts/r940_verify_a_finite_family_of_genuinely_unrolling_euclidean_disks_and_a_whole_eccentric_equator_by_scalar_directed_bounds.py) is pinned at 8c8c47db57b7b5dfab21f99f8afd19565fdd9219, blob 1902273c25c62e2c871ed6c5d08fecdff6582360. Run 47667874326, job 146139901958, completed successfully and saved artifact 15995402845, 556 bytes, SHA-256 d8e52ddba26c6062e2baa22ee2b2f2d8dd99af7a394b894e78b378b8b2ca377c. The angular and radial arguments above reduce all its full-domain comparisons to the displayed scalar enclosures.
