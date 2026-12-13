# The amplitude cost of a radial opening on a torus with two waist circles

**Proved.** In the [validated two-order motion](R940-first-and-second-order-marked-and-unmarked-motion-on-the-shot-torus-and-the-next-angular-mean-condition.md) the actual reach and embedding conditions force $\epsilon<.001$ for $\epsilon\ge0$. The resulting aligned motion stays below $.004D_0$. The decisive constraint already acts at the first time. In a replacement mechanism maintaining the two planar mirror waists, a radial mark-pair opening of $.3D_0$ requires an outer perimeter at least $1.2\sqrt5 D_0$ at the witnessing time. These facts motivate changing the initial shape, the type of witness, or both.

## Nonlinear prices on the actual fields

Use the [same interval Taylor verifier](../scripts/r940_certify_the_second_and_fourth_angular_shots_of_the_nonconvex_torus_by_interval_taylor_transport.js) with its additional full-step checks. In the [notation of the shooting proof](R940-a-validated-second-and-fourth-angular-return-on-one-thick-nonconvex-torus.md), the outer and inner values of $P$ **after** the homogeneous correction lie respectively in $(33,34)$ and $(-1,0)$. The actual common $T_*$ lies in $(-.141,-.140)$. The 142 and 150 Picard boxes on the whole root cube bound $|B|,|Y|,|P|,|T|,|H|,|I|$ before homogeneous correction by $17,5,180,59,1235,408$ in that order. The same bounds apply on the starting series interval by the displayed norm estimates of the proof. Consequently $|A|\le17$, the corrected $|P|<355$, $|T|<117$, and $|Q|<130$ by $r>1.187$ and $4Q=M/(4r)-P$. Thus $\|U\|_\infty<18,\ \|W_2\|_\infty<500$ from the actual orthogonal components. The first bound uses $A^2\cos^2(2u)+(A^2/4)\sin^2(2u)\le A^2$.

At the outer and inner waist write subscripts $o,i$ on the coefficients. The whole root cube gives
$$
 4.327<r_o<4.329,\qquad 2.381<r_o-r_i<2.382,\quad
 15<A_o<16,\quad 0<A_i<1 .
$$
Each full first image is centrally symmetric. At any fixed meridian parameter, the mean squared distance from zero over $u$ is at least the base $r^2+z^2$ by angular orthogonality. For $x=11/16$ on the outer side the base value exceeds $5.925^2$ by direct substitution even with $c_+=-.283886$, so $D_0>11.85$ for every $\epsilon$.

On the outer waist at $u=\pi/2$, the first physical $y$ coordinate is $r_o-\epsilon A_o+\epsilon^2P_o>0$ by the negative discriminant. At $u=\pi/4$ its value is $(r_o-\epsilon^2P_o-\epsilon A_o/2)/\sqrt2$. This must be positive too. A zero anywhere between those angles would identify distinct mirror partners at $u$ and $-u$. The bounds imply $\epsilon<.28$. The outer and inner points at $u=\pi/2$ are separated by
$$
 d=(r_o-r_i)-\epsilon(A_o-A_i)+\epsilon^2(P_o-P_i).
$$
The expression is positive, again by negative discriminant. Their joining line is normal at both ends by the two reflection planes and immersion. Hence $d\ge2\operatorname{reach}$, since shorter half-length would allow a point on the normal tube of the first foot at which the second foot is equally close. In particular $d\ge D_0/5>2.37$. But
$$
 d<2.382-14\epsilon+35\epsilon^2 .
$$
On $[.001,.28]$ this convex upper bound is below $2.37$ at both ends. This proves the asserted small interval. For all times, already in the displayed frames of the motion, the uniform displacement is at most
$$
 (2\epsilon+\epsilon^2)18+1000\epsilon^2 < .038<.004D_0.
$$
These estimates concern the explicit truncation at all tested amplitudes. Higher-order terms changing the physical shapes must be priced separately.

## A length requirement independent of this ansatz

Suppose in each of two embedded images the horizontal reflection plane cuts the torus in two nested closed waists, with additional coordinate mirrors. Assume the four outer axis marks and four inner ones lie at opposite equal radii along the two axes, in cyclic order on each waist, with normal along the relevant axis. These assumptions suffice without convexity. Put $r=.1D_0$. The inner radii are at least $r$ from the opposite normal pairs, and each corresponding outer radius is larger by at least $2r$. The initial outer radii are also at most $D_0/2$. Thus a change in a marked opposite half-chord by $.3D_0$ must be growth. At the witnessing phase one outer radius is at least $.6D_0$, while the transverse outer radius is at least $.3D_0$. Adding the four chords gives
$$
 L_{\rm outer}\ \ge 4\sqrt{(.6D_0)^2+(.3D_0)^2}=1.2\sqrt5\,D_0.
$$
When the entire outer waist is a common material curve and the metric tolerance is $\eta<1$, the initial length must meet the same bound multiplied by $\sqrt{(1-\eta)/(1+\eta)}$. The bare generating torus of the two shots has $L_{\rm outer}/D_0<2\pi(4.329)/11.85<2.296$. A longer waist, or a different way to obtain the material discrepancy, is essential in that geometry. This length test concerns the indicated pair witness and gives no general upper bound on the minimax discrepancy of a torus.
