# Paying for both kinds of normal turning in a chord section

**Proved.** Even allowing arbitrary changes on the four free disks of the [tapered crossing](./R940-an-asymmetric-return-with-four-broad-flat-crossings-on-a-tapered-ribbon.md), the hard data force common relative metric error greater than **2900 ppm**. Releasing the negative side alone still leaves an independent obstruction of **135 ppm** on the positive side. The new inequality uses both components of normal turning together. Estimating the planar curvature by the projection factor alone loses the second component. We also give a cutoff for further changes of the plateau.

## A section guaranteed by two end normals

Consider two marked points with chord $d e$, $|e|=1$, and end normals $N_0,N_1$ of a closed $C^2$ embedded surface of reach at least $r$. Use the unit vector $n$ in the direction of the projection of $N_0+N_1$ perpendicular to $e$, assumed nonzero, and $j=e\times n$. Suppose
$$
 \angle(N_i,n)\le B,\qquad B+Q<\pi/2,\qquad
 r(\sin(B+Q)-\sin B)>d/2,\qquad \cos B<2\cos(B+Q).
$$
The section in the chord plane parallel to $e,n$ has a graph from one end to the other of length $L<2rQ$.

Indeed, continue from each end toward the middle, stopping at projected half length or when arclength $u$ reaches $rQ$. The normal stays within angle $B+u/r$ of $n$ by the shape bound, hence the graph continues regularly by compactness. Its unit tangent has chord component in the direction of travel at least $\cos(B+u/r)$, since the normalized projection of the normal on the plane makes angle at most $B+u/r$ with $n$. The $n$ component has magnitude at most $\sin(B+u/r)$. Both graphs reach the halfway plane before the arclength cutoff and their heights there are at most $r(\cos B-\cos(B+Q))$ in absolute value. A nonzero difference between these points must be at least $2r\cos(B+Q)$ by the normal-chord bound, a contradiction. The two branches therefore join.

## Angular cost

Parametrize that section by arclength, with tangent $\cos\theta\, e+\sin\theta\, n$. Write the surface normal as
$$
 N=\cos\psi(-\sin\theta\,e+\cos\theta\,n)+\sin\psi\,j ,
 \qquad |\theta|,|\psi|<\pi/2 .
$$
In particular $\psi(0)=-\psi(L)$. Put $q_0=|\psi(0)|$, $b_0=|\theta(0)-\theta(L)|/2$, $p=\max|\psi|$. Let $a$ be the midpoint of the range of $\theta$, and $A$ its half width. The metric of the unit sphere gives
$$
    r^2(\psi'^2+\cos^2\psi\,\theta'^2)\le1 .
$$
Hence $2p\le\int|\psi'|\le 2Q$, and $4A-2b_0\le\int|\theta'|\le 2Q/\cos Q$ by visiting both extremes. Thus
$$
     q_0\le p\le Q,\qquad b_0\le A\le Q/(2\cos Q)+b_0/2 .
$$
Choose $0<c<\cos A$ and $b\ge b_0$, $0\le q\le q_0$. Define
$$
 z(x)=\cos x-\cos A,\qquad f(x)=\sqrt{z(x)(z(x)+2c)},\qquad
 I(A)=2\int_0^A f(x)\,dx+2\int_{\min(b,A)}^A f(x)\,dx .
$$
Then
$$
  L\le \frac{d-r\min_{y\in\{q,Q\}}\{2cy+\cos y\,I(A)\}}{\cos A-c}.       \tag{1}
$$
For the proof, Cauchy gives
$$
  z(\theta-a)+c\ \ge\ r\{c|\psi'|+\cos p\, f(\theta-a)|\theta'|\}
$$
since $f^2+c^2=(z+c)^2$. Integrate. The left side gives $d\cos a-L(\cos A-c)$ because the total height increment is zero. The integral against $|\theta'|$ on the right is at least twice the integral of $f$ on $[-A,A]$ less its integral between the endpoint arguments. This follows from the fundamental theorem on the three pieces obtained by cutting at the extremes. The removed interval has length $2b_0$ and its integral is maximal at the center since $f$ is even and decreasing away from zero. Thus the second integral costs at least $I(A)$. Minimize the resulting concave function of $p$ at the endpoints of $[q,Q]$ and use $\cos a\le1$ to obtain (1).

## Two independent obstructions for the changed marks

