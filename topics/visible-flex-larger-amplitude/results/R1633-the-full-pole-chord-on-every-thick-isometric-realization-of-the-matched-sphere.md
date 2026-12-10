# R1633. The full pole chord on every thick isometric realization of the matched sphere

**Proved.** Let $d_0$ be the distance between the two material poles on the initial [R1594 sphere](R1594-one-thick-matched-sphere-and-the-waist-antipode-obstruction.md), and let $d$ be their distance in any $C^2$ isometric embedding of this same metric with reach at least $.1D_0$. Then
$$
 2.276\le d<9.998,\qquad |d-d_0|<4.51<.4D_0 .
$$
This excludes the entire $4.71$ pole stroke for **all** polar disks and connecting annuli. The estimate includes arbitrary sign changes, isolated or open glancing sets on either cone, and arbitrary spatial poses at the two poles. It requires neither time regularity nor a symmetry of the realization. In particular none of the growing windows of [R1629](R1629-two-curvature-constraints-at-an-open-glancing-sector-of-the-matched-sphere.md) can deliver that stroke on this closed metric. The minimum registration error for the two labeled poles alone is exactly $|d-d_0|/2$ by aligning the midpoints and directions. More material labels can give a larger registration error.

## An angular flux on all the latitudes

Use proper distance $s$ from either pole to the waist and the original metric $ds^2+r^2dq^2$. Write $p=r_s$, $K=-p_s/r$, $U=X_s$, $T=X_q/r$, $N=U\times T$, and $(l,m,n)$ for the second form in this orthonormal frame. Use a fixed unit vector $e$ pointing from the given pole to the other. Let
$$
 u=U\cdot e,\quad b=T\cdot e,\quad w=N\cdot e,\quad
 W=\langle u\rangle,\quad J=r\langle w(nu-mb)\rangle ,
$$
with uniform angular means. The sum of $\int W\,ds$ on both halves equals $d$ because the waist is shared and the two vectors $e$ are opposite. Put $C=.879>10/11.386$. The reach condition and R1594 give $\|II\|_{\rm op}\le C$.

On the unit normal sphere the one-form $\omega=w e\cdot(N\times dN)$ satisfies $d\omega=(3w^2-1)dA$, by using $e$ as polar axis. Its pullback on a latitude is $rw(nu-mb)dq$. Consequently
$$
 J(s)=\int_0^s rK\langle3w^2-1\rangle\,ds.
 \tag{1}
$$
Stokes on any positive-radius annulus holds for this $C^1$ Gauss map by smooth approximation in $C^1$, using radial projection back to the unit sphere. The inner boundary term goes to zero at the pole by bounded curvature. The angular equation $T_q=-pU+rnN$ gives $pW=r\langle nw\rangle$. Pointwise,
$$
 |w|\cdot|n(1-u)+mb|\le C|w|\sqrt{2(1-u)-w^2}\le C(1-u).
$$
Subtracting (1) from the angular equation therefore gives the finite bound
$$
 W\le\frac{Cr+J}{Cr+p} .\tag{2}
$$
No division by a component of the shape tensor has occurred.

## Through the two cones and the intervening drop

Use $a=1.25$, $b_1=2.9561$, $b_2=3.4561$ and the actual turn entrance $r_T\in(4.364,4.367)$. Denote the two constant slopes $dr/ds$ by $p_1\in(.95835,.95836)$ and $p_2\in(.98647,.98648)$. The first radius with $p=p_1$ is $r_*=1/2.0134$. Until that radius $K\ge0$, and from there to $a$ we have $p\le p_1$, by the [actual slope interpolation](R1588-two-slope-drops-match-physical-modes-two-and-three-on-a-mirrored-sphere.md). Since $|w_s|\le C\sqrt{1-w^2}$, the derivative of $3w^2-1$ has magnitude at most $3C$. Integrate (1) by parts on the latter interval using $p-p_1$, zero at both ends. Then
$$
 J(a)\le 2(1-p_1)+3C\int_0^a(p_1/p-1)_+\,dr
 <2(.04165)+3C(.02542)<.152 .
