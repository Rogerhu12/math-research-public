# An earlier lower-disk hinge on the same scale-four reference

Keep the complete initial [marked sphere and its fixed metric](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md). Write the initial lower surface as $(x_0(u),v,-1-j_0(u)+h(u,v))$. It is exactly planar for $u\le-.1$ off the three marks. The following motion changes the two physical hard ends, retains the original reference pointwise at time zero, and allows both registered terminal meridians to attain their prescribed lengths with curvature below $1/.27$. Each meridian is constructed separately. A common two-dimensional shoulder with controlled curvature and mixed metric remains to be found.

## A moving hinge entirely inside the initial plane

Set $A=-.40$, $r=.32$, $e=1/256$, $b=.78$, $B=A+rb+e<-.146<-.1$. Let $S(y)=10y^3-15y^4+6y^5$ on $[0,1]$, extended by 0 and 1. Define $\alpha(A)=0$ and
$$
\alpha'(u)=r^{-1}\{S((u-A)/e)-S((u-B+e)/e)\}.
$$
Then $0\le\alpha'\le 1/r$, and $\alpha=b$ on $u\ge B$. In the moving strip write $C_t=A+\int_A^u\cos(t\alpha)$ and $J_t=\int_A^u\sin(t\alpha)$. For $u\le A$ keep the entire initial position. For $A<u<B$ use $(C_t,v,-1-J_t)$. Beyond $B$ apply the *same* rigid rotation $R_y(bt)$ to the whole original mild bend, about the line $(B,v,-1)$, and translate that line to $(C_t(B),v,-1-J_t(B))$. The sign convention is $R_y(\beta)e_z=(\sin\beta,0,\cos\beta)$. The two new junctions lie strictly in the initial plane. Positions, tangent vectors, and all material derivatives of order two agree across both. In the strip the two generating vectors are orthonormal. On its complement the old metric is preserved by rigid motion. This remains true when the retained $x_0,j_0$ come from the actual initial polynomial and its speed differs from one in the old mild bend.

A finite implementation can integrate the *differences* $(\cos(t\alpha)-1,\sin(t\alpha))$ on the new strip with a common piecewise quintic velocity interpolant. All its coefficients vanish at $t=0$. With the first component added to $u$, the primitive then equals the original point and both of its material jets there. The rigidly transferred portion uses the original stored $x_0,j_0$ and both of their true derivatives. This construction avoids any change of initial metric caused by independently fitting the old generator. For $t>0$ the finite polynomial speed can be checked independently of the unit-speed analytic construction.

The open region $u<A$ of the lower disk is fixed, contains all three marks, and contains the material points $(-.5,\pm.8)$ with spatial separation $1.6$. Thus it supplies a held region wider than $.2D_0$. This description specifies a smaller held region than the earlier bend. Retain upper material coordinates and apply to the entire upper disk the rigid motion $R_y(.65t)$ followed by $(.10t,0,-.36t)$.

## A support estimate for the entire pair of hard disks

Let $\beta=.65t$, $v_t=(\sin\beta,0,\cos\beta)$, and take the lower upward unit normal. First replace the downstream mild part by its initial straight extension, rotated through $bt$. The lower meridian now has nondecreasing angle $t\alpha$. The projection on $v_t$ has derivative $\sin(\beta-t\alpha)$. Its maximum occurs at angle $\beta$, with the same conclusion at $t=0$ by continuity. For either normal offset of radius $r_*=.28$ the derivative gains the positive factor $1\pm r_* t\alpha'$. Both supports are attained in that same direction and differ from the position support by precisely $\pm r_*$. Clipping the disk to its true radius can only decrease these upper bounds. The excess measure $du-r\,d\alpha$ on the whole strip is nonnegative of mass $e$. Thus the position support is at most
$$
-\cos\beta+A\sin\beta+(r/t)(1-\cos\beta)+e\sin\beta .
$$
Restoring the real old mild generator displaces each downstream point from the rotated straight continuation by less than $.0045$: the terminal angle of that initial bend is below $.0031$, its horizontal error below $.00002$, and its vertical error below $.00441$ throughout the disk. These bounds also follow from the [original primitive comparisons](R938-motion-forced-on-the-upper-hard-cap-of-the-scale-four-reference.md). Its upward normal changes by less than $.0033$ in the analytic model; the same downstream calculation for a binary reference uses its own velocity controls. Position and either offset support increase by less than $.0055$, covering the mark perturbations as well.

The upper projected height is at least $v_t\cdot(.10t,0,-.36t)-.064$ and its normals make angle less than $.253$ with $v_t$ in the upward orientation. Before the $.0055$ correction the gap satisfies
$$
(1-.36t)\cos\beta+(.10t+.4-e)\sin\beta-.064
-(.32/t)(1-\cos\beta)
> .9359-.1901t-.152t^2>.593.
$$
Use $\cos\beta\ge1-.212t^2$, $\sin\beta\ge .60t$ and $1-\cos\beta\le .65^2t^2/2$. Consequently each position pair is farther apart than $.587$, enough for either sign of a radius-$.28$ ball in both source orders. For the two opposed-center comparisons with the true boundary orientations (outward on the upper disk, downward on the lower one), both center pairs use offsets of the same upward sign. The worse loss is $.28(1-\cos .253)<.01$ in addition to the correction already included. Their centers are more than $.577>2(.28)$ apart throughout time. The free shoulder and contacts between its points and either disk are outside this estimate.