Use the [plateau formulas](./R940-weighted-normal-turning-along-a-geodesic-and-a-third-comparison-for-the-flat-spine-tube.md) outside the axis restoration and join smoothings. In those formulas for either signed $v$, put $a_*=\operatorname{sgn}(v)D$, $\phi=(v-a_*)/R$, $\xi=a_*+R\sin\phi$, $\eta=R(1-\cos\phi)$, with $D$ from the table. Use the round pose and $r=.260$. This radius is forced by the retained two outer marks, separated initially by at least $2(.99551+.267\cdot.10457+.012\cdot.99396+.267)>2.60$.

| $s$ | $v$ | $D$ | upper $d$ | $B$ | $Q$ | $b$ | $q$ | upper $A$ | $c$ |
|---|---|---|---|---|---|---|---|---|---|
| .095 | .10 | .012 | .14069101 | .179 | .30 | .111722 | .121359 | .22 | .0035 |
| .19 | −.18 | .034 | .24880980 | .289 | .60 | .159736 | .227881 | .45 | .00842 |

To verify the table, use $\theta_i=\arctan(-N_i\cdot e/(N_i\cdot n))$, $\sin q_0=|N_0\cdot j|$, and compare angles by the tangent and sine. The two half-angle differences are in $(.111721,.111722)$ and $(.159735,.159736)$ and $q_0$ lies between the displayed lower bound and that bound plus $.000001$. Both lower bounds on the halfway projection exceed $.0735$ and $.1277$ respectively. The height bounds in units of $r$ are below $.097$ and $.329$, with lower bounds $.887$ and $.630$ on $\cos(B+Q)$. All these substitutions and the chord calculations below use Taylor through degree 20 with error at most $1/21!$ for arguments of magnitude at most one and square-root bounds by squaring. As before $.31756042929<\arccos(.95)<.31756042930$.

Run [the length calculation](../scripts/r940_elliptic_cost_of_a_tilted_plane_section.js) in binary64 with Node and no arguments. It gives the respective upper bounds **.141706** and **.253967**. Here are details bounding the continuous ranges and rounding.

* On each interval in $A$ of length $.00002$ use the left endpoint for $I$ and the right for the denominator. The integral is nondecreasing since the domain increases and the integrand increases at each fixed argument. Starting at zero includes any possible smaller value of $b_0$.
* On each integration interval the integrand is concave, by composition of the nonnegative concave function $\cos x-\cos A$ with the increasing concave function $\sqrt{z(z+2c)}$. The 256 trapezoids therefore give a lower estimate, including the singular endpoint by continuity.
* Treat the grid as exact decimals. The cosine through degree 18 has absolute error below $10^{-13}$ including input and arithmetic at these arguments. Indeed the input arithmetic has fewer than 12 operations of magnitude below two, the absolute term sum is below 1.2, and the longest product and sum path uses fewer than 100 operations at unit roundoff $2^{-53}$. The subtraction of $10^{-12}$ before clipping makes the argument a lower bound. The checked square residual and product rounding increase each square root by less than $3.3\cdot10^{-8}$, using $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$. The summed integration lengths including factors of two total below 1.81 and all remaining arithmetic of a trapezoid sum costs below $10^{-11}$ by positive summation. The script subtracts $10^{-7}$ from $I$. With the denominator above .89 the final $10^{-9}$ covers the remaining arithmetic including cosines, endpoint constants and grid evaluation.

In the tilted initial member $3.15082451<k<3.15082452$ the chords are respectively above $.14172554$ and $.25470589$. The latter exceeds $.253967\sqrt{1.002900/.997100}$ and the former exceeds $.141706\sqrt{1.000135/.999865}$. Since the same material path would have these bounds on its length ratios if the proposed errors held, the claims follow. The statement about releasing one side presumes the diameter lower bound, the round normals and the two chords of the other test are kept.

For the second pair the chord is above $.2540182$ already at $k=2.70$, excluding even 190 ppm there and up to $3.151$ if the other test data are retained. Indeed the squared chord is
$$
   2H(1+.95\xi+k\eta)+\xi^2+\eta^2,\qquad
   H=\frac{1-\cos(s\sqrt{.95^2+k^2})}{.95^2+k^2}.
$$
Here $H>.48s^2$, $|\partial_k H|\le ks^4/12$ by the cosine integral, $.0389<\eta<.039$ and the positive multiplier of $H$ inside the parentheses is below $1.13$. Thus the chord increases. The conclusion concerns these marks, even without a preferred interior interpolation. It leaves lower plateau curvature, new crossing shapes and moving the crossings themselves available.