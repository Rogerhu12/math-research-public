# Put the true finite Jost heights on both entire angular root profiles

At the original rotation lock, let $\chi(s)$ be one through $.16$, linear down to zero at $.24$ and zero afterwards. Use it in both inward clocks. The two intervals are disjoint since $\Omega=\pi/S<4.59$. Replace each half-line kernel in the [combined inverse](R634-the-two-root-all-angle-signed-reference-inverse.md) by the true finite Jost kernel with this cutoff. In the physical integral before rescaling, this means
$$
 s^{-2/3}\{2A(3m s)L(3n s)-D_A(3m s,3n s)\}
 \longmapsto
 \chi(s)s^{-2/3}\{2A_m^{\rm true}(s)L_n^{\rm true}(s)-D_A(3m s,3n s)\} . \tag{1}
$$
The true $L,P$ are the same two real parts now formed from the actual cosecant outgoing solution normalized to plane carrier one. The exact Wronskians are retained outside the integral. With this change the signed relative real part remains **greater than .226** on every mask starting at 355, with raw inverse **less than 7.575**. The result includes the actual angular root functions, pure term at the roots, full directional body, and reflected waves of these two cut profiles with their exact finite-clock shapes.

## 1. A common probability space

Write $\nu=1/6$, $x=\Omega s$, $\kappa=3j/\Omega>232$ and let $r$ have the unit-rate gamma law of shape $1-\nu$. Put $y=r/(2\kappa)$,
$$
 \ell=(2y/(e^{2y}-1))^\nu,\quad M=\mathbb E\ell,\quad
 A=\sinh(2y)/(2y),\quad B=(\sinh y/y)^2.
$$
The amplitude of the exact outgoing height after division by $e^{3ijs}$ is
$$
 a_\kappa(s)=M^{-1}\mathbb E(A+iB y\cot x)^{-\nu}. \tag{2}
$$
Indeed in the [original hypergeometric solution](../notes/2026-12-10-e68bc6c3-R634-both-mixed-robin-root-means-on-the-retained-list.md) Euler integration uses $t\sim{\rm Beta}(\kappa+\nu,1-\nu)$, with integrand
$[1+(1-t)(-1+i\cot x)/2]^{-\nu}$. Set $t=e^{-r/\kappa}$. The density relative to the gamma law is $\ell/M$, and multiplication of $\ell$ into the integrand gives exactly (2). No estimate on total variation between different probability laws is needed. The Bessel amplitude from R624 is $\mathbb E(1+iy/x)^{-\nu}$, since $y/x=r/(2\cdot3js)$.

For $z\ge0$ the series comparison $\sinh z/z\le e^{z^2/6}$ follows by successive coefficient ratios. Thus
$$
 1-M\le\nu\mathbb E(y+y^2/6),\qquad
 0\le\log B\le\log A\le 2y^2/3 .
$$
The middle inequality uses $y\coth y\ge1$. Interpolate the real and imaginary summands in (2) as $A^u+iB^u y\cot x$, $0\le u\le1$. Its modulus is at least one and its logarithmic derivative in $u$ has modulus at most $\log A$ by orthogonality. The change of the power therefore costs at most $2\nu y^2/3$. The remaining change from $\cot x$ to $1/x$ costs at most $\nu y\cdot .406x$: indeed $(1/x-\cot x)/x=\sum_{n\ge1}2/(\pi^2 n^2-x^2)$ increases up to $4/\pi^2$ at $\pi/2$.

With $\mathbb Ey=5/(12\kappa)$ and $\mathbb Ey^2=55/(144\kappa^2)$, we have $M>.99969$, and on the entire support of (1),
$$
 |a_\kappa-a_B|\le
 \frac{\nu}{M}\left[(1+.406x)\mathbb Ey+\frac56\mathbb Ey^2\right]
 <\frac{.107+.20s}{j}. \tag{3}
$$
This estimates the actual complex amplitude, so it passes to either of the real waves and also to the normalized right height $\sin N_j L+\cos N_jP$, a real part with a single phase of modulus one. There is no sum-of-two loss for that combination.

## 2. The removed part and the combined form

Write $a=.16$, $b=.24$, $D_j=j$, $C=64.32$, which exceeds the sum of the multiplication norms of both complete coefficients. Both Wronskian prefactors together cost at most $1/3$. Split the removed Bessel tail into its difference from the plane product and its remaining reflected plane. In the former use $|a_B-1|\le5/(216js)$ and $|a_B|\le1$. Split each change of product into the two single changes. In the latter keep the full oscillation.

For the change on the support of $\chi$ and the non-plane tail together, (3) bounds the absolute signed quadratic charge by $K\|v\|\|D^{-1}v\|$, where
$$
 K\le\frac{2C}{3}\left[
 (2+.155/355)\,3 b^{1/3}(.107+.05b)
 +2\frac5{216}\frac32 a^{-2/3}\right]<29.16 .
$$
Here $b^{1/3}<.62145$ and $a^{-2/3}<3.394$. The first term integrates $s^{-2/3}(.107+.20s)$, the second $s^{-5/3}$. Absolute values are applied to products of operator norms at each time, never to the entries of the angular multiplier.

The reflected plane term has scalar amplitude $f=(1-\chi)s^{-2/3}$ and frequency $3(m+n)$. Integrate twice, retaining both jumps of $f'$ at $a,b$:
$$
 \|f''\|_{\rm TV}\le 2a^{-2/3}/(b-a)+2a^{-5/3}.
$$
Indeed the two derivative jumps cost at most the first term; the two ordinary product derivatives and the tail second derivative cost respectively $(4/3)a^{-5/3}$ and $(2/3)a^{-5/3}$. There is no boundary at zero or infinity. The entrywise factor $[3(m+n)]^{-2}$ costs at most $(6\cdot355)^{-2}$ by its Laplace integral $\int_0^\infty t e^{-3mt}e^{-3nt}dt$. Oscillatory and endpoint phase factors on either side are diagonal unitaries; the reflected cosine uses the half-sum, including the two Robin phases. Thus this entire term costs
$$
 (C/3)\|f''\|_{\rm TV}/(6\cdot355)^2 <.00061
$$
in operator norm on every mask. This argument also justifies the integral for arbitrary angular multipliers by testing finitely supported vectors first.

The combined unweighted error is less than $.00061+29.16/355<.08276$. For the relative test keep the distribution in order: in (2) of the combined inverse add the one diagonal debit
$$
 .00061+14.58(.00043+1/(.00043j^2)).
$$
It is below $.275930$ and $.008901$ respectively on the two bands starting at 355 and 4096. Repeating the same convex endpoint check, the four relative debits are less than $.75381,.74806,.77392,.06419$. The same invertibility and Schur proof now applies with $.226$ and $1/(.58427\cdot.226)<7.575$. A further physical perturbation may be priced in this same form with these debits, including both directions across the bands.

Equation (1) is a prescribed comparison on the actual finite cylinder. Outside the root limits the physical density need not equal these cut profiles. For an actual first insertion the residual density has to be used against the true products minus the directional plane contribution already assigned; the other angular quadrant, subsequent propagation and true boundary responses must be included as appropriate. This result does not extrapolate the small true material collar to a constant-coefficient physical collar of size $.24$.
