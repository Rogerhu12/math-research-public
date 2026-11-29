# A flat hard arc and positive curvature leaving a complete folded disk

**Proved.** The eight-angle, three-Gram material in R934 with the zero spatial reference admits no exact $C^2$ closed-shell realization with its prescribed open hard disk. This is a local incompatibility, independent of a reach bound. The corresponding finite-error tests retain their own numerical meaning.

## 1. Applicable endpoint theorem

R911 §1 proves for a $C^2$ isometry of $ds^2+D(s)^2d\theta^2$ with a planar two-jet along an open hard arc that strictly positive curvature in the adjacent collar requires $K(s)=o(s)$, with $s$ the arclength from the seam. Its proof uses the height Hessian and an angular test function, and allows merely continuous second form. The task here is to compute the actual one-sided curvature of the R934 material. The circular Cauchy theorem of R927 requires nonzero $\sqrt{1-D_s^2}$ and the full rotational initial circle. At the present seam $D_s=1$ and the open planar arc carries zero second form. R928 uses the full circular Cauchy theorem for a different endpoint.

## 2. The actual R934 material at its folded hard end

Write $r_0=4/5$, and use the actual horizontal radius $\rho=r_0+h$ of the unbent parallel meridian on the returning annulus. Near the hard rim this is a regular coordinate, increasing from the disk into the annulus. In the original returning parameter $w=1-v$ the source uses
$$
 f=1-w^3(2-w),\quad u=1-w(2-w)^{1/3},\quad
 r=41/50-f^3u/50,\quad z=53/50+f/100 .
$$
Here $r=r_0+d w+O(w^2)$ with $d=2^{1/3}/50>0$ and $z=107/100-w^3/50+O(w^4)$. The outward offset of size $21/200$ has $\rho=r+O(w^2)$ and $H=z+21/200+O(w^4)$. The parametrizations have analytic one-sided extensions at $w=0$, so the resulting physical function satisfies
$$
 H'(r_0+h)=-\kappa h^2+O(h^3),\qquad H''(r_0+h)=-2\kappa h+O(h^2),\qquad
 \kappa=3/(50d^3)>0.
$$
The full horizontal bend is active throughout this high return. Let $F'(x)=\cos\alpha(x)$ and $G'(x)=\sin\alpha(x)$ be the physical isometric bending primitives. The true seed in these coordinates is
$$
 (F(\rho\cos\theta),\ \rho\sin\theta,\ H(\rho)+G(\rho\cos\theta)).
$$
Its circle and mixed Gram entries are $\rho^2$ and $-\rho H'\sin\theta\sin\alpha(\rho\cos\theta)$, and its radial entry is $1+2H'\cos\theta\sin\alpha(\rho\cos\theta)+(H')^2$. The change from the old radial parameter to $\rho$ is common to all marked angles; it commutes with averaging the three covariant entries.

R934's eight equal angles $j\pi/4$ include the positive and negative horizontal axes and are invariant under $\theta\mapsto-\theta$. Their mixed average vanishes. Put $A(\rho)=\tfrac18\sum_j\cos\theta_j\sin\alpha(\rho\cos\theta_j)$. The actual bend is zero for $|x|\le .31$ and has sign opposite to $x$ in the active band. Both signed bend magnitudes are strictly positive and below $\pi/2$. At $x=\pm .8$ their cutoff is on its unit plateau. Consequently $A(r_0)<0$; no numerical angular comparison is needed. The weights, the common original clock and the three original zero port controls are those of the public R934 parameters. This argument also applies to the true uniform angular average and to any symmetric positive rule assigning positive weight to an active bend sector. Any optional compact meridional supplement supported away from this terminal rim makes no change there.

The frozen metric is thus $m(\rho)^2d\rho^2+\rho^2d\theta^2$ with $m^2=1+2H'A+(H')^2$. Therefore $m(r_0+h)=1-\kappa A(r_0)h^2+O(h^3)$ and its Gaussian curvature is
$$
 K={m'\over \rho m^3}={-2\kappa A(r_0)\over r_0}h+O(h^2).
$$
The coefficient is strictly positive. Near $\theta=\pi/2$ an entire physical open subarc of the hard disk has $|x|<.31$ and is precisely planar. The area density $m\rho$ is bounded below and the radial length is $O(h)$. The radial arclength is $s=h+O(h^3)$. R911 §1 therefore contradicts this positive linear coefficient. Reflection of the other hemisphere is unnecessary. This does not yield a positive strain floor using only a uniform reach bound: the argument uses the modulus of continuity of the second fundamental form of a single exact $C^2$ realization.

## 3. A different fixed terminal metric with compatible rim order

A specific replacement on the last return uses the true unbent meridian arc form $[(r_t^{\parallel})^2+(H_t)^2]dt^2+(r^{\parallel})^2d\theta^2$, where $r^{\parallel}=\rho$. It agrees with the full hard disk at the rim. In the same physical radial coordinate its $m^2=1+(H')^2$, giving $m=1+\kappa^2 h^4/2+O(h^5)$ and $K=(2\kappa^2/r_0)h^3+O(h^4)$. This prescription satisfies the flat-arc curvature requirement. It can be smoothly joined to the original fixed Gram target away from the rim by a convex combination of positive definite radial forms. The original measured port poses do not move. Another explicit spatial variant extends the actual folded planar disk over a positive open annulus first, using a height constant there and blending the old height back with a $C^3$ cutoff supported beyond it; the true folded planar continuation then supplies an exact local realization of the Euclidean annular metric. Either choice is a new target identity. Passing this necessary local condition does not supply the intervening global isometry, the all-time reach, or a decreasing-error sequence.
