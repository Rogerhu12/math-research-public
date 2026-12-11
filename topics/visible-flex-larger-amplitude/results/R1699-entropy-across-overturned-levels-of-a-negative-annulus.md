# R1699. Entropy across overturned levels of a negative annulus

**Proved.** A negative rotational metric with two planar circular ends admits no skew transmission in the class below. The curvature scale can have arbitrarily many oscillations as it rises from zero. The proof uses the signed area under a level, including all its folds, and a cancellation in a change of angular variable. No smoothness above $C^2$ of the actual immersion is needed.

## Statement

Consider an isometric $C^2$ annulus with metric $ds^2+r(s)^2du^2$, $u$ modulo $2\pi$, $r>0$ of class $C^2$, $0\le s\le S$. At the two ends impose circles and the two-jets of their planar extensions, with $p=r_s$ going from $-1$ to $1$. Suppose $P=r r_{ss}>0$ and is locally Lipschitz throughout the open annulus. Use
$$
 Y(s)=\int_0^s P(t)dt,\qquad
 V(s)=\int_0^s r(t)^{-2}dt,\qquad
 \mathcal T(Y)=r^2 P .
$$
Thus $V_Y=1/\mathcal T$. On some initial open collar let

* $\mathcal T$ be bounded above and below by positive multiples of $s^\gamma$ for some $\gamma>1$,
* $Y^{1/2}\mathcal T(Y)$ be nondecreasing, and $\mathcal T(Y)\ge\mathcal T(z)$ whenever $0<z\le Y/4$,
* the meridional and mixed components $l,m$ of the second form in the orthonormal metric frame satisfy $|l|+|m|=O(s^{(\gamma-1)/2})$ uniformly.

Then the whole immersion is rotational. In particular one cannot move the second end by rotating the first and shifting the angular labels as in [R1689](R1689-local-degree-at-a-flat-circular-end-and-the-curvature-cost-of-skew-axes.md). The growth bound on the second form is a hypothesis on the immersion. Its constant is arbitrary, and it makes no sign assumption on the meridional or circumferential curvature. The second condition permits decreases. For example one may prescribe $\mathcal T(Y)=Y^a\exp(0.1\sin((10a+2)\log Y))$ with $a=\gamma/(\gamma+1)$. Its logarithmic slope reaches $-0.2$ and its ratio at scales separated by a factor of four exceeds one. Locally it gives such a metric by $V_Y=1/\mathcal T$, $p_Y=1/r$, $r_Y=p r^2/\mathcal T$, $s_Y=r^2/\mathcal T$ from $p=-1$, $r=d>0$, $s=0$, as $Y^{-a}$ is integrable.

## Time and angle on the Gauss sphere

Put $E=F_s$, $T=F_u/r$, $N=E\times T$. With either simultaneous choice of normal and second form, write $n$ for the circumferential curvature and
$$
 dX=rl\,ds+r^2m\,du,\qquad \alpha=-m\,ds-rn\,du .
$$
Codazzi gives
$$
 d(dX)=0,\quad d\alpha=D\,dX\wedge du,\quad D=-p/r,\qquad
 dX\wedge\alpha=P\,ds\wedge du=dY\wedge du .
 \tag{1}
$$
Indeed the two Codazzi identities are $(r^2m)_s=(rl)_u$ and $(rn)_s=m_u+pl$. They hold in distributions by differentiating the continuous moving frame equations weakly, or by $C^2$ smoothing in regular coordinates. The first form has zero period from either end. Thus $X$ is single valued, constant on each end and regular everywhere in between by (1). Its two boundary values must be distinct by compactness and the absence of interior extrema. Choose the sign and additive constant to make $X=0$ initially and $X>0$ inside. On the open annulus
$$
 dN=-E\,dX/r+T\alpha .
$$
The Gauss sphere is covered once after the two ends are collapsed. Indeed its signed total area has magnitude $4\pi$ by (1) and $\int p_s ds=2$. All interior points have the same regular orientation. Degree gives a single preimage away from the two pole values. At each pole the collar covers a punctured neighbourhood by the local argument of R1689. Thus the poles are distinct, neither is also hit in the interior and the Gauss map gives a $C^1$ diffeomorphism away from the poles.

In particular $X$ is $C^2$ in the open sphere coordinates since $\nabla X=-rE$ is $C^1$. Each level $X=x$ near zero is a single simple closed curve separating the ends. In fact regular level circles cannot be contractible or occur in parallel pairs by the extremum test on the enclosed regions. Orient the level with increasing winding in $u$. Write
$$
 \oint\alpha=2\pi\nu,\qquad \alpha|_{X=x}=\nu\,d\theta .
$$
Here $\nu>0$ and $\theta$ increases by $2\pi$. The spherical length is $2\pi\nu$. Use normalized integrals $[f]_u=(2\pi)^{-1}\oint f\,du$ and $[f]_\theta=(2\pi)^{-1}\oint f\,d\theta$. Choose the additive constant of $\theta$ so that $w=\theta-u$ has $[w]_\theta=0$. It also has $[w]_u=0$ by integration of $w\,dw$. All these variables are $C^1$ in the open collar, using the flow of $\nabla X/|\nabla X|^2$ and spherical arclength there.

