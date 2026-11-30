# R940B. Equal-length meridians on a bent sleeve with parallel end planes

This construction uses the fixed metric of the tilted blind-cap problem. It changes the spatial spine and releases the two curved shoulders. Write $m=\sqrt{E_g}$, $u(t)=\int_0^t m$, $W=u(L)$, where $6.5\le W<7.09$, and retain $a=2.37$, $b=1.18$, $r=1.19$ and $h=.05$.

## A frozen error in the original finite family

At phase zero take the upper convex cap at azimuth zero and the unique meridional point with $hP^5=(b-R_c)w^5$. Its outer normal is $(1,0,1)/\sqrt2$. The offset surface has the same tangent direction as the core there. Its height $h w+r/\sqrt2>.84$ and its horizontal coordinate $R_c+(b-R_c)P+r/\sqrt2>2$ put it beyond the $.8$ rim field and inside the constant full-amplitude region of the upper cylindrical fold. All original 98 controls restrict here to the original upper cap and the identity registration. The original unit meridian is $(-1,0,1)/\sqrt2$. In these coordinates the implemented fold takes $(x,y,z)$ to $(C(x),y,z+B(x))$, with $C'^2+B'^2=1$, $B'=-\sin(10^{-5})$ (the decimal here denotes the binary input of the original fold). Its unit meridional squared length exceeds one by $\sin(10^{-5})>9.99\,10^{-6}$. This obstruction applies to that restricted family. The stationary marked disk ends at radius $1.13$ and does not require this fold of a curved shoulder. The present seed has both optional folds set to zero. It retains the original common material on both shoulders, flat wings and true stationary disk.

The circular-profile continuation of R927 assumes true circular second-form data on the whole starting latitude. An edge field nonzero at the cylinder entrance can change that entrance and its second form. On the other hand the old 98 family had an unchanged open region farther up the elliptic shoulder. For the new space the shoulder modes reach every strictly curved latitude, including the upper open planar annulus outside the compulsory disk. They do not impose the circular second fundamental form there. This geometric freedom alone is no existence argument.

## A positive exact change of meridian

Use true spine arclength $\sigma\in[0,W]$, $k=39/200$, $d=1/200$ and the same increasing transition $F$ used to define the original spine. Put
$$
 \theta(\sigma)=kW(1-d)F(2\min(\sigma,W-\sigma)/W)/2 .
$$
It vanishes at both ends. Its absolute derivative is bounded by $k$ and $\theta<.692$. Integrate $C'=(\sin\theta,0,-\cos\theta)$ and use the radius-$a$ normal tube $X=C+a(e_1\cos p+e_2\sin p)$. Both terminal cap planes are horizontal. Their centers have positive horizontal separation. The original circular meridians now all have length $W$, since their speed is $1-a\theta'(\sigma)\cos p>0$ and $\theta(W)=\theta(0)$. Define the registered latitude by the unique solution
$$
 \sigma-a\theta(\sigma)\cos p=u(t).
$$
It has derivative denominator at least $1-ak>.53$, is periodic in $p$ and fixes both rims. Its first and second jets at the two rims agree with physical arclength, since $m=1,m'=0$ there, and $\theta,\theta',\theta''=0$ there. In the common prescribed labels all three central metric components of the new seed are exactly
$$
 E=m^2,\qquad F=-ma\theta\sin p,\qquad G=a^2(1+\theta^2\sin^2p).
$$
Indeed $X_\sigma=(1-a\theta'\cos p)C'$ and $X_p=a e_p$ at fixed spine arclength. The radial entry is exact over the full central material. The displayed off-diagonal term is generally nonzero. It remains part of every fit to the original fixed $g$.

## The reach and the diameter

The supporting-ball proof of R940B applies to the new spine with the following bounds. The extended arclength is at most $W+2h<7.19$, so $k(W+2h)<\pi/2$ and $b+2r<1/k$. At either horizontal cap the transverse displacement has one sign, and $\sin\theta\le kl$ follows by differentiating along the spine in the inward direction, since $|\theta'|\le k$. Monotonicity of the inclination is unnecessary. Thus the same transverse displacement bound in terms of the projected axial distance $l$ holds. Since $\cos(.692)>.769$,
$$
 2(1-bk)^2\cos(.692)/(k(1+\cos(.692)))>2r.
$$
The opposite cap is outside the two-radius ball by $W\cos(.692)-b\sin(.692)>2r$. The unmarked outer parallel therefore has reach at least $r$. The sole stationary relief and three known marks satisfy the original perturbation bounds, yielding reach at least $1.13$ for the marked surface at every phase by the R919 short-chord test.

Let $c$ be the total horizontal drift and $H$ the vertical separation. Then $H^2+c^2\le W^2$ and $0\le c\le kW^2/4$ by $\theta\le k\min(\sigma,W-\sigma)$. Every transverse disk lies between the end planes: use the original inequality $l-b\sin\theta\ge(1-bk)l$ from each end. The horizontal diameter of the core is at most $c+2b$ by the triangle inequality in the horizontal plane. Its vertical range is at most $H+2h$. Hence including the two parallel offsets and the relief,
$$
 D\le 2r+.004+\sqrt{W^2+4hW+4h^2+4bc+4b^2}<10.72.
$$
The fixed upper disk has diameter $2.26>.2D$. The proved all-phase reach exceeds $.1D$.

## Displacement in the stationary frame

Take the unit covector $(12,0,-5)/13$, write $\cos\alpha=12/13$, $\sin\alpha=5/13$, and $v=kW/2$. We have $.63375\le v<.692$. The inclination differs from the piecewise linear tent $k\min(\sigma,W-\sigma)$ by at most $kWd<.007$ (integrate the initial smoothing deficit on each half). In the linear tent the end projection is $2(\cos\alpha-\cos(\alpha+v))/k$. The maximum opposite projection is the larger of $(1-\cos\alpha)/k$ and $2(\cos(\alpha-v)-\cos\alpha)/k$, by integrating $\sin(\alpha-\theta)$ up to its first zero and to the end. The smoothed difference loses at most $2W\cdot .007<.1$. Alternating Taylor bounds give $\cos(\alpha+v)<.52$ and $\cos(\alpha-v)<.973$ throughout this interval. Consequently the end-minus-opposite-spine margin before smoothing exceeds $3.60$. The original end disk contributes $b\cos\alpha$ and the opposite core contributes at most $b+h$. Equal parallel offsets cancel. After smoothing and the relief the margin exceeds $3.60-.1-b(1-\cos\alpha)-h-.004>3.35>.3D$. The original three distinct upper circles still determine three noncollinear centers. Reflection in their plane cannot take the lower cap to the other image, and the identity is excluded by this support gap. Compactness of bounded rigid motions gives positive rigid-quotient separation.

The theorem certifies the new initial spatial surface and its complete orbit. Shape updates use its central Cartesian fields, independent rim fields, a free distal pose and full upper and lower shoulder deformations. A later physical update requires its own geometric bounds.
