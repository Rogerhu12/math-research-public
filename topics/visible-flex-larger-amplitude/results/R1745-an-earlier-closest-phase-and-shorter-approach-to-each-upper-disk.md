# R1745. An earlier closest phase and shorter approach to each upper disk

**Proved on a disk.** We give a new input in the three-arm layout after the obstruction of [R1741](R1741-a-forbidden-segment-from-an-inner-gap-to-the-exterior-of-the-three-arms.md). The instantaneous upper planes, the motion relative to them, and the finite contact checks matter here. All three rigid upper disks remain. The initial diameter is below $2.75$, the material discrepancy modulo all Euclidean motions exceeds $.70$, the final diameter exceeds $2.99$ and the signed tube extends through $.285$. A common exact metric and a polar interior with nonzero curvature are available on the same fixed input. The unfilled surface is still required. A [parameter experiment](../notes/2026-12-11-r1745-moving-platforms-and-diameter-support.md) includes both the original registration and these new choices.

## The new geometry

Use the R1733 version of the lower disk and the symmetric turn of R1725. Thus $p=1$ is fixed, $\kappa=3.45$, $W=\pi/\kappa+.001$, $A=2+W$, and a smooth fixed small graph may be carried by the core below radius $.15$. Let $0\le t\le.78$. In each of the same three developed arm frames, take
$$
 B=2.20,\qquad \tau=.315,\qquad a=.110,\qquad s=.030 .
$$
Join $1.749$ to $(B+ia)e^{-i\tau}$ and thence to $B e^{-i\tau}$ by straight segments in complex material notation. Keep their $.001$ neighbourhood and the full disk of radius $s$ at the last point. These overlap the original arm on a patch of its slant cut, since the first segment has positive $x$ increment above $.37$ and negative $y$ increment of magnitude below $.59$. In particular its direction is transverse. The joins retain the same plane or cylinder formula on open sets.

The moving development is $\xi+iY=(x+iy)e^{it}$. The whole extension beyond the slant cut satisfies $\xi>1.23$. Indeed this holds on the first segment by the endpoint values and the width. On the whole second segment the lower bound is
$$
 B\cos(.465)-a\sin(.465)-.001>1.915>1+W ,
$$
and on the disk $B\cos(.465)-s>1.93$. Thus the elbow turns into the plane on both sides and all the disk centres have limiting-plane coordinates **exactly**
$$
 b(t)=A-B e^{i(\tau-t)},\qquad Z=Z_*,
 \quad 2/\kappa\le Z_*<.581 .
$$
The local material displacement $\zeta$ on any disk maps to $-e^{-it}\overline{\zeta}$ in that arm's horizontal frame. The three platforms remain mutually parallel. Their initial angular offset and the time of closest approach differ from R1729.

For completeness the signed normal checks on these additions are as follows. Their developed radii are below $2.231$ and $|Y|<1.24$, using the endpoints on the first segment and the computed transverse limits elsewhere. Up to the end of the turn, $X_\sigma>.998$ for all signed offsets $|\sigma|\le.285$ by the integrated curvature estimate of R1725. On the planar part,
$$
 \xi+|Y|/\sqrt3\le2(2.231)/\sqrt3<A .
$$
Thus all offsets at the windows satisfy $|Y|<\sqrt3 X_\sigma$ in their own frames. The disjoint open sectors, the monotone one-window comparison and the lower-plane separation in R1725 prove global injectivity, with regularity from $.285\kappa<1$. Initially the first segment up to the plane has $|Y|<.27$ and $X<1.17$, by its slope and the axial formula. On the plane the horizontal norm is convex along each segment. The elbow and centre have norms below $1.08$ and entry to the plane has norm below $1.05$. With the indicated widths the additions are still within the old horizontal bound $1.330$. Together with the height bound $.581$ this proves the asserted initial diameter. The R1717 cut-centre triple remains available for the terminal diameter, so the image discrepancy exceeds $.12$ by the diameter inequality. All claims with strict margins persist for small fixed graph changes of the core. The coordinate formulas give the one exact metric and strong spatial $C^2$ continuity.

## A material witness including the layer heights

Use one mark at $(x,y)=(1.74,.288)$ in each initial development and the three upper disk centres. Give the six labels equal weights. Write $a_i,b_i$ for the corresponding two horizontal complex coordinates in the first arm, at $i=0,1$ meaning $t=0,.78$. Let $z_i$ be the height of the first mark. By the same covariance calculation as in R1725, now retaining the two heights, the mean squared discrepancy for any registration is at least
$$
 (|a_0|^2+|a_1|^2+|b_0|^2+|b_1|^2)/2
       -|a_1\overline a_0+b_1\overline b_0|
       +(z_0-z_1)^2/4.
$$
Indeed after centring the six marks together the coincident centroid axes give a block diagonal covariance with a planar similarity block and a scalar vertical block. Each of $z_0,z_1$ is below $Z_*$. The vertical singular value is $(Z_*-z_0)(Z_*-z_1)/4$, and subtracting twice it from the sum of the two vertical variances gives the final term. The singular-value inequality permits both proper and improper orthogonal maps.

Direct bounds are
$$
\begin{array}{lll}
1.161<\Re a_0<1.163,&\Im a_0=.288,& .530<z_0<.532,\\
1.033<\Re a_1<1.035,&1.427<\Im a_1<1.430,&0<z_1<.0022,\\
.818<\Re b_0<.821,&-.683<\Im b_0<-.680,\\
.943<\Re b_1<.947,&.985<\Im b_1<.989 .
\end{array}
$$
For the first two lines use the cylinder evaluation for $Q$ in R1741 before the rotation to the preceding arm. The last two lines follow from $b(t)$ above. The first term in the residual exceeds $3.75$, and the complex expression in the absolute value has real part in $(0,1.73)$ and imaginary part in $(0,2.83)$. Hence the displayed lower bound exceeds $.49$, proving the material claim. The estimates also hold in sufficiently close true polar members, in which case the planes may be slightly tilted. Exact horizontal registration for any further construction uses the fixed $p=1$ input.

## Remaining contacts

The least distance between the boundaries of any two upper disks is $\sqrt3(A-B)-2s>1.17$, which is above $4(.285)$. At the initial phase, the inner ball centres of radius $.285$ at the new disks have horizontal norm below $1.10$. For the two samples used in the diameter test of R1737, the previous lower bound on the support in the direction opposite the preceding arm therefore changes. The corresponding bounds from that earlier choice of $B,\tau$ cannot be applied without recomputing the contacts. The numerical checks in the linked note are only necessary tests. They neither verify the reach of an eventual larger surface nor provide a bridge back to a compact surface.