For $U(s)$ of class $C^1$ one has
$$
 [U]_u=U(0)+(2\pi)^{-1}\int_{X<x}U_s\,ds\,du .
 \tag{2}
$$
This uses the region with its full multiplicity one, even if a fixed ray crosses the boundary many times. Consequently
$$
 y=[Y]_u,\quad y'=\nu,\qquad \nu'=[D]_u .
 \tag{3}
$$
The second identity uses (1) and the third follows by Stokes and (1). Stokes for the continuous forms with continuous exterior derivative follows by mollifying on interior subannuli and then taking boundary limits. In particular $\nu=(1/d+o(1))x$, $y=(1/(2d)+o(1))x^2$, where $d=r(0)$. Indeed $\nu\to0$ by integrating $d\alpha$ from the initial end, and $[D]_u\to1/d$ by (2).

## Uniform alignment even through folds

On $X=x$ one has $s\ge c x^{2/(\gamma+1)}$ with $c>0$ by integrating the bound on $l$. The following estimates are uniform:
$$
 \|D_\theta\|_\infty=O(1),\qquad
 \|w\|_\infty=o(1).
 \tag{4}
$$
For the first, (1) gives $s_\theta=-\nu r^2m/P$ and $D_s=(p^2-P)/r^2$. For the second use the above gradient flow with time $x$ and $\alpha=0$. Along such a trajectory
$$
 N_x=-E/r,\qquad u_x=m/P,\qquad E_x=N/r+pT u_x,\qquad |E_x|\le C/x .
$$
As $x\downarrow0$ it tends to the initial pole $N_*$ in the sphere. The spherical distance from that pole is $(1+o(1))x/d$ uniformly. The upper bound follows by integrating the speed. The lower bound follows from $|\nabla X|\to d$ along a shortest arc from the pole. Hence also the chord has length $(1+o(1))x/d$. The unit vector $(N-N_*)/|N-N_*|$ must be $-E+o(1)$ uniformly. Otherwise on a final fixed fraction of the time interval $[0,x]$ the velocity would have a strictly smaller projection onto the chord, by $|E_x|\le C/x$.

In the plane of the initial circle use the unit radial vector $e(u)$ and its derivative $t(u)$. At the end $E=-e,T=t$. The projected pole displacement therefore has direction $e(u)+o(1)$. Its angle $\psi$ satisfies $\psi_\theta=1+o(1)$ uniformly by $N_\theta=\nu T$, (3), and the chord length. Thus $\psi-\theta$ is constant up to $o(1)$, whereas $\psi-u=o(1)$ modulo $2\pi$. The zero mean convention gives (4).

## A positive quantity and its derivative

Define $H$ by $H'=V$ in the $Y$ variable and use
$$
 \Phi=[H(Y)]_u-H(y),\qquad \phi=\nu w,\qquad
 B=\tfrac12[\phi^2]_u=\tfrac12[\phi^2]_\theta .
$$
By (2),
$$
 \Phi=\frac1{2\pi}\int
   ({\bf1}_{X<x}-{\bf1}_{Y<y})(V(Y)-V(y))\,dY\,du\ \ge 0 .
 \tag{5}
$$
It vanishes only if the two regions coincide. Generally $\Phi=o(y)$ since both regions shrink to the end and have the same area $2\pi y$ in these coordinates.

