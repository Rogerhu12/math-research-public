# An exact second mode and separated higher returns in the ninth rolling window

**Proved.** Use the arclength convention of the [eight reference spheres](R940-eight-smooth-references-with-a-true-rolling-radius-and-the-polar-price-of-their-alternating-modes.md),
$$
 \alpha=t+\sum_{i=1}^9 p_i\sin(2it),\quad
 r=\int_0^t\cos\alpha,\quad z=\int_t^{\pi/2}\sin\alpha,\quad
 X=(r e^{i\theta},z),\qquad 0\le t\le\pi .
$$
Fix
$$
 \begin{split}
 10^9(p_2,\ldots,p_9)={}&(522817010,-275781704,-96391540,-42193772,\\
                         &-3227707,33171224,-1722531,1519423).
 \end{split}
$$
For some
$$
                        .090968854719<p_1<.090968854721                      \tag{1}
$$
the alternating frequency two has **exact** radial return zero at the equator. The complete reference has reach at least $.260$ and diameter at most $2.070$. The smooth infinitesimal isometry is normalized by polar shape derivatives $\pm2$. At $t=.894$ its radial and vertical coefficients satisfy
$$
              .8166992<u<.8166993,\qquad .4996534<w<.4996536 .
$$
At the equator $-.3673440<w<-.3673438$. The individual angular, mixed and meridian orthonormal shape derivative amplitudes satisfy everywhere
$$
                       |A|<9.65,\qquad |M|<7.91,\qquad |N|<12.56.            \tag{2}
$$
There is also a joint bound on the full **linear** expression, with $S$ the shape of the reference and $\dot S$ its variation,
$$
                 \sup_{x,\ |e|\le .326}\|S(x)+e\dot S(x)\|_{\rm op}<5.69.     \tag{3}
$$
At $e=.326$ the predicted mirror-profile difference at $t=.894$ is greater than $.62423$, or $.30156$ times the reference diameter. This is a first derivative estimate. It does not assert nonlinear continuation to that amplitude, a registered displacement for a nonlinear solution, or a tube for such a solution.

For comparison with the [seventh resonance](R940-an-exact-alternating-resonance-in-the-seventh-rolling-window-with-polar-gain-above-12647.md), this window was selected by reducing the shape amplitudes and avoiding a near-zero sixth radial return at the expense of smaller polar-normalized displacement. The following higher-frequency tests hold over the entire closed interval (1). Write $G_m=\max_{0\le t\le\pi/2}\sqrt{u_m^2+w_m^2}$ for the regular solution below.

| $m$ | Radial endpoint $u_m(\pi/2)$ | $G_m$ | $\lvert u_m(\pi/2)\rvert/G_m$ |
|---:|---:|---:|---:|
| 4 | $<-9.08$ | $<10.27$ | $>.884$ |
| 6 | $>62.49$ | $<66.33$ | $>.942$ |
| 8 | $>18.18$ | $<18.86$ | $>.963$ |

The other parity also has nonzero endpoint data. The terminal $w$ intervals in the program give $w_4<-4.60$, $w_6>20.79$, $w_8>4.48$. These extra tests may be checked directly before converting the terminal intervals for display by comparing their indicated endpoints with $-460Z/100,2079Z/100,448Z/100$, where $Z=10^{118}$. The respective bounds before rounding outwards to two decimals are $-4.6067,20.7950,4.4853$.

These are ratios for the displacement fields. A return normalized by a maximum shape derivative would use a different denominator.

## Linear equations and shape

Put $s=\sin\alpha,\ c=\cos\alpha,\ k=\alpha'(0)$, $J=m^2-1$. The radial, azimuthal and vertical components of the variation are
$$
                     u_m\cos m\theta,\qquad
                -u_m\sin(m\theta)/m,\qquad w_m\cos m\theta .
$$
Dropping the subscript, use
$$
 u'=sf,\qquad f'=J\alpha'u/(rs^2),\qquad
 w=(rf+Juc/s)/m^2,\qquad r'=c .                                           \tag{4}
$$
Then $w'=cf$, and the three linear metric equations follow by differentiation. For $m=2$ a zero of $u$ at $\pi/2$ gives a smooth complete infinitesimal isometry. Reflect $u$ oddly and $f,w$ evenly across the equator by uniqueness in (4). At the poles $u=t^3$ times an even analytic function and $w=t^2$ times an even analytic function, so the Cartesian harmonics one and three in the horizontal components and two in the height are regular.

