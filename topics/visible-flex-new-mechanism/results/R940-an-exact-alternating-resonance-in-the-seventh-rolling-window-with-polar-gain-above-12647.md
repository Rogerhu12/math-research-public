# An exact alternating resonance in the seventh rolling window with polar gain above 1.2647

**Proved.** In window 7 of the [eight certified reference spheres](R940-eight-smooth-references-with-a-true-rolling-radius-and-the-polar-price-of-their-alternating-modes.md), with $p_2,\ldots,p_9$ unchanged, there exists
$$
                    .088039969084 < p_1 < .088039969086                 \tag{1}
$$
giving a genuine smooth infinitesimal isometry of the entire smooth sphere, with the alternating waist symmetry. The reference has reach at least $.272$ and diameter at most $2.076$. Normalize the first variation by polar curvature derivatives $\pm2$. The waist height amplitude is between $.527006954$ and $.527006964$, while at pole arclength $.9975$ the two mirror radial and vertical amplitudes satisfy
$$
      1.062182156 < u < 1.062182158,\qquad
       .686481852 < w < .686481854.                                      \tag{2}
$$
Hence the linear relative displacement of the two mirror profiles is greater than $2.5294$ per unit coefficient. The ratio of this displacement to the polar curvature amplitude is greater than $1.2647$. The profiles are compared after the ambient quarter rotation. This is a statement about the linear field. In particular it gives no large nonlinear amplitude bound.

## Regular pole and correct normalization

Use the same radius $r$, tangent angle $\alpha$ and polar arclength $t$ as in the linked result. Write $s=\sin\alpha$, $c=\cos\alpha$, $k=\alpha'(0)$. Equations (1) there are equivalent to
$$
 r'=c,\qquad u'=s f,\qquad
 f'={3\alpha' u\over r s^2},\qquad w={rf+3u c/s\over4}.                  \tag{3}
$$
For example differentiating the last expression gives $w'=cf$. Put
$$
 V=\begin{pmatrix}3u/(2kt^3)\\ f/(2t)\end{pmatrix},
 \quad tV'=A(t)V,\quad
 A=\begin{pmatrix}-3&3s/(kt)\\kt^3\alpha'/(rs^2)&-1\end{pmatrix}.
$$
The regular solution has $V(0)=(1,1)^\top$ and $w/t^2\to1$. All coefficients of $A$ are even analytic near zero. For each $j\ge1$ its coefficient recursion, using subscripts for powers of $t^2$, is
$$
           V_j=(2jI-A_0)^{-1}\sum_{\ell=1}^j A_\ell V_{j-\ell}.             \tag{4}
$$
There is a convergent solution. The constant matrix $A_0$ has rows $(-3,3),(1,-1)$, so $\exp(\tau A_0)$ is nonnegative with row sums one for $\tau\ge0$. The integral map
$$
 V(t)=\binom11+\int_0^1 e^{-\log(v)A_0}
             \big(A(vt)-A_0\big)V(vt)\,{dv\over v}
$$
is a contraction on bounded holomorphic functions of a sufficiently small disk since $A-A_0=O(t^2)$. Its fixed point solves the equation by variation of constants. It depends continuously on the parameter by uniform contraction. In particular one need not initialize by evaluating a singular derivative at $t=0$.

For the actual starting radius $t_0=10^{-9}$, $0.9<k<1$ and $\sum_{j=1}^9(2j)^3|p_j|<400$. On $0<t\le t_0$ it follows that
$$
 |\alpha'-k|\le200t^2,\qquad |s/(kt)-1|<80t^2,\qquad |r/t-1|<t^2.
$$
Indeed $|\alpha-kt|\le200t^3/3$ and $|\sin\alpha-\alpha|\le |\alpha|^3/6$. These estimates give $\|A(t)-A_0\|_\infty<500t^2$. The integral map gives $\|V(t_0)-(1,1)^\top\|_\infty<10^{-15}$. The program starts with this relative error on $u,f$ and the same allowed relative error on $r$.

## An interval shooting calculation

Run [the integer script](../scripts/r940_interval_shooting_of_the_seventh_pole_normalized_alternating_sphere.js) in Node without dependencies. The first two integrations at the respective ends of (1) bound $u(\pi/2)$ below by $2\cdot10^{-13}$ and above by $-1.5\cdot10^{-12}$. The third covers the entire closed parameter interval at once and gives (2) as well as
$$
                 -.527006964<w(\pi/2)<-.527006954 .
$$
All three integrations keep $r,s>0$ up to and including $\pi/2$, with the initial open segment covered above. Together with continuous dependence and the intermediate value theorem this proves existence of the required zero.

Here are details of the enclosures. Endpoints are integers scaled by $10^{65}$, with one unit allowed on each side of a quotient truncated toward zero. The given integer lower bound for $\pi$ and the upper bound one unit above it can also be checked by the alternating power series in $\pi/4=4\arctan(1/5)-\arctan(1/239)$ through power 99. For sine and cosine the argument is reduced to modulus below four. Use degrees 91 and 90 at the integer midpoint. The analytic tails are below $10^{-80}$ and truncations cost less than $100e^4$ integer units by the factorial majorant. The program allows $10^8$ units and the full width of the argument interval. For the remainder calculations the initial angle values are widened by the step length times the appropriate frequency, and the initial $\sin\alpha,\cos\alpha$ by four times the step length, since the rolling calculation bounds $|\alpha'|<4$ in this whole window.

Take $h$ at most $.004$ and $t/50$ up to endpoint rounding, shortening at $.9975$ and $\pi/2$. Write all Taylor coefficients at the step base in powers of $x$ for the argument $t+hx$. The program first forms $k_j$ for $\alpha'$ by the trigonometric expansion, then the series for $s,c$ using $\partial_xs=h\alpha'c$, $\partial_xc=-h\alpha's$. Use convolution for the products in (3). In particular for $B=rs^2$, $D=\partial_x f$,
$$
           D_j={3h(\alpha'u)_j-\sum_{i=1}^j B_i D_{j-i}\over B_0}.
$$
Use orders zero through 23 for the Taylor approximation and enclose the order 24 coefficient with the base at **every** point in the step for the Lagrange remainder. To bound the starting data in this second calculation enlarge $r$ by $h$ and take $a,b$ to majorize $h|s|$, $3h|\alpha'|/(rs^2)$ there. The program checks $ab<1$. Hence the step suprema of $|u|,|f|$ are bounded by
$$
       M=(|u(t)|+a|f(t)|)/(1-ab),\qquad N=|f(t)|+bM
$$
by integrating (3). It suffices to enlarge their initial intervals by $aN,bM$. This proves the enclosures for every step, including those shortened to the two test levels. Decimal displays of the intervals are for information only. All asserted tests use integer comparisons.

## Extension over the sphere

At the zero of the shoot, $u$ is odd and $f,w$ even across the equator. This follows from reflection symmetry of (3), the zero value of $u$ there and uniqueness. Thus the radial, height and unit-azimuth components
$$
       u\cos(2\theta),\qquad w\cos(2\theta),\qquad -\tfrac12u\sin(2\theta)
$$
give the complete infinitesimal isometry by the first form calculation in the linked result. At the pole the horizontal terms in Cartesian components are harmonics one and three times $t^3$ and an even analytic factor, and the height term is harmonic two times $t^2$ and an even analytic factor. This proves smoothness and recovers the two polar derivatives. The south pole follows by alternating reflection. Neither ambient translations nor rotations can give the nonzero polar shape derivative in this fixed material frame.