$$
Here and below the argument $a$ designates the corresponding material latitude. The finite sums below verify the integral. On the first cone $J$ remains constant. The intervening drop has $K\le0$ so its total possible increase is at most $p_2-p_1<.02813$. Hence $J<.181$ on the whole remaining graph up to the turn.

In (2) use successively the upper bounds $A=.152,.181,.181$ on $J$ and lower bounds $P=.958,.958,.986$ on $p$. For the three radial intervals $[a,b_1],[b_1,b_2],[b_2,4.367]$ the respective upper bounds for $\int W\,ds$ are
$$
 \frac{h-l}{P}-\frac{P-A}{PC}\log\frac{Ch+P}{Cl+P}
 <1.257,\quad .415,\quad .756 ,
$$
in the same order, with $l,h$ the given endpoints. This integrates the positive majorant $(Cr+A)/(Cr+P)$ against $dr/P$. For direct rational verification use the first six positive terms of $2\operatorname{arctanh}((x-1)/(x+1))$ for a lower bound on $\log x$.

## From the true pole to the first cone

The two frame equations give $W'+pW/r=\langle(l+n)w\rangle$. The eigenvalue bound implies $|l+n|\le C+K/C$ by expanding $(C\pm k_1)(C\pm k_2)\ge0$ for the two principal curvatures. Also $\langle|w|\rangle\le\sqrt{1-W^2}$. Wherever $0<W<1$, $\eta=\arcsin W$ satisfies
$$
 (r\eta)'\le r(C+K/C)+p(\eta-\tan\eta)\le r(C+K/C).
$$
The initial mean speed vanishes at the pole, and the same integrated upper estimate holds on each positive component from its left endpoint. Thus
$$
 W\le\sin V(r),\qquad
 V(r)=\frac{C\int_0^r x\,dx/p(x)+(1-p(r))/C}{r}
$$
up to $a$. Indeed $0\le V<.627$ there, excluding a first contact with $W=1$. The bound $\int_0^a\sin V\,dr/p<.475$ follows from the sums below. This portion uses the actual complete polar metric, without prescribing either its boundary values or its inclination.

## The two terminal turns must cover the missing normal directions

Let $f(x)=1-\sqrt{1-x^2}$ for $0\le x\le1$. Then $1-u\ge f(|w|)$. On either true turn $0\le rK\le .674$ by R1588. Outside those two turns the total positive Gaussian curvature is less than $.1(4\pi)$. Indeed on each half the first parabolic segment and its transition have just one maximum of $\nu=\sqrt{1-p^2}$, at which $p>.90$, and there is no other positive curvature before the turn. To see uniqueness, on the first drop write $\nu=c+(v-c)(1-h)$ with $v=.6r/\sqrt{1+(.6r)^2}$, $c=\sqrt{1-p_1^2}$ and $h=h(2r-1.5)$ the normalized ramp. Up to ramp argument $.91$ its composition is convex and nondecreasing, so $\nu$ is strictly concave there. On the last ramp piece $1-h(x)\le(1-x)h'(x)$ by decreasing speed, and $.09\,v'(r)<2(v(r)-c)$ there. Hence the radial derivative of $\nu$ is negative in this last open piece. The lower bound on $p$ is also included below.

Take the same unoriented axis on both halves and use $g=\min(f(|w|),f(.90))$. For the entire closed surface the signed integral of $gK$ is exactly its integral over the unit sphere by degree one of the oriented Gauss map (or by Gauss–Bonnet and the degree formula). The sign choices at the two poles do not affect $g$. Discarding the nonpositive contributions outside the turns, then bounding the positive ones by $.1(4\pi)f(.90)$, gives
$$
 \frac1{4\pi}\int_{\rm turns}f(|w|)K\,dA
 \ \ge \int_0^{.90} f(x)\,dx
 =.90-\frac{.90\sqrt{.19}+\arcsin(.90)}{2}>.1439 .
$$
For instance $\arcsin(.90)<1.11978$ follows from the degree-eleven lower sine polynomial. Consequently the mean over the two turns of $\int(1-W)\,ds$ exceeds $.1439/.674>.213$. This estimate uses the joined surface, independently of the common waist's shape. Its two turn lengths are each $2.308392<2.309$. Adding the bounds yields
$$
 d/2 < .475+1.257+.415+.756+2.309-.213=4.999 .
