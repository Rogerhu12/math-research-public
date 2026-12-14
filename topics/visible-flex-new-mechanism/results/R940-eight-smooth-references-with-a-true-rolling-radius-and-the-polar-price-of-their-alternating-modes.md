# Eight smooth references with a true rolling radius and the polar price of their alternating modes

**Proved for the references.** In units of meridian arclength let
$$
 \alpha(t)=t+\sum_{j=1}^9 p_j\sin(2jt),\quad
 r(t)=\int_0^t\cos\alpha,\quad z(t)=\int_t^{\pi/2}\sin\alpha .
$$
Rotate $(r(t),z(t))$, $0\le t\le\pi$, around the vertical axis. For each row of the [standalone Node program](../scripts/scripts/r940_the_polar_price_and_a_true_tube_for_eight_alternating_reference_spheres.js), put $p_j$ equal to the indicated integer times $10^{-9}$. **Allow $p_1$ to vary by up to $10^{-6}$** in either direction. Every resulting surface is a smooth embedded sphere, with reach at least the entry $R$ and diameter at most the entry $D$ below. Thus the lower ratio exceeds $.130$ throughout the eight windows.

| Input | $R$ | $D$ |
|---:|---:|---:|
| 1 | 0.285 | 2.070 |
| 2 | 0.345 | 2.097 |
| 3 | 0.318 | 2.066 |
| 4 | 0.335 | 2.334 |
| 5 | 0.274 | 2.100 |
| 6 | 0.321 | 2.076 |
| 7 | 0.272 | 2.076 |
| 8 | 0.282 | 2.083 |

## Rolling proof

Extend the meridian as a signed-radius plane curve through $2\pi$. Reflection in either axis follows from the angle formula, giving a regular closed unit-speed curve. For $N=2048$, $h=2\pi/N$, sample a quarter and reflect. For the central coefficients take $L=\sum (2j)^2|p_j|$. A bound $K$ on curvature for the entire window is given by the largest absolute sampled $\alpha'$ at the center plus $Lh/2+.00001$. The program checks $KR<1$ and $L+K^2<70$.

Here are details of the integer arithmetic. Scale by $10^{32}$, using $\pi$ truncated to that grid. The trigonometric series through powers 72 and 73 on $[-4,4]$ have tails below $10^{-48}$ by the factorial bound. Each recurrence creates at most one unit of truncation error, whose propagation over all later terms of that parity costs less than $e^4$ by the same factorial majorant. The multiples of the rounded angular step in the table have error below $10^{-27}$, with all arguments reduced by their exact integer indices. Even including all nine coefficients, the resulting sampled angle, derivative and unit velocity errors are below $10^{-20}$. Thus the cushion in $K$ more than covers arithmetic and $2\cdot10^{-6}$ variation. The trapezoidal sums for the central curve at the quarter nodes have coordinate error at most $(\pi/2)70h^2/12+10^{-17}$ before shifting the vertical origin, since the two second derivatives of velocity are bounded by $L+K^2$. Allow a further $(\pi/2)10^{-6}$ for the parameter window. Even after subtracting the quarter height the Euclidean error per point is below $.001$. The squared norm test reserves this and $h/2$ for intermediate points, giving the diameter bound by central symmetry.

For any pair at shorter arc distance at least $\pi R$ the nearest two nodes have index gap at least $\lfloor NR/2\rfloor$, with $R$ now in world units. One node may be reflected into the first quarter. The program checks every such node pair after truncation to microunits, with squared integers below $2^{53}$. The checked separation exceeds $2R+.003100+.002004$, paying for $h$ of arc displacement, both positions and both truncations. Thus every such pair has distance greater than $2R$. On shorter arcs of length $s$, project onto the tangent at the middle. The chord projection is at least $2R\sin(s/(2R))$ by $|\alpha'|\le1/R$. Two endpoint normal segments of lengths less than $R$ cannot make up this projection, since the endpoint normals have projections at most $\sin(s/(2R))$ in absolute value. This gives simplicity and the stated reach of the meridian.

In particular $r>0$ in the open half, since an additional axis intersection would coincide with its reflection. The signed-radius expansion at either end is odd with nonzero first derivative and the height is even, giving smooth poles. The surface has at least the same reach. For a query point off the axis every nearest point is on its radial meridian or at a pole, so uniqueness follows from the plane test. On the axis, any nearest point off the axis would give two reflected nearest meridian feet, also impossible.

## Why the polar coefficient matters

For the centered sphere fix the material meridian variable $t$ and azimuth $\theta$. A first variation with physical radial and vertical amplitudes $(u,w)\cos 2\theta$ can be made infinitesimally isometric by adding the horizontal azimuthal displacement $-\tfrac12 u\sin 2\theta$ in the unit azimuthal direction, provided
$$
 \begin{split}
   u'&=\sin\alpha\, f,\qquad w'=\cos\alpha\, f,\\
   r f&=4w-3u\cot\alpha .
 \end{split}                                                        \tag{1}
$$
Indeed the angular strain vanishes by cancellation and the meridian strain by the first two equations. The mixed strain, multiplied by $2$ and with $\sin2\theta$ removed, is $-r u'-3\cos\alpha\,u+4\sin\alpha\,w$. Normalize the regular branch by $w\sim t^2$, $u\sim 2\alpha'(0)t^3/3$. The pole shape derivative has eigenvalues $\pm2$ by the quadratic height $t^2\cos 2\theta$ in its tangent chart. For the alternating symmetry one shoots $u(\pi/2)=0$ and extends $u$ oddly and $w$ evenly across the equator, consistent with (1). The two mirror labels at a latitude have first-order exchange difference $2\sqrt{u^2+w^2}$, with no azimuthal correction there. The ratio to the polar shape coefficient is therefore $\sqrt{u^2+w^2}$. A comparison across scales uses that quantity divided by squared half-diameter.

## Numerical selection only

In the program the mode solve uses floating-point Runge–Kutta shooting with maximum step sizes $\pi/2048$ and $\pi/8192$ starting at $t=10^{-5}$ from the leading regular expansion and restricting each step also to $.02t$, followed by four scalar secant-slope corrections in $p_1$. Let $g$ be the largest sampled $\sqrt{u^2+w^2}$. Two examples from the fine solves are

| Input | $p_1$ | $t$ at peak | $g$ | $\alpha'(0)$ | $4g/D^2$ using the diameter upper bound |
|---:|---:|---:|---:|---:|---:|
| 3 | .06357942114 | .927787 | .996319 | 1.098425 | .9337 |
| 7 | .08803996908 | .997583 | 1.264708 | .965453 | 1.1738 |

For input 7 the polar anisotropy predicted by the linear model at marker difference $.3D$ is $.3D/g\simeq .4924$. Both predicted rates remain positive. Input 1 has larger gain but a polar mean near $.240$, and the same extrapolation would reverse the smaller rate. This motivates taking account of both signs of the polar margin when raising amplitude.

These shooting values are numerical evidence. The first implementation took a first step as large as the starting radius. At the regular singular point this biased the amplitude down by about $0.8$ percent on input 7 even under uniform mesh refinement. The relative step restriction above corrects the numerical estimate. The [interval proof for input 7](R940-an-exact-alternating-resonance-in-the-seventh-rolling-window-with-polar-gain-above-12647.md) establishes a true resonance and a lower bound at a fixed latitude separately. No nonlinear embedding at that amplitude is certified here. The rolling proof applies only to the unperturbed rotational references.
