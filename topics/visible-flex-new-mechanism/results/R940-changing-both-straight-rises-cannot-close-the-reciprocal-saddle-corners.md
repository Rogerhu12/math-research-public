# Two independently adjustable rises cannot close the first reciprocal corners

**Proved.** In the [moving saddle construction](R940-positive-area-negative-curvature-with-exact-reciprocal-corners-in-the-opening-torus.md), allow arbitrary independent changes to the two additional straight lengths $G$ at $t=1/2$ and $t=1$, retaining the first $.12$ and the remaining prescription including the intercepts and return lengths. The core turns still end at $Z\le H$, with nonnegative turn through $\beta\le\pi/2$. No closed filling satisfying the required reach can have a common metric even with relative error $.009$ on those two shapes. This holds for all sufficiently small parameters of the construction, keeping the original initial shape. In particular the choice $G=.54t$ is excluded.

We use the [joint chord and normal vector bound](R940-a-joint-chord-and-normal-vector-bound-on-a-geodesic-excludes-the-large-flat-corner.md). Unlike a test at two particular rises, the proof below covers the whole admissible interval at each of the two times.

## Limiting parameters

Set $A=2.0262$, $s=1.003$, $C=2.02$, $H=2.10$, $L=4.052$. In the limit of vanishing parameters the $x$ arm at each of the two positive times has a straight rise of height $h=.12+G$, with core intercept $a$ equal to $3.545$ or $5.050$. The core corner and angle are given by
$$
 X=a+C(1-\cos\beta),\qquad Z=h+C\sin\beta,\qquad
 \phi=\operatorname{atan2}(X-A,H-Z),
$$
$$
 h+C\beta+\sqrt{(X-A)^2+(H-Z)^2}=L. \tag{1}
$$
In particular
$$
 \tan(\phi/2)=\frac{L-H-C(\beta-\sin\beta)}
 {a-A+C(1-\cos\beta)} . \tag{2}
$$
Both right side factors in the quotient show that $\phi$ decreases as a function of $\beta$ on the admissible range. The left side of (1) increases in $h,\beta$ at fixed other variable. Where the root varies with $h$ it satisfies
$$
 C\beta'=-k,\qquad k=\frac{1-\cos\phi}{1-\cos(\beta+\phi)}\in(0,1].
$$

Use the two interior material labels given by $m=1.52$, upper corner parameter $.118$, and $x$ arm station $u=2.09$ with transverse coordinate $w=.0118$. For the first label the limiting height is $.118$ at both times. Put $\theta=\arccos(b/4.834)$, where $1.8482805<b<1.8482807$ as in the construction, $R=1.204$, $v=m-.015-R\theta>0$. The terminal waist displacement from the $x$ tip is $(-p,q)$ with
$$
 p=R(1-\cos\theta)+v\sin\theta,\qquad q=.015+R\sin\theta+v\cos\theta.
$$
Thus the first label at $t=1$ has coordinates $(6.053-p,q,.118)$, with
$$
 5.2297<6.053-p<5.2298,\qquad 1.1486<q-w<1.1487.
$$
At $t=1/2$ the first coordinate is $4.548-p/2<4.1365$. The second is greater than $1.4429$. Indeed $\sqrt{1-x}\ge1-.54x$ on $[0,1/4]$, so its arclength integral is at least
$$
 m-\frac{.54}{4}\left[R\left(\frac{\theta}2-\frac{\sin(2\theta)}4\right)+v\sin^2\theta\right].
$$

All trigonometric substitutions below can use the alternating Taylor bounds through degrees 18 and 19 on arguments of absolute value at most $1.6$, with cosine bisection for the angle constant and the quotient $\sin x/\cos x$ for the half-angle tests.

## A lower bound for every middle rise

For $a=3.545$ necessarily $h<.95$. At $.95$ the largest permissible $\beta$ has $\sin\beta=(H-.95)/C$, and the left side of (1) there is below $4.0516$. This maximum as a function of $h$ decreases with derivative $1-\sec\beta-\tan\beta$ for $h<H$. By tests at $(h,\beta)=(.95,.605),(.12,.839)$ respectively below and above $L$, the range satisfies $.605<\beta<.839$. In particular $\phi>1.35$ by (2).

The arm label lies in the circular rounding at $(X,Z)$, at normal angle
$$
 \gamma=(u-h-C\beta)/s.
$$
Indeed $\gamma'=(k-1)/s\le0$, and $-.084<\gamma<.28$ by the endpoint bounds, so $-\beta<\gamma<\phi$. For the upper estimate at $.12$ one uses $\beta>.837$ there by substitution. For the lower estimate continue the root up to $Z=H$. There $\beta<.606$, by testing $H+C(\beta-\sin\beta)+a-A+C(1-\cos\beta)$ at $.606$, so $h+C\beta\le H+C(.606-\sin .606)$ at this endpoint. The endpoint is reached because (1) is increasing in $\beta$ and its maximum at $Z=H$ decreases with $h$ through the root value, while the value at $\beta=0$ stays below $L$. The radial and height components of the chord from the first to the second label are bounded below by
$$
 x=X+s\cos\gamma-4.1365,\qquad z=Z+s\sin\gamma-.118.