$$

## Elementary finite bounds for this same meridian

Here are full sum specifications for the small constants. All input decimals are exact. Use $M=2000$, $D=a/M$, and set $h(x)=0$ for $x\le0$. Its first piece on $[0,.09]$ is $.09 y^4(2.5-3y+y^2)/.91$ at $y=x/.09$, its middle is $(x-.045)/.91$ and its last is $1-h(1-x)$. For each bin $l=iD$, $h_1=l+D$ use $d(x)=h(2x-1.5)$ and
$$
 \nu_-=(1-d(h_1))v(l)+d(h_1)c,\qquad
 \nu_+=(1-d(l))v(h_1)+d(l)c .
$$
These bounds follow from the monotonic inputs and $v\ge c$ wherever the ramp varies. Put $L_i=\sqrt{1-\nu_+^2}$, $P_i=\sqrt{1-\nu_-^2}$. With $B_i=\sum_{j=0}^i ((j+1)^2-j^2)D^2/(2L_j)$ let $Y_i=(C B_i+(1-L_i)/C)/l$ for $i>0$, and $Y_0=.7D$ by $1-p\le .18r^2$ and $p>.9$ there. The sums give
$$
 \min L_i>.9047,\quad\max Y_i<.627,\quad
 D\sum_i(.95836/L_i-1)_+<.02542,\quad
 D\sum_i(Y_i-Y_i^3/6+Y_i^5/120)/L_i<.475 .
$$
The sine polynomial is an upper bound on that range. For the lower reference rise use $z_i=c+(c_2-c)h((i+1)/M)$ with $c_2=.1661/\sqrt{1+.1661^2}$, and $t_i=.164+(3.14159/2-.164)h(i/M)$. The second slope exceeds $.1661$ and its angle exceeds $.164$. The prescribed rise therefore satisfies
$$
 \begin{aligned}
 d_0/2 &\ge D\sum_i \nu_-/P_i+1.7061(.29799)+
 \frac{.5}{M}\sum_i\frac{z_i}{\sqrt{1-z_i^2}}+
 (4.364-b_2)(.1661)\\
 &\quad+\frac{2.308392}{M}\sum_i(t_i-t_i^3/6+t_i^5/120-t_i^7/5040)\\
 &>1.1503+1.5939>2.744 .
 \end{aligned}
$$
Each sum is over $i=0,\ldots,M-1$. The bounds can be checked with rational arithmetic by enclosing each positive square root between consecutive multiples of $10^{-12}$ via integer square root, always using the appropriate endpoint in the remaining operations. The lower polynomial in the turn sum uses angles below $\pi/2$. All inputs of the estimates enclose the complete R1594 root box.

## Shortening the chord

Take $\tau=1.138<.1D_0$. Among pairs of intrinsic distance at least $\pi\tau$, a minimum Euclidean chord exists. At distance exactly $\pi\tau$ a unit-speed minimizing geodesic has ambient curvature at most $1/\tau$, so its squared chord is at least the double integral of $\cos((s-t)/\tau)$ over that length, namely $4\tau^2$. At an interior minimizing pair the chord is normal at both ends, so a length below $2\tau$ would violate injectivity of the signed normal tube. This applies to the poles since their intrinsic distance is twice the whole meridian half-length. Thus $d\ge2.276$. For the reference we have $p>.9047$ on the first drop so its slope is below $.48$. On the first half of the turn $\theta\le(\pi/2+.169)/2$, hence $\sin\theta<.766$. Thus
$$
 d_0/2<.16875+.5(.48)+.30(3.4561-1.25)+.169(4.367-3.4561)+2.309(.883)<3.264 .
$$
The shortening is consequently less than $2(3.264)-2.276<4.51$. The lengthening is less than $2(4.999-2.744)=4.51$, as claimed.

This restriction concerns the exact fixed metric. It does not bound the registration residual of several marks moving in different directions, and it does not assert a corresponding curvature theorem for a fixed small pointwise metric error.