There is a continuous function $C$ with
$$
 d\phi=\alpha-\nu du+C\,dX,\qquad
 d_{\rm level} C=(D-\nu')\,du .
$$
The latter equality follows from (1) weakly, hence on every level by continuity. Along the gradient flow $\phi_x=C-\nu m/P$ and $u_x=m/P$, while $V_\theta=-\nu m/P$. Differentiating the integrals gives
$$
 \Phi'=\nu([V]_\theta-V(y)),\qquad
 B'=[\phi C]_u+\nu([V]_u-[V]_\theta).
$$
For instance $B'$ follows by integrating $d(\phi^2/2)\wedge du$ over a thin strip. The $\alpha\wedge du$ term contributes the level integral of $\phi\,dV$, equal to the second term by integration by parts. Thus
$$
 (B+\Phi)'=\nu([V]_u-V(y))+[\phi C]_u .
 \tag{6}
$$

## Two bounds for the unsigned region and a cancellation for the signed curve

Put $\sigma=y^{1/(\gamma+1)}$. The first estimate concerns the possible nonconcavity of $V$:
$$
 [V]_u-V(y)\ \le\ \frac6{7y}\,\Phi .
 \tag{7}
$$
It is important here that the measure $du$ is signed. A pointwise tangent-line remainder bound on the curve would not suffice. Instead (2) gives the left side as the integral, with the signed **region** difference of (5), of $V_Y(Y)-V_Y(y)$. For $Y\ge y$ we have
$$
 V_Y(Y)-V_Y(y)\le \frac1{2y}(V(Y)-V(y))
$$
by monotone decrease of $V_Y(Y)/\sqrt Y$, using the distributional product rule on compact intervals. For $Y<y$ the needed inequality would be
$$
 V_Y(y)-V_Y(Y)\le \frac6{7y}(V(y)-V(Y)).
 \tag{8}
$$
For $Y\le y/4$ this follows from the ordering hypothesis on $\mathcal T$. For $1/4\le t=Y/y<1$ use $V_Y(ty)\ge\sqrt t\, V_Y(y)$ in the left side and in the integral on the right side. The ratio $(1-\sqrt t)/\int_t^1\sqrt z\,dz$ is $3/(2(1+\sqrt t+t))\le6/7$. This proves (8) with the stated constant and hence (7).

Next set $\Delta=D-D(y)$, writing $D$ as a function of $Y$. For any periodic function $W(u)$ we claim
$$
 |[W(u)\Delta]_u|\le C_1\|W\|_\infty\,\sigma^{-\gamma/2}\sqrt{\Phi}.
 \tag{9}
$$
Indeed $|D_V|=|p^2-P|$ is bounded. On each ray the absolute integral is bounded by integrating $|D_V|$ in $V$ over the symmetric difference of the two regions. That difference lies entirely in $s\ge c\sigma$. This holds for $Y\ge y$ by growth of $Y$ and for $X\ge x$ by the estimate preceding (4). Thus the cost density in (5) is at least $c'\sigma^\gamma|V-V(y)|$ in $dV\,du$. In a strip of total normalized area $b$ in this measure, the integral of $|V-V(y)|$ is at least $b^2/4$ by putting the strip as close to $V(y)$ as possible. This proves (9).

Finally choose the primitive $W$ of $w$ in $\theta$ with zero mean. Since $w\,du=d(W(\theta)-w^2/2)$, integration by parts and $d_{\rm level} C=(D-\nu')du$ give
$$
 [wC]_u=-[W(u)\Delta]_u-[R(\theta,u)(D-\nu')]_u,\qquad
 R(\theta,q)=W(\theta)-W(q)-(\theta-q)^2/2 .
$$
Here $[W(u)]_u=0$ by winding. To deal with the second term use the periodic-on-the-lift primitive
$$
 I(\theta,u)=\int_\theta^u R(\theta,q)dq .
$$
With the upper endpoint fixed, its partial derivative evaluated along the actual curve is exactly $-w^2/2$, since $R_\theta=w(\theta)-(\theta-q)$. Also $|I|\le2\|w\|_\infty w^2$. Hence
$$
 [R(\theta,u)(D-\nu')]_u
 =-[I D_\theta]_\theta + \tfrac12[w^2(D-\nu')]_\theta
 =o(1)[w^2]_\theta
$$
by (4), with no bound required on the variation of $u$. In (9) we have $\|W\|_\infty\le2\pi\sqrt{2B}/\nu$. The full last term of (6) therefore satisfies
$$
 |[\phi C]_u|\le C_2\sigma^{-\gamma/2}\sqrt{B\Phi}+o(B/\nu)
             =o((B+\Phi)/x) ,
$$
because $x=O(\sigma^{(\gamma+1)/2})$.

Equations (3), (6) and (7) now give
$$
 (B+\Phi)'\le (12/7+o(1))(B+\Phi)/x .
$$
But $B+\Phi=o(x^2)$ by (4) and (5). Integrating from arbitrarily small positive times proves $B+\Phi=0$ on an initial collar.

## Propagation

It follows from (5) that $X$ is independent of $u$ there. Thus $m=0$, $l>0$ and $n<0$. With the chosen sign, Codazzi and Gauss give $(rn)^2=1-p^2$ by integration from zero. The frame equations then give the rotational reference exactly. To justify continuation through the open annulus, one can use the same argument from any positive regular level up to which the reference holds. In a sufficiently short interval about this level, $P>0$ and $l>0$, so all nearby levels are graphs over $u$ with $du/d\theta$ bounded above and below. Here $V_Y$ is Lipschitz. Taylor's bound in (6) at $y$ therefore bounds the first term by a constant times $\Phi$ because $[Y-y]_u=0$ and $H''=V_Y$ is bounded below. In the last term $C$ may be shifted by a constant as $[\phi]_u=0$. Its variation on the level is at most $\oint|D-\nu'|du=O(\sqrt{\Phi})$, since $D$ is Lipschitz in $Y$. Thus $(B+\Phi)'\le C_3(B+\Phi)$, which extends the rotational interval. By connectedness this reaches the other end, as claimed.

This complements the initial order test of R1697 and the meridional sign test of R1696. The nonmonotone collar here uses an independent estimate on the rate of the second form. It does not settle arbitrary oscillation of the curvature scale or departures whose meridional and mixed coefficients decay more slowly.