## Two complete registered meridians at terminal time

Write $U_\pm=(.10,0,-.36)+R_y(.65)(\pm(E-E^3/48),0,E^2/4)$ for $E=.505$. The lower negative point is $B_-=(-1,0,-1)$. At the positive point, with $v=0$, the displacement from $(C_1(B),0,-1-J_1(B))$ is $R_y(.78)(x_0(1)-B,0,-j_0(1))$. The excess-measure calculation gives
$$
A+r\sin b\le C_1(B)\le A+r\sin b+e,\quad
r(1-\cos b)\le J_1(B)\le r(1-\cos b)+e.
$$
In particular $.632<(B_+)_x<.650$ and $-1.911<(B_+)_z<-1.891$, and initially every point of the complete reference has $z>-1.00441$. The positive tip alone therefore has distance greater than $.886$ from the whole initial sphere. The original bound $D_0<2.8$ suffices to make this greater than $.3D_0$. This witness uses the prescribed registration with the held region.

Use planar heading from $+x$ toward $+z$, and $n_a=(-\sin a,\cos a)$. For the positive meridian the two headings from lower to upper are $a_+=-.78-\Theta_0$ and $b_+=\pi+2\arctan(E/4)-.65$; $\Theta_0$ is the mild terminal angle, below $.0031$. For the negative meridian they are $a_-=\pi$, $b_-=-2\arctan(E/4)-.65$. Set $\epsilon_+=1$, $\epsilon_-=-1$ and let $d=U_\pm-B_\pm$ in $xz$. A turn of radius $s$, a straight segment, and a second turn of that same radius in the same sense have total length
$$
H_\pm(s)=s|b_\pm-a_\pm|+
 |d+\epsilon_\pm s(n_{b_\pm}-n_{a_\pm})|.
$$
The straight direction is the argument of the vector inside the norm and lies strictly between the oriented headings for $.27\le s\le.4$. Indeed for the positive sign its $x$ component is negative and its $z$ component exceeds $.61$, while the absolute $x$ component is below $.56$, placing its angle below $3\pi/4<b_+$. For the negative sign both components are strictly positive on that interval.

Here are margins in the endpoint comparisons. For the positive side $.536<(U_+)_x<.541$, $-.615<(U_+)_z<-.610$, $3.52<b_+-a_+<3.54$, and $n_b-n_a$ lies in $(-1.11,-1.08)\times(-1.65,-1.61)$. Thus
$$
H_+(.27)<.27(3.54)+\sqrt{(.114+.27(1.11))^2+(1.301-.27(1.61))^2}<1.926,
$$
whereas $H_+(.4)>.4(3.52)+1.276-.4(1.65)>1.96$. On the negative side $.73<d_x<.75$, $.98<d_z<1.01$, $4.03<a_--b_-<4.06$, and $n_b-n_a\in(.77,.80)\times(1.60,1.64)$. It follows that $H_-(.27)<.27(4.06)+\sqrt{(.75-.27(.77))^2+(1.01-.27(1.60))^2}<1.90$, while at $.4$ the straight length exceeds $\sqrt{(.73-.4(.80))^2+(.98-.4(1.64))^2}>.52$, giving $H_-(.4)>2.13$. The simple trigonometric brackets here follow, for example, by the alternating sine and cosine series through degree nine with the next term as error after symmetry reduction, and the alternating arctangent series for $E/4$.

The initial positive length lies in $(1.926,1.960)$ by the [positive registered meridian](R938-the-forced-meridian-and-a-large-inclined-upper-cap-at-scale-four.md). The [opposite reference meridian](R938-the-opposite-registered-meridian-restricts-the-upper-cap-translation.md) has length below 1.954 and above 1.90: its four disjoint pieces include the two quarter arcs each of length greater than $.47$ (the analytic length is $.30\pi/2+e$; the Hermite speed perturbation is below $.001$), the upper shoulder with radial span exceeding $.49$, and the intervening vertical side of length greater than $.47$. For either sign $H_\pm'(s)\ge |b_\pm-a_\pm|-2>1.52$. Hence a unique radius in $(.27,.4)$ solves the respective length equation. The end-germ smoothing and three-parameter implicit-function argument in the positive-meridian reference applies to both turn senses: the vector derivative in straight length and angle has determinant equal up to sign to the nonzero straight length, and the remaining derivative is $H_\pm'$. Retain a short actual hard arc at each end, smooth all curvature jumps, and match both lengths and both endpoint displacements. Composing with true cumulative initial arclength gives the radial component of the same fixed metric and the actual two radial end jets. Both constructions have curvature strictly below $1/.27$; the sharper initial enclosure $D_0<2.682$ makes this consistent with the required reach scale. No common angular extension or global rolling-ball bound follows from the two planar constructions.
