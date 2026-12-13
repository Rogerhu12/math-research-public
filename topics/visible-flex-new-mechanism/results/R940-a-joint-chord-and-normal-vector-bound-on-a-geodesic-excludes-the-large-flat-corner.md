# A joint vector comparison for a short geodesic and the extent of a flat corner

**Proved by a projection estimate and a finite scalar check.** The [revised outer rounding and broad shoulder returns](R940-two-moving-flat-corners-on-each-half-waist-and-eight-wide-shoulder-returns-on-the-revised-torus.md) escaped the original obstructing pair. There is another constraint on how far to continue the moving flat corner. In particular **no closed filling retaining the entire corner just constructed** can attain relative error $.003$ with the specified tube. This time the pair uses the added area beyond the ordinary waist collar. We use the projection of the middle tangent into both moving tangent directions simultaneously. The two endpoint normals enter a single vector estimate.

## A general inequality

Let the reach of a complete embedded $C^2$ surface be at least $r$. Take a chord $D$ from $p_0$ to $p_1$ of length $0<d<2r$ and a shortest geodesic of length $l$ between the endpoints. Denote its oriented middle tangent by $V$ and write
$$
 h=l/(2r),\qquad H=1.236,\qquad
 A_i=\arcsin|V\cdot N_i|,
$$
where $N_i$ are unit endpoint normals. If
$$
 H\le h,\qquad \cos h\ge .094,\qquad A_i\ge .22\quad (i=0,1),
$$
then, with $\epsilon_i=\operatorname{sign}(V\cdot N_i)$,
$$
 \left|D+.235r(\epsilon_0 N_0+\epsilon_1 N_1)\right|\ \ge\ 2.298r . \tag{1}
$$
The direction $V$ can be eliminated in applying these hypotheses. Indeed the [earlier middle tangent comparison](R940-an-endpoint-normal-improvement-of-the-short-chord-bound-rules-out-the-first-fixed-shoulder-filling.md) gives $h\le\arcsin(d/(2r))$ and $V\cdot D\ge 2r\sin h$.

As in that comparison work on either half of the geodesic, with dimensionless distance $v$ from the middle, keeping the tangent $T$ oriented toward $p_1$ on both halves. Put $B=N\times T$ and
$$
 X(v)=(V\cdot T,V\cdot B),\qquad A=\arcsin|V\cdot N(h)|.
$$
The joint derivative satisfies
$$
 |X'|\le |V\cdot N|\le \sin\big(\min(v,A+h-v)\big),\qquad X(0)=(1,0).
$$
This follows from the normal speed bound and the fact that both $T'$ and $B'$ are normal. We have $X_1(v)\ge\cos v$ and $|X(h)|=\cos A=:c$. In particular $0<c$ because $h<\pi/2$. Let $\xi=X(h)/c$ and $C=\xi_1$. Integrating the bound $\sin v$ also gives $|X(h)-(1,0)|\le1-\cos h$. Hence
$$
 C\ge \frac{c^2+2\cos h-\cos^2 h}{2c}
 \ge\sqrt{2\cos h-\cos^2 h}>.42 .
$$

We claim a lower bound on the integral $I$ of $X_1$ over this half,
$$
 I+.235\sin A>1.149 . \tag{2}
$$
If $A\ge H$ the ordinary bound $I\ge\sin h$ suffices. Otherwise choose $b$ rounding $A$ upward in the grid of thousandths through $H$, so $.221\le b\le H,\ 0\le b-A\le.001$. Define $y=.41(H-b)$. Integrate $X'$ against $(h-v)(1,0)-y\xi$. The terminal dot product with $\xi$ is exactly $c$. Using $c\ge\cos b$, substituting $x=h-v$, and applying the joint speed bound gives
$$
 I\ge J(h,b,C):=h+y(\cos b-C)
 -\int_0^h \sin(\min(h-x,b+x))
     \sqrt{x^2+y^2-2xyC}\,dx . \tag{3}