Use outward $d\nu$ and the orthonormal frame $(-X_t,X_\theta/r)$. For $m=2$ the shape derivative is
$$
       \dot S=\begin{pmatrix}
          N\cos2\theta & M\sin2\theta\\
          M\sin2\theta & A\cos2\theta
       \end{pmatrix},\qquad
 A=\frac{3u}{r^2s},\quad M=\frac{3(uc/s-rf)}{2r^2},\quad
 N=-\frac{r\alpha'}s A .                                                  \tag{5}
$$
Indeed $\nu=s e_r+c e_z$. The variation of $\nu$ has coefficients $-f\cos2\theta$ and $(3us/2+2wc)\sin2\theta/r$ along $X_t$ and $e_\theta$. Differentiate $b_{ij}=-\nu\cdot X_{ij}$, use (4) and the first-order invariance of the metric. The $tt$ entry is $-f'\cos 2\theta$, the $\theta\theta$ entry $3u\cos2\theta/s$, and the $t\theta$ entry $6(w-uc/s)\sin2\theta/r$. This yields (5). At $\theta=0,\pi/2$ the mirror profile variations have opposite signs after a quarter rotation. Their difference at parameter $e$ in the linear model is therefore $2|e|\sqrt{u^2+w^2}$.

## The polar solution and uniform initialization

With
$$
 V=\binom{(m+1)u/(kmt^{m+1})}{f/(mt^{m-1})},\quad
 t V'=B(t)V,\qquad
 B(t)=\begin{pmatrix}
  -(m+1)&(m+1)s/(kt)\\
  (m-1)kt^3\alpha'/(rs^2)&-(m-1)
 \end{pmatrix},
$$
take $V(0)=(1,1)^\top$. The Metzler matrix $B(0)$ has row sums zero, hence $\|\exp(\tau B(0))\|_\infty=1$ for $\tau\ge0$. The variation-of-constants integral from the seventh resonance, with kernel $\exp(-\log(v)B(0))(B(vt)-B(0))\,dv/v$ on $0<v<1$, is a contraction on a sufficiently small complex disk since the difference is $O(t^2)$. It gives the even analytic solution continuously in $p_1$. In particular $w/t^m\to1$.

Here $.84<k<.86$ and $\sum(2i)^3|p_i|<300$. For $0<t\le10^{-10}$ one has
$$
 |\alpha'-k|\le150t^2,\qquad |s/(kt)-1|<65t^2,\qquad |r/t-1|<t^2.
$$
These follow by integrating the first bound and the elementary sine and cosine remainders. Substitution for $2\le m\le8$ gives $\|B(t)-B(0)\|_\infty<3000t^2$. On this real interval the integral equation gives $\|V(t)-(1,1)^\top\|_\infty<1600t^2$. Initializing $r,u,f$ at $10^{-10}$ with relative error $10^{-16}$ about $t,\,kmt^{m+1}/(m+1),\,mt^{m-1}$ therefore suffices. On this initial segment $|u|,|w|<10^{-18}$ and $|A|,|M|,|N|<2.01$ by (4) and (5) for mode two, giving (2) and (3) there directly.

## Integer verification

Run the [standalone Node program](../scripts/r940_reference_nine_an_exact_second_mode_and_three_separated_higher_modes.js). Its first block applies the integer geometric proof of the eight windows verbatim to $10^9p_1=90968855$ with the same allowed variation $10^{-6}$ in $p_1$, containing (1). In detail the signed meridian is sampled at spacing $2\pi/2048$. The derivative estimate including the mesh gaps, coefficient variation and arithmetic gives $|\alpha'|<3.776$ and the bound on the second derivative of velocity is below $70$. The trapezoidal and coefficient corrections together cost less than $.001$ per point, including the height shift. The diameter test additionally pays a half mesh. Every sample pair with cyclic index difference at least $\lfloor2048(.260)/2\rfloor$ has squared separation in truncated microunits at least $367274785024$, clearing the distance $2(.260)+.003100+.002004$. This proves the separation for shorter arc distances at least $\pi(.260)$ after mesh and rounding costs. Shorter arcs satisfy both rolling inequalities by the curvature bound, and rotating the two signed-plane inequalities gives the surface inequalities by affinity in the cosine of the angle. This proves the stated tube and diameter as in the linked geometric proof.

The second block uses integer intervals at scale $10^{118}$ with one unit outward after each truncated product or division. The $\pi$ enclosure is the same as in the seventh resonance, at width $10^{-65}$. Sine and cosine of reduced arguments of magnitude at most four use degrees 151 and 150, with error the argument interval width plus $10^8$ grid units. Indeed the analytic tails are below $10^{-155}$ by the factorial bound, and each recurrence truncation costs at most one unit propagated by a factor below $e^4$ over later terms of the same parity.

For each of the two endpoint shoots at $m=2$ and the three higher tests on the full interval, take Taylor order 22 and step at most $\min(t/80,1/350)$. For the shape and displacement tests at $m=2$ on the full interval replace $350$ by $1250$. Shorten to $.894$ and the equator as needed. For step length $h$ compute coefficients at the start in the variable $(t_{\rm current}-t_{\rm start})/h$ by the differential equations, using
$$
                  (rs^2)\,df/dx=hJ\alpha' u
$$
for the coefficient division. Use orders 0 through 21 at the start and the order 22 coefficient over the entire step for the Lagrange remainder. Trigonometric starting values for the latter enclosure widen by the frequency times $h$ and by $4h$ for $s,c$ using the geometric bound. Widen $r$ by $h$. On these intervals let $a,b$ bound $h|s|,hJ|\alpha'|/(rs^2)$. The script checks $r,s>0$ and $ab<1$. From the integral equations the step suprema of $|u|,|f|$ are at most
$$
        U=(|u_{\rm start}|+a|f_{\rm start}|)/(1-ab),
                 \qquad F=|f_{\rm start}|+bU .
$$
Widening the starting intervals by $aF,bU$ thus covers the entire step. These same enclosures yield the upper bounds in (2), the three higher $G_m$ bounds, and $G_2<.961$. The left endpoint of (1) gives $u_2(\pi/2)>3\cdot10^{-13}$ and the right gives $u_2(\pi/2)<-9\cdot10^{-13}$. The regularity checks on the whole parameter interval justify the intermediate value theorem. The automated tests use integer comparisons, including the squared bounds for $G_m$. For the additional parity comparisons the reported interval endpoints have absolute conversion error less than $10^{-12}$, since the two integers are converted to binary64 and divided with each intermediate relative error below $2^{-51}$ and final magnitudes below 21.

For (3) it suffices to take $e=.326$ because the opposite sign is absorbed by a quarter turn and operator norm is convex. For both $\sigma=\pm1$ test positive definiteness of
$$
                  5.68 I-\sigma(S+.326\dot S).
$$
Write its diagonal entries $d-\sigma n x,h-\sigma a x$ with $x=\cos2\theta$, where $n=.326N$, $a=.326A$, and write $b=.326 M$. The determinant is
$$
           dh-b^2-\sigma(da+hn)x+(an+b^2)x^2 .
$$
The program first tries the exact interval lower quadratic using the lower constant and quadratic coefficients and minus the absolute linear coefficient against $|x|$. It checks the endpoints and the vertex when applicable, together with diagonal positivity. If that sufficient check fails, both diagonals and the determinant are tested by intervals at $2\theta=j\pi/64$ for $0\le j\le64$. Reflection supplies the rest of the circle since the determinant only uses $x$. At fixed $t$ and for any unit vector the scalar Rayleigh quotient is a constant plus one sine and cosine of $2\theta$. Its largest absolute value on the circle is at most the largest sampled absolute value divided by $\cos(\pi/128)$, by taking a nearest grid angle to the maximizer. Thus $5.68/\cos(\pi/128)<5.69$ gives (3). Equatorial reflection and the quarter-turn interchange extend the estimates to the south.

The independent [native run 49222304320](https://github.com/Rogerhu12/math-research-public/actions/runs/49222304320) at revision 2da1959b5d824d0c50d61908f979a577d9ffd562 completed the geometric check and all six interval integrations in job 151426513800. The program SHA-256 was 91bf8f69b9067453b992b941fb238cd0a6bd16c5573cc65430b0411f3cba0a94.
