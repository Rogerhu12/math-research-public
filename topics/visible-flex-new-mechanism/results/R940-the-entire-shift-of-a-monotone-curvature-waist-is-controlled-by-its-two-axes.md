# The whole shift of a planar waist with monotone curvature is controlled by its two axes

**Proved.** Let a simple convex planar $C^2$ curve of perimeter $2\pi$ have the two coordinate mirrors. Parametrize by arclength $\theta$ from the positive horizontal axis, counterclockwise. Suppose curvature is nonincreasing on the first quadrant. Denote the axial marks by $X(0)=a$ and $X(\pi/2)=ic$ in the complex plane. Then $a\ge c$, and for the entire curve
$$
                 \left|e^{-i\theta}X(\theta)-\frac{a+c}{2}\right|
                               \le\frac{a-c}{2}.                              \tag{1}
$$
Thus the counterrotation registration error of the whole waist is at most $a-c$ for **any** angular shift. At $\pi/2$ the change of the opposed chord attains this bound after optimizing over the entire Euclidean group, including alignments moving its plane. In particular the [two harmonic requirements](R940-the-second-and-fourth-speed-harmonics-required-for-a-thirty-percent-waist.md) apply to *every* witness on such a waist to an amplitude of $.3D$ from these shifts, assuming positive curvature, a geodesic waist and the required reach. The other parallels of the surface may give a larger displacement, as in the [parallel-diameter criteria](R940-the-whole-shift-amplitude-between-two-diameters-on-each-material-parallel.md).

## Rotating frame

Write $b=\pi/2$, $X=x+iy$ and $\eta$ for the outward normal angle. On $[0,b]$ we have
$$
  \eta(0)=0,\quad \eta(b)=b,\quad \eta'=\kappa,\quad
  x(\theta)=\int_\theta^b\sin\eta(t)\,dt,\qquad
  y(\theta)=\int_0^\theta\cos\eta(t)\,dt.
$$
Here $\kappa$ is the curvature. Therefore $g=\eta-\theta$ is concave and vanishes at both ends. Unless it is identically zero (the unit circle), $g>0$ on the interior, where $x>\cos\theta$ and $y<\sin\theta$. Hence $a>1>c$ in this case. Put
$$
       U=e^{-i\theta}X,\quad V=e^{ig},\quad m=(a+c)/2,\quad
                          F=|U-m|^2 .
$$
The integral formulas for $a,c$ give $\pi/4\le m\le\pi\sqrt2/4$. On the interior $\Im U<0<\Im V$. We have $U'=i(V-U)$, so at an interior stationary point of $F$,
$$
             U-m=-\lambda(V-m)\quad\text{for some }\lambda>0.
$$
Direct differentiation then gives, with $C=\cos g$,
$$
  F''/2=(1+\lambda)|V-m|^2+\lambda(\kappa-1)(1-mC).                       \tag{2}
$$
We will prove this is strictly positive. Thus $F$ has its maximum at an endpoint. Both endpoint values are $(a-c)^2/4$, proving (1) on the quadrant and then everywhere by the mirrors.

Two estimates will be used at such a stationary point. First,
$$
  \cos\eta=\int_\theta^b\kappa(t)\sin\eta(t)\,dt\le\kappa(\theta)x,
 \qquad
  \sin\eta=\int_0^\theta\kappa(t)\cos\eta(t)\,dt\ge\kappa(\theta)y.           \tag{3}
$$
Second, for either pair $(p,d)=(x,\cos\theta)$ or $(y,\sin\theta)$, the corresponding component of $e^{i\eta}$ is $((1+\lambda)md-p)/\lambda$ by stationarity. Substituting the lower bound on $\kappa$ from (3) when $1-mC>0$ or the upper bound when $1-mC<0$ in (2) yields
$$
       F''/2\ \ge\ (1+\lambda)m\left(m-C+(1-mC)\frac{d}{p}\right).          \tag{4}
$$
Use the first pair in the former case and the second in the latter.

## Checking the sign

Only two cases require estimates, since (2) is strictly positive if $(\kappa-1)(1-mC)\ge0$.

**Decreasing $g$.** Suppose $\kappa<1$ and $1-mC>0$. By (4) it suffices to treat $C>m$ and show
$$
                    (C-m)(x/\cos\theta-1)<(1+m)(1-C).
$$
Put $l=b-\theta$. On $[\theta,b]$ the function $g(t)$ is at most $g=g(\theta)$. Therefore
$$
       x-\cos\theta\le g\int_\theta^b\cos t\,dt,\qquad
                          x/\cos\theta-1\le g\tan(l/2).
$$
On $[0,\theta]$ concavity gives $g(t)\le (b-t)g/l$. Thus
$$
          1-m\le(1-c)/2\le\tfrac12\int_0^b g(t)\,dt
                          \le g\,\frac{b^2+l^2}{4l}.
$$
Since $\tan(l/2)\le l/b$ by convexity, the desired left side is at most $\pi g^2/4$. The right side exceeds this since $C>m\ge\pi/4$ implies $g<3/4$ and $1-C\ge g^2(1/2-g^2/24)$.

**Increasing $g$.** Suppose $\kappa>1$ and $1-mC<0$. By (4) the goal is
$$
                      (m-C)y/\sin\theta>mC-1.
$$
On $[0,\theta]$ we have $g(t)\le g$, hence $y/\sin\theta\ge C-\sin g\tan(\theta/2)$. It suffices that
$$
                           (m-C)\tan(\theta/2)<\sin g .
$$
On $[\theta,b]$ concavity gives $g(t)\le tg/\theta$. Consequently
$$
           m-1\le(a-1)/2\le\tfrac12\int_0^b g(t)\cos t\,dt
                                 \le g\,\frac{b-\cos\theta}{2\theta}.
$$
The left side of the sufficient inequality is at most $g/2+g^2/2$, using $\tan(\theta/2)\le\theta/b$. Here $mC>1$ and $m\le\pi\sqrt2/4$ imply $g<1/2$, so this is less than $\sin g$.

Finally, multiplying (1) by rotations gives $|X(\theta+\omega)-e^{i\omega}X(\theta)|\le a-c$ for every pair $\theta,\omega$. At $\omega=\pi/2$ the opposed marks at $0,\pi$ change separation from $2a$ to $2c$. The triangle inequality forces at least $a-c$ discrepancy for one of them under any rigid alignment. This proves the registration statement.
