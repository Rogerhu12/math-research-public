# R1655. Two moving folds must interact before the material target under a one-sided bound

Keep the rigid backing of [R1650](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) in a common position at all phases. Every successful completion must have reach at least $\rho=.1D_0\ge.412$ from the two opposite points of the equatorial radius $1.4+.01+.65$. No upper bound for the diameter of a proposed completion is used.

Inward from the fixed planar unit circle use
$$
 ds^2=dv^2+r^2du^2,\qquad r(0)=1,\quad p(0)=r_v(0)=-1,\quad r_{vv}=rk^2>0
$$
on the active open interval, with $u$ of period $2\pi$. Put
$$
 \nu=\sqrt{1-p^2},\quad J=r^2k,\quad X(v)=\int_0^v k/\nu\,ds .
$$
Take $-1<p<0$ first. If two angular transitions of R1650 have disjoint interiors, their center characteristics may vary and their tips need not be opposite. But their four exterior fronts have angular speeds $\pm k/\nu$. Thus
$$
                               4X\le2\pi.                              \tag{1}
$$

When $J$ is nondecreasing, as for $G=(X/2)(\log J)_X\ge0$, inequality (1) implies
$$
 v\le1-1/\sqrt2+\tfrac12(\pi/2-\log(1+\sqrt2))<.638.
$$
Even if $J(s)\le1.01J(v)$ at every $0<s\le v$ along the interval, we still have $v<.646$. All material displacements up to this depth fall strictly short in the backing frame, including those inside the transition regions. The statement concerns this part of the disk. A continuation beyond the fronts could move other labels.

## Propagation

More generally assume the one-sided factor $c\ge1$ in $J(s)\le c J(v)$. Direct differentiation gives
$$
  (\nu^2)_v=J^2(r^{-2})_v .
$$
The derivative on the right multiplying $J^2$ is positive. Integrating gives
$$
 \nu^2\le c^2J(v)^2(r^{-2}-1),\qquad
 X_v\ge\frac{1}{c\,r\sqrt{1-r^2}} .
$$
Since $r\ge1-v$ and $r\sqrt{1-r^2}$ decreases on $[1/\sqrt2,1]$, integration gives $cX(v)\ge A(v)$ where
$$
 A(v)=\begin{cases}
 \operatorname{arcosh}(1/(1-v)),&0\le v\le d,\\
 \log(1+\sqrt2)+2(v-d),&v\ge d,
 \end{cases}
 \qquad d=1-1/\sqrt2 .
$$
The second line uses the global upper bound $1/2$ for the denominator. Apply (1) for the stated estimates. For example $\pi<3.14160$, $\log(1+\sqrt2)>.88137$ and $d<.29290$ suffice. The logarithm bound follows from seven terms of $2\sum_{j\ge0}(\sqrt2-1)^{2j+1}/(2j+1)$.

In the common metric each meridian is a unit-speed geodesic. Its actual tangent at length $s$ is within spherical distance $s/\rho$ of the fixed initial direction by reach. At any two phases the tangent difference has norm at most $2\sin(s/\rho)$ up to length $\pi\rho/2$. The displacement at $v$ in the stationary backing frame is therefore at most $2\rho(1-\cos(v/\rho))$. Since $.646<\pi(.412)/2$ this gives a uniform strict gap below $2\rho$. The backing frame supplies a single admissible registration for all labels at once.

## Turn without the one-sided condition

Suppose a genuine rotational sector survives at every intermediate level at a phase paying the reach requirement. The angle $\alpha=\arccos(-p)$ increases from zero. Its derivative is exactly the absolute normal curvature of the rotational meridian. Up to the first vertical tangent
$$
     \alpha'\le1/\rho,\qquad
     r\le1-\rho\sin\alpha,\qquad X_v=\sqrt{\alpha'/(r\sin\alpha)} .
$$
Integrate $-r'=\cos\alpha$ for the second estimate. Hence
$$
 X\ge\sqrt{\rho}\int_0^\alpha\frac{ds}{\sqrt{\sin s}\sqrt{1-\rho\sin s}}
     \ge 2\sqrt{\rho\alpha}(1+\rho\alpha/(3\pi)).
$$
Use $\sin s\le s$, $(1-z)^{-1/2}\ge1+z/2$ and $\sin s\ge2s/\pi$. With $\rho\ge.412$ even $\alpha=1.34$ gives $X>\pi/2$, so (1) forces $\alpha<1.34$. Thus in particular the first $p=0$ cannot precede contact for this backing.

## Nonradial replacement

Allow $r=r(u,v)$ with the same initial data and bounds $-1<r_v<0$, $r_{vv}>0$. Define $k,\nu,J$ pointwise. Assume the one-sided factor along each material meridian separately. The lower bound $k/\nu\ge A'(v)/c$ is independent of $u$. Consequently the width and displacement estimates still hold if the four fronts have outward angular speeds at least $k/\nu$ at their **current** points. Each transition gains at least $2A(v)/c$ in angular width. Nonzero initial widths are also allowed.

For an asymptotic boundary write the orthonormal second-form entries as $l,m,n$ with $ln-m^2=-k^2$. The angular slopes at $n\ne0$ are $(-m\pm k)/(rn)$. If $|m|<k$, $r|n|\le\nu$ and the outward direction uses the larger absolute slope, it has the required speed. At a rotational edge $m=0$, $r|n|=\nu$. This criterion follows directly from the asymptotic quadratic. The Gauss formula $K=-r_{vv}/r$ also holds for nonradial $r$ in these orthogonal geodesic coordinates. Thus a nonradial modification retaining these four speed inequalities and the one-sided bound cannot provide the stroke before contact.