$$
Their derivatives as functions of $h$ satisfy
$$
 (x',z')=k(-\sin\beta,1-\cos\beta)+(1-k)(\sin\gamma,1-\cos\gamma).
$$
Thus $z$ increases and $x$ decreases since $k\ge(1-\cos1.35)/(1+\sin .839)>.44$.

Here are lower bounds at the ends of a partition. The middle column gives $\beta$ to within $.000001$ by substitution on both sides in (1). In the last row use only $\beta>.605$ and $|\gamma|<.084$ near the right end, by monotonicity and the preceding row.
$$
\begin{array}{c|c|cc}
 h &\beta& x\ \text{lower}& z\ \text{lower}\\ \hline
 .12&.837998&1.042&1.777\\
 .22&.813023&1.017&1.794\\
 .32&.787261&.989&1.811\\
 .42&.760695&.959&1.827\\
 .52&.733307&.926&1.842\\
 .62&.705082&.892&1.856\\
 .72&.676004&.855&1.870\\
 .82&.646058&.817&1.882\\
 .92&.615229&.779&1.895\\
 <.95& &.766&
\end{array}
$$
In each interval use the next row's $x$, the current $z$, and transverse gap greater than $1.4429-.0118$. The norm exceeds $2.489$ in all nine cases.

## An upper bound for every terminal rise

For $a=5.050$ one has $h<.735$ by (1) at zero, and $\beta<.254$ by substitution at $h=.12$. Formula (2) gives $1.124<\phi<1.147$. The arm label has passed the rounding to the sloped line since $h+C\beta+s\phi<u$ at the actual parameters. To verify this without independently maximizing all three terms, $h+C\beta$ is increasing by $1-k\ge0$ until $\beta=0$, where it is less than $.735$. The zero-turn endpoint exists by (1) at zero and the monotonicity in $h$, with all intervening roots below $.254$ and $Z<H$.

Writing $j=L-u+s\phi$, the arm label has radial and vertical coordinates
$$
 A+s\cos\phi+j\sin\phi,\qquad H+s\sin\phi-j\cos\phi.
$$
Both increase with $\phi$ since their derivatives are $j(\cos\phi,\sin\phi)$. With the above first label this gives the directed terminal chord $D$ and the two normals $N_0,N_1$ satisfying
$$
 D\in(.015,.0461)\times(-1.1487,-1.1486)\times(1.551,1.6164),
$$
$$
 N_0=(\cos\theta,\sin\theta,0),\qquad N_1=(\cos\phi,0,\sin\phi).
$$
In particular $|D|<1.984$. The chord makes angles greater than $.55$ with each tangent plane and has negative, positive scalar products with the normals in order. At $r=.997$,
$$
 |D+.235r(N_1-N_0)|<2.284 .
$$
For example use $\cos\theta>.3823$, $\sin\theta<.9241$ and the upper component bounds for $N_1$ in the norm estimate.

The initial diameter is greater than $9.97$. Indeed the unchanged initial turn has $\beta\in(1.2748,1.2750)$ by (1) with $a=2.040$ and $h=.025$, giving $\sqrt{X^2+Z^2}>3.984$. The offset arc contains the radial direction through this corner and the opposite reflected arm contains the antipode. Hence $r=.997$ is available. Suppose the terminal shortest distance were at least $2r(1.236)$. Its half in units of $r$ has cosine greater than $.099$ by the ordinary upper chord comparison. The middle tangent is at angle less than $.321$ to the chord by projection onto this tangent, since $2r\sin(1.236)/1.984>\cos(.321)$. Therefore its two angles with the endpoint tangent planes exceed $.22$ and preserve the signs. The cited joint vector estimate forces
$$
 |D+.235r(N_1-N_0)|\ge 2.298r>2.291,
$$
which is impossible.

## Transfer and incompatibility

All chord, normal and diameter conclusions used in the contradiction have strictly positive margins over the full limiting ranges. Any sequence of admissible smoothed configurations with parameters tending to zero has a subsequence with converging $G$ and $\beta$ at each tested time. The lengths are bounded by the total meridian length and the transition angles at positive time tend to zero. The circular and straight portions converge in position and unit tangent, including joins, by the formulas of the construction. The length adjustments have vanishing error, so the limiting parameters solve (1) with the stated inequalities even if a limiting piece has zero length. In particular the middle chord stays above $2.488$ and the terminal upper comparison remains valid. The intrinsic distances would then have ratio greater than
$$
 2.488/(2r(1.236))>\sqrt{1.009/.991}.
$$
This excludes the claimed common tensor. The obstruction uses both the specified waist history and the form of the turn and its sloped return. It does not apply to arbitrary motions of saddle patches or to other waist or arm profiles.