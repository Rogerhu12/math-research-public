# R2026. Continuum testing of the relative operator on a rational Cartesian movie

**Proved.** The time sampling penalty below is a multiplicative secant depending on the number of points per degree, even for an ill-scaled positive denominator. The spatial penalties can use the conditioning of the initial metric alone. No angular mean assumption or control of the angle between the two material directions is required beyond positive definiteness. This gives a finite test for the greatest relative first-form discrepancy of the actual time-dependent fields, including the mixed component.

## A scalar comparison in the right phase

Let $f=P/Q$ be real on the circle, with trigonometric polynomials of degrees at most $d>0$ and $Q>0$. Write $Q=|h|^2$ there with $h(z)$ of degree at most $d$ having no zeros on or in the unit disk. To construct it, for the actual degree $l$ multiply $Q$ by $z^l$. The $2l$ roots occur in reciprocal conjugate pairs without unit roots or zeros at zero. Taking the $l$ outside roots gives $h$ up to a positive normalization, found by evaluating the ratio at any one point. A constant $Q$ is immediate.

Give the unit circle the increasing phase
$$
 \Phi(\theta)=d\theta-2\arg h(e^{i\theta})
$$
with continuous argument. Indeed $e^{i\Phi}=z^d\overline h/h$ on the circle. This factors into a unimodular constant, $d-l$ factors $z$ and $l$ factors $(z-a)/(1-\bar a z)$ with $|a|<1$. Each latter factor contributes $(1-|a|^2)/|z-a|^2$ to $\Phi'$. The total increase is $2\pi d$.

If $\|f\|_\infty=1$ and $f(x)=1$, then
$$
  f(y)\ \ge\ \cos(\Phi(y)-\Phi(x))
       \quad\text{for }|\Phi(y)-\Phi(x)|\le\pi.
$$
Suppose strict failure occurs to the right. Move the peak of the comparison cosine slightly left of $x$ in phase, retaining strict failure at $y$. Shrink $f$ by a positive factor just below one so that it still exceeds the shifted cosine at $x$. At successive extrema of that cosine the difference has alternating strict signs. In the interval from the shifted peak to the next trough it has at least three zeros by the two extra signs at $x,y$. This gives at least $2d+2$ distinct zeros in a period. Multiplying by $Q$ gives a nonzero trigonometric polynomial of degree at most $d$, since $Q e^{i\Phi}=z^d\overline h^2$ on the circle. This is impossible by the ordinary degree bound after multiplication by $z^d$. The other side follows with the peak shifted right. Sign reversal and scaling now show that phase covering radius $\alpha<\pi/2$ gives
$$
                   \|f\|_\infty\le\sec\alpha\ \max_{\rm grid}|f|.
$$
A constant numerator and denominator need no penalty. For real even $Q$ one can use real $h$ with $h(1)>0$. The phase traverses $[0,d\pi]$ on $[0,\pi]$, with the continuous argument zero at both ends by the zero-free disk and real positivity on the diameter. For even $f$ it suffices to cover this half interval, by reflection.

There is also a denominator-independent grid rule given just $0<a\le Q\le b$:
$$
                0<\Phi'\le d\sqrt{b/a}.
