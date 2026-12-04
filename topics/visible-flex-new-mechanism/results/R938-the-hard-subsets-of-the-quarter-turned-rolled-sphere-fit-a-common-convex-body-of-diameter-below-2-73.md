# A convex containing body of diameter below 2.73 for the quarter-turned rolled sphere

**分类**　已证几何输入改进。下列自由环保留原两整极盘、两镜全二迹和同一固定参考，给出一个直径小于 $2.73$ 的完整嵌入。其余角的等距条件和半径 $0.273$ 的全法管仍待满足。

Use the [quarter-turned construction](R938-a-quarter-turned-rolled-sphere-has-one-closed-bridge-position-and-an-explicit-common-clock-on-both-whole-mirrors.md), in the same units. The hard set consists of the two full unit polar disks, both positive mirror meridians, and their horizontal sign reflections. Write $a=|r\cos u|$ for the upper rolling coordinate, $b$ for the absolute lower rolling coordinate. The disk proof implies, throughout $0\le a\le1$,
\[
  0\le c(a)\le\min(a,.468),\qquad
  d(a)\ge .714(a-.008)_+^2 .
\]
Indeed outside the short transition $d(a)\ge R(1-\cos((a-.006)/R))$. The function $(1-\cos x)/x^2$ decreases on $[0,497/230]$ by $\tan(x/2)\ge x/2$. At the terminal angle $R(1-\cos(497/230))>.714$. Compare $(a-.006)/.994\ge(a-.008)_+$ and insert the nonnegative transition offset. The circular-center formula gives $c\le .008+.46=.468$.

A pair in one disk has chord at most two by its straight material segment. For a pair in opposite disks put $q=a+b$. Its squared chord is at most
\[
  2+2\min(q,1)+[2.07-.357(q-.016)_+^2]^2.
\]
For the horizontal part use $a\sqrt{1-b^2}+b\sqrt{1-a^2}\le1$, the sine addition formula, and also its bound by $a+b$. The upper bound for the vertical separation uses convexity of the squared positive part and is nonnegative. On successive intervals with endpoints $0,.50,.65,.75,.85,.95,1,2$, maximize the first summand at the right end and the square at the left end. Every resulting rational upper bound is below $7.29$, so all disk-to-disk chords are below $2.70$.

Before the short smooth ramps, one positive $x$ meridian lies in the planar convex hull of the three disks centered at $F,C,D$ from the axis construction, with radii $.32,.352,.32$. The first and last moving pieces are circular; the central turn is within $.032$ of its comparison circle; each straight piece joins two included endpoints. We may use
\[
 0<F_x<.66,\quad |F_z|<.15,\qquad .55<C_x<.95,
 \quad -.55<C_z<-.48,\qquad D=(1,-.715).
\]
For the upper bound on $C_z$ use $F_z<.15$, $\sin j> .994$ and $-m\cos j<0$. On the same axis plane all sign reflections have center distances bounded by $\sqrt{(x_i+x_j)^2+(z_i-z_j)^2}$. For a pair on orthogonal mirror planes the swap gives the bound $\sqrt{x_i^2+x_j^2+(z_i+z_j)^2}$. Adding both disk radii in either formula gives less than $2.67$ in all six unordered cases. The largest orthogonal upper bound comes from two $D$ centers, $\sqrt{2+1.43^2}+.64<2.66$.

It remains to compare a polar point to each of those disks. For upper donor to $D$, the squared center distance for $0\le a\le .5$ is at most $2+2a+[1.75-.714(a-.008)_+^2]^2$. Bound the first part at the right end and the square at the left end on the subdivision $0,.24,.35,.45,.50$ to get less than $5.68$. For $a\ge .5$, use $1.468^2+.75+[1.75-.714(.492)^2]^2<5.41$. Both imply distance to the entire comparison disk below $2.71$. For upper donor to $C$, use $\sqrt{(.95+.468)^2+1+1.585^2}+.352<2.71$. The lower donor lies in $|x|\le1, |y|\le .468, -1.035\le z<-.317$. Thus for $D$ its distance is at most $\sqrt{2^2+.468^2+.399^2}+.32$ and for $C$ at most $\sqrt{1.95^2+.468^2+.56^2}+.352$, both below $2.42$. The two donors against $F$ are covered by $\sqrt{1.66^2+1+1.185^2}+.32<2.60$. Reflection and the quarter-turn swap give every other pair. Distance to a convex combination of such points is bounded by the maximum distance to its constituents.

Round the actual meridians as in the two-displacement implicit function construction, choosing uniform position changes below $.001$. The hard set $P$ then has $\operatorname{diam}P<2.715$. It can include sufficiently short genuine two-dimensional donor extensions inside the free ring with the same strict bound, by compactness and continuity. This choice is existential in the rounding widths. A finite realization with prescribed wider ramps must certify its own hard points. The convex hull $K=\operatorname{conv}P$ has the same diameter, by taking two convex combinations and distributing their product weights.

For an explicit smooth enclosure choose a finite $10^{-4}$-net $\mathcal N$ of unit sphere normals, closed under the sign reflections and swap and containing the six coordinate normals. Put $h_j=\max_{x\in P}v_j\cdot x$, $n=|\mathcal N|$ and choose $b>10^4\log n$. The convex sublevel
\[
 K'=\{x:\ b^{-1}\log\sum_j\exp(b(v_j\cdot x-h_j))\le .002\}
\]
contains $K+.001B$ in its interior. It is contained in $K+.003B$: the coordinate inequalities give $|x|\le\sqrt3(1.556+.002)<2.70$, and a $10^{-4}$ perturbation of a separating unit normal costs less than $(2.70+1.556)10^{-4}$. Nearest-point separation for a convex body then gives distance below $.00243$. The boundary is smooth and strictly convex because the Hessian is a positive multiple of the covariance of a family containing $\pm e_i$ with all weights positive. The level lies above the minimum. This prescription uses only support maxima of the known hard disks and mirror curves; angular convolution of support functions gives another smooth enclosure.

The hard subset has an axis-centered point in its convex hull at every height between the two poles, using horizontal sign symmetry. The small containing ball around each such point gives horizontal radial exit $E(z,\phi)>0$ smooth over the whole required height range: the support normal at the exit has strictly positive radial component since the axis is strictly interior at that height. Use the same normalized height, material-angle map, and hard collars as in the original proof. Replace each denominator $\sqrt{1.555^2-z^2}$ for the horizontal radius by this $E(z,\phi)$. The two axis ratios $A_i/E(Z_i,\phi_i)$ and the two genuine donor ratios are positive and strictly below one. Their convex interpolations have the same property, including in the cutoffs. Multiplication by $E(z,\phi)$ gives a new radial position inside $K'$. After the small angular second-jet correction the image is still in its interior by compactness. All hard mirror jets, genuine donor collars, the one fixed $p(s)$, immersion and global embedding survive exactly as in that proof. Thus $D<2.715+.006<2.73$. The four registered material points still yield $\delta_{\rm mat}>.938$. The change reduces a sufficient target tube radius to $.273$. The all-angle Gram and the claimed tube radius must both be earned on this new interpolation.