$$
For fixed $b,C$ this lower bound increases with $h$ on the interval of interest. In taking the derivative of the integral, only $x>(h-b)/2$ contributes, with no boundary term at $h$ and cancellation where the two arguments agree. Here $y\le .82x\le 2Cx$, so the square root is at most $x$. The derivative of the integral is therefore at most $\int_0^h x\cos(h-x)\,dx=1-\cos h$.

It remains to check (3) at $h=H$. At a fixed midpoint $x>0$ put
$$
 f=\sqrt{(x-y)^2+.14xy}.
$$
Concavity of the square root gives
$$
 \sqrt{x^2+y^2-2xyC}\le f+\frac{xy}{f}(.93-C).
$$
Thus the midpoint sum in (3) gives a lower estimate after subtracting its quadrature error and substituting this affine upper bound. For the **original** integrand the Lipschitz constant is at most $1+H+.41(H-.22)<2.66$, since each of the sine factor and the norm factor has Lipschitz constant at most one. For $n$ equal midpoint panels the integrated error is bounded by $2.66H^2/(4n)$.

The [scalar checker](../scripts/r940_a_joint_terminal_normal_chord_test_from_the_two_components_of_geodesic_frame_displacement.js) at `c39a24b1a57ec5d965a3e747e19766c64917a813` takes both endpoints $.42,1$ of $C$ after the affine substitution, for all 1016 values of $b$ with $n=2048$. The minimum before subtracting quadrature and angular rounding exceeds $1.14984$, attained at $b=.678$ in the computation. The lower bound after those subtractions and a $10^{-8}$ arithmetic guard exceeds $1.14914$. Run the script with no arguments in Node. The single JSON line including LF from the V8 evaluation had SHA-256 `4a6ac6d66abddc961a0bfaa74d03c4fb6d143b33e9ae3eefc5897418237c6fe3`.

For the arithmetic guard use binary64 with correctly rounded basic arithmetic and square root. The trigonometric recurrences at arguments below $1.3$ have error below $10^{-13}$ including truncation, by the first omitted term and at most 80 rounding factors per term against absolute sum below $\exp(1.3)$. The grid arguments and $y$ are accurate to $10^{-14}$. The expression for $f$ is the norm with squared form $x^2+y^2-1.86xy$ and varies by at most the sum of the input errors. The evaluation by $(x-y)^2+.14xy$ uses only nonnegative additions after subtraction. Also $f\ge\sqrt{1-.93^2}\max(x,y)$. Thus the derivatives of $xy/f$ in each input have absolute value less than $11$ by the quotient rule, and the division is safe even on the first panel. The accumulated absolute numerical errors of the trigonometric and norm factors, including the products by the step, are below $10^{-10}$. Summing the 2048 terms adds less than $10^{-10}$ by the ordinary bound $2048\cdot2^{-53}/(1-2048\cdot2^{-53})$ times the sum of absolute values, which is below 20. This suffices for the guard. The angular deduction uses $\sin A\ge\sin b-.001$.

This proves (2). Adding it for the two halves and using $r(I_0+I_1)=V\cdot D$ gives (1).

## The new pair and its numerical margins

In the revised moving corner use $m=1.55$ with corner parameter $.1648<.32-.10m$, and on the upper $x$ arm use $u=2.15,\ w=.0118$. At the two times $.65$ and $1$ the corner point is on the vertical part of formula (2) of the construction. At both times it lies beyond the extent of the ordinary $.020$ collar. The new test therefore uses actual interior labels of the extended patch.

We specify the data for direct verification in the zero-smoothing limit. Use $s=1.003,C_*=2.02,a=2.040+3.010t,h_* =.025+.65t$, and the preceding profile equation with $A_*=2.0262$ and $L=4.052$. The roots satisfy
$$
 \begin{array}{c|cc}
 t&\beta&\phi\\ \hline
 .65&(.6091068,.6091071)&(1.38575,1.38578)\\
 1&(.0472197,.0472201)&(1.17352,1.17355)
 \end{array}