$$
In fact $H(\theta)=e^{-id\theta/2}h(e^{i\theta})$ satisfies $|H'|\le d\sqrt b/2$. Here is a direct proof. Any real projection of $H(2s)$ is a trigonometric polynomial of degree at most $d$ bounded by $\sqrt b$. A derivative larger in magnitude than $d\sqrt b$ would persist after slight strict shrinkage. At that point choose the sinusoid of frequency $d$ and amplitude $\sqrt b$ with the same value as the shrunken projection and slope of the same sign. Its slope is smaller in modulus. On the monotone interval of the sinusoid the difference must therefore have at least three zeros, since its crossing at the point is opposite the crossing forced by the signs at the two extrema. The same zero count is impossible. Taking the projection along the derivative proves the bound. Finally $\Phi'=-2\Im(H'/H)$.

## Exact time prescription

Use a Cartesian field with a common positive time denominator $D(t)$ of degree $k$, position numerator degree at most $n\ge k$, and $t=(1-\cos\theta)/2$. This includes the additive construction of R1998 when $k+1\le n$. Hold the material point and any nonzero material direction $v$ fixed. For a positive time-independent form $g$ the scalar
$$
                 e=\frac{|dX_t v|^2-g[v,v]}{g[v,v]}
$$
has time numerator degree at most $2n$ with denominator $D^2$ up to a constant. Thus take $d=2n$, use $Q=D^2$ in the phase prescription, and put $Ld+1$ points on the half interval including both ends, with phase step $\pi/L$, $L>1$ an integer. The factor is $\sec(\pi/(2L))$. The nodes are common to **all** spatial points, tangent directions and components, with no factor involving the minimum of the Bernstein coefficients. At any fixed time and point, the maximum over $v$ is the largest absolute generalized eigenvalue of $(g_t-g,g)$. One can take the maximizing direction first and apply the scalar bound to this fixed direction. In particular the full operator is tested even if the maximizing direction changes between nodes.

## Spatial extension and a finite test for its conditioning

On each closed latitude cell suppose the two columns of the spatial derivative, multiplied by $D$, have polynomial degree at most $p$ in a rescaled radius and trigonometric degree at most $m$ in angle. Use $g=g_0$. One may rescale either column by a time-independent nonzero scalar before testing both tensors. At a disk center use the regular limit of the two columns in the rotating unit frame. For example the [R1942](R1942-cartesian-displacements-through-the-whole-disk-and-the-actual-shoulder.md) polynomial corrections have exact division by the polar radius in the angular column. For a quintic Hermite position cell away from zero one can use the unscaled angular column, and at the first cell divide by the radius by polynomial division. Analytic nonpolynomial seed terms must also be converted to actual polynomials or controlled separately before using this spatial statement.

Take one constant positive matrix $G$ per cell. Suppose
$$
                aG\le g_0 \le bG,\qquad 0<a\le b .
$$
Write the radius as the affine image of a cosine on $[0,\pi]$. On a grid with covering radii $\rho_r,\rho_q$ in cosine angle and material angle respectively set
$$
              \alpha_r=2p\rho_r\sqrt{b/a},\qquad
              \alpha_q=2m\rho_q\sqrt{b/a}.
$$
If both are below $\pi/2$, multiply the largest grid operator discrepancy by
$$
                   \sec\alpha_r\,\sec\alpha_q\,\sec(\pi/(2L)).
$$
This bounds the error over the entire cell and all times. Indeed in each variable separately the degree bounds are $2p,2m$ and the denominator $g_0[v,v]/G[v,v]$ lies between $a,b$. The uniform derivative rule permits successive application in the two variables despite the dependence of each denominator on the other coordinate. The grid includes the boundaries or uses the reflected grid there. The maximum of the resulting bounds over the cells suffices.

To obtain $a,b$ from the same spatial grid, enclose the extreme generalized eigenvalues of $(g_0,G)$ at the nodes between $s,S$. Put $c=(s+S)/2$ and
$$
             \eta=\frac{S-s}{2}\sec(2p\rho_r)\sec(2m\rho_q).
$$
Apply the constant-denominator case twice to $g_0[v,v]/G[v,v]-c$, assuming both secant arguments are below $\pi/2$. Thus $a=c-\eta$, $b=c+\eta$ work whenever $a>0$. This step simultaneously proves immersion of the initial map. An operator bound below one proves immersion of every later map. A rescaling singular exactly at a polar center is legitimate only if the limiting frame there covers the tangent plane.

The proof is an exact-arithmetic test. In floating calculations, enclosing the node values and phase coverage still matters. This test does not turn a finite bandwidth into evidence of convergence at fixed metric, and does not replace the global normal-tube check.