$$
by substitution. The coordinates of the upper arm point are
$$
 (X+s\cos\psi-v\sin\psi,\ w,\ Z+s\sin\psi+v\cos\psi),
\qquad
 \psi=\min\{\phi,(u-h_*-C_*\beta)/s\},\quad
 v=u-h_*-C_*\beta-s\psi
$$
with normal $(\cos\psi,0,\sin\psi)$. Here $(X,Z)=(a+C_*(1-\cos\beta),h_*+C_*\sin\beta)$ as before.

For the other point put $R=1.004+.20t$, $j=.015+(1-t)\sqrt{3.94^2-2.024^2}$, and
$$
 \theta=\begin{cases}
  (m-j)/R,&t=.65,\\
  \arccos(b_*/4.834),&t=1 ,
 \end{cases}\qquad v_*=m-j-R\theta,
$$
where $1.8482805<b_*<1.8482807$ is the terminal disk parameter. These are respectively the first turning arc and the tangent straight interval. The point is
$$
 (a+s-R(1-\cos\theta)-v_*\sin\theta,\ j+R\sin\theta+v_*\cos\theta,\ .1648)
$$
with normal $(\cos\theta,\sin\theta,0)$. This yields the bounds below for the chord from corner to arm. For easy verification, the central numbers in each row are accurate to $.0001$ in every coordinate.
$$
\begin{array}{c|rrr}
 t&D_x&D_y&D_z\\ \hline
 .65& .30836&-1.53258&1.89328\\
 1& .05148&-1.16012&1.60881
\end{array}
$$
At $.65$ the angle of the chord with the tangent plane of the arm exceeds $.479$. At $1$ both angles with the endpoint tangent planes exceed $.55$. The dot products of the directed chord with the two normals at $1$ are negative and positive in that order. In particular, at $1$ and for $r=.997$,
$$
 d<1.985,\qquad
 |D+.235r(N_1-N_0)|<2.288 .
$$
For example the normals are within $.0001$ per coordinate of $(.38235,.92402,0)$ and $(.38690,0,.92212)$. These bounds follow by direct substitution and the alternating Taylor estimates through degrees 18 and 19. The actual chord at $.65$ exceeds $2.455$.

The initial diameter exceeds $9.97$. In fact at $t=0$ the core corner of the $x$ arm has $1.276<\beta<1.277$, and $\sqrt{X^2+Z^2}>3.986$. Its outgoing offset arc includes the radial direction through that corner, whose angle lies between $-\beta$ and $\phi$. Take its opposite on the reflected arm. All strict inequalities persist under sufficiently small positive smoothings, including the normals at the selected points, which are away from changes of sector. Thus $r=.997$ is available for any proposed closure with reach at least $.1D_0$.

## Incompatibility

At $t=1$ suppose a shortest distance has $h\ge1.236$. The ordinary upper comparison gives $\cos h>.094$, and $V\cdot D\ge 2r\sin(1.236)$ bounds the angle from $V$ to the chord by $.322$. The two endpoint angles above $.55$ therefore force $A_i>.22$ and preserve the signs $-,+$. Inequality (1) would then give
$$
 |D+.235r(N_1-N_0)|\ge 2.298r>2.291,
$$
contradicting the computed bound. The terminal intrinsic distance is below $2(.997)(1.236)=2.464584$.

At $t=.65$ use the angle with the arm tangent plane in the ordinary endpoint **lower** estimate. The initial segment from this end of length $r(.479)$ loses at least $r(.479-\sin(.479))$ in chord projection by the geodesic curvature bound. Hence the distance exceeds
$$
 2.455+r(.479-\sin(.479))>2.473 .
$$
Their ratio is greater than $\sqrt{1.003/.997}$, excluding a common tensor with the indicated tolerance.

This restriction uses a point high in the moving corner. It does not exclude a smaller flat region or a replacement of the two moving profiles. Nor does it use any assumption that the free disks inherit the symmetries.
