# R487. An exact smooth rotational metric with two simple turning circles for the threefold branch

The table in the [exact input](../notes/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json) defines a smooth rotational metric on a sphere. From its south pole to its north pole its Gaussian curvature has signs $+,-,+$ and precisely two simple zeros. The full control interval $[.133,1.568]$ is strictly inside the negative band. A local correction in the definition is essential. Omitting it gives strictly negative curvature already at $T=.02732$, before the first specified simple zero. All sign bounds below apply to the continuum of latitudes.

## Exact metric

Use conformal time $T$, the intrinsic material angle $\theta$ of period $2\pi$, and
$$
g=w(T)^2(dT^2+d\theta^2),\quad u=(\log w)',\quad k=Kw^2=-u'.
$$
$T=0$ labels the southern join $w=1$. Read each hexadecimal string for a knot as the exact rational represented by its IEEE-754 binary64 bits. The four entries are $T_i,u_i,u_i',d_i$, $0\le i\le60$. On each pair of adjacent knots let $p_i$ be the unique cubic Hermite polynomial with those exact values and derivatives. The optional stored power coefficients describe the historical floating approximation. The mathematical polynomials are derived from the knot data.

Write $H(s)=1/(1+\exp(1/s-1/(1-s)))$ on $0<s<1$, extended by $0$ on the left and $1$ on the right. Blending $L,R$ across $[a,b]$ means $(1-H((T-a)/(b-a)))L+H((T-a)/(b-a))R$. At an ordinary internal knot blend the two cubics across $[T_i-d_i,T_i+d_i]$. At $i=28$ continue the left cubic through the knot and blend to the right one on $[T_{28}+d_{28}/5,T_{28}+d_{28}]$. The input intervals do not overlap.

Put $h_s=499/500$ and $b_s=\operatorname{arctanh}\sqrt{1-h_s^2}$. The southern cap has $u_s=\tanh(b_s-T)$, $w_s=1/(h_s\cosh(b_s-T))$. Blend $u_s$ into $p_0$ on $[0,d_0]$. At the northern end set $s=T-T_{60}$ and
$$
Y(s)=.835/2+(1-.835/2)\cosh(2s)+.75\sinh(2s),\qquad x=Y^{-1/2}.
$$
Blend $p_{59}$ into $u_n=x'/x$ on $[T_{60}-d_{60},T_{60}]$, then use $u_n$ for $T\ge T_{60}$. Subtract $a\exp(4-1/(z(1-z)))$, $z=(T-A)/(B-A)$, on $A<T<B$, using the three input dyadics $(A,B,a)$ labelled `bump`. The resulting function is $u_0$.

Finally define the compactly supported function
$$
g_r(T)=11\cdot10^{-11}
 \exp\!\left(1-\frac1{1-s_r^2}\right),\qquad s_r=(T-.02732)/.001,\qquad |s_r|<1,
$$
extended by zero. On the bridge put $\log w=\int_0^T u_0(t)\,dt+g_r(T)$. Continue by the caps just specified, with $w_n=W x$ and $W=\exp\int_0^{T_{60}}u_0$. Thus $u=u_0+g_r'$, $k=-u_0'-g_r''$ on the bridge. The entire metric outside $[.02632,.02832]$ agrees exactly with its uncorrected counterpart, including radial scale and both polar germs. Every cutoff is flat at the endpoints. On the southern cap $k=\operatorname{sech}^2(b_s-T)>0$. On the northern cap $k=.835x^2-.795x^4>0$ for $0<x\le1$. Moreover $u^2=1-.835x^2+.3975x^4$ there. Thus both polar germs have the correct unit radial slope and a smooth analytic metric in the squared physical radius. Adding the two poles gives a smooth sphere.

## Exact curvature bounds

With the correction included, the first entire joining layer $[0,d_0]$ has $k>.0001500$. The first zero is in $T\in(.0396513,.0396514)$, with $-21< k'<-20$ throughout that bracket. The second zero is exactly $T_{28}$, dyadic `3ff99629d71f39e1`, with $2.2<k'<2.4$ on $|T-T_{28}|\le.0001$. The conformal clock $\tau$ used in the truncated global equations starts at the southern artificial cut $w=e^{-4}$, so
$$
\tau=T+\operatorname{arcosh}(e^4/h_s)-b_s .
$$
The offset is approximately $4.63176731631$. The first $\tau$ is therefore approximately $4.6714187$, the second approximately $6.23092831210$. The interval result, including parameter identities, is in the $T$ clock.

Throughout $[.133,1.568]$ one has $-k>.01519$. In particular a log-radius perturbation $\lambda h(T)$ supported there, with $|\lambda|\le.000103$ and $\|h''\|_\infty\le43$, preserves $-k>.01076$ on its support and leaves both turning germs exactly unchanged. Without $g_r$ the actual value of $k(.02732)$ lies between $-.000027$ and $-.000026$.

### Reproducible proof

The [integer certificate](../notes/2026-12-06-e68bc6c3-amplitude-frozen-conformal-turning-certificate.mjs) performs directed arithmetic with denominator $2^{128}$. Each rational division rounds down and up, the square operation handles intervals crossing zero, and square roots use integer Newton iteration. For $0\le x\le96$ enclose $\exp(x/256)$ by the Taylor sum through degree 33, adding twice the final term to the upper endpoint, and square eight times. The omitted terms have successive ratio at most $.375/34$. Use reciprocals at negative arguments. For $x\le-96$, the interval $[0,2^{-128}]$ suffices since $e^{3/4}>2$.

The flat switch obeys $H'=H(1-H)(s^{-2}+(1-s)^{-2})$. For $s\le1/32$ one has $H\le3e^{-32}<5\cdot10^{-14}$ and $H'\le3(32^2+2)e^{-32}<5\cdot10^{-11}$, by monotonicity of $y^2e^{-y}$ for $y\ge32$. Reflect this bound near 1. The fallback $0\le H'\le8$ holds on $[1/4,3/4]$ by the derivative formula. For $0<s\le1/4$, use $H\le4e^{-1/s}$ with the same monotonicity starting at $4$, and reflect on the right. In a blending interval the certificate bounds $R-L$ at the midpoint and adds $(T-T_m)$ times the interval for $R'-L'$. This avoids subtracting broad intervals with nearly equal endpoint jets.

For the repair put $y=1/(1-s_r^2)$. Its second derivative equals $.00011 e^{1-y}(4y^4-12y^3+6y^2)$. Since $y^je^{1-y}$ attains its maximum on $y\ge1$ at $j$, the absolute factor is at most $4\cdot4^4 e^{-3}+12\cdot3^3 e^{-2}+6\cdot2^2 e^{-1}<221$. This proves the fallback $|g_r''|<.03$. At $|s_r|\ge.99$ inside the support, $y>50$ gives absolute factor below $10^{-12}$ by monotonicity from 50. For the later adjustment window, $|\partial_T \exp(4-1/(z(1-z)))|\le16/(B-A)$ follows from $\sup_{y\ge4}y^2e^{4-y}=16$.

The code splits each of the 60 cubic panels at its exact smoothing boundaries, the first bracket endpoints and the second root's analytic neighborhood. It accepts each subinterval only on a strict outward sign bound for $u'$, with the stronger thresholds for the southern layer and the control interval. In the two isolated root windows it checks cubic endpoint signs and the second derivative directly. At knot 28 the stored first derivative is exactly zero and the same left cubic spans both sides. The repair support lies in the initial blend, and the late adjustment window is bounded on every intersecting interval. Together with the exact cap formulas this covers all real $T$. The [receipt](../notes/2026-12-06-e68bc6c3-amplitude-frozen-conformal-turning-receipt.json) records 182 initial subregions and 1784 passing leaves, maximum depth 20. Its integer lower endpoints divided by $2^{128}$ exceed $.00015006$ and $.0151981$ for the two strengthened sign checks. For reproduction run `node 2026-12-06-e68bc6c3-amplitude-frozen-conformal-turning-certificate.mjs` alongside the data.

## Physical controls and the global problem

The [evaluation interface](../notes/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs) additionally exposes a genuine amplitude parameter. Construct the two companion $u_\pm$ from their own exact knot tables with the same blending rules. Put
$$
 c_1=16384\,H\!\left(\frac{T-1/64}{1/16-1/64}\right)
 \left(1-H\!\left(\frac{T-2}{17/8-2}\right)\right)(u_+-u_-).
$$
Add $\eta\int_0^T c_1$ to $\log w$. This leaves the southern cap fixed and rescales the northern cap by the exact factor $\exp(\eta\int c_1)$. It supplies the exact derivatives $(\partial_\eta\log w,\partial_\eta u,\partial_\eta k)=(\int c_1,c_1,-c_1')$. An independent compact log-radius control adds $\lambda h$ directly. The definition of $\log w$ uses exact real integrals. The callable split Gauss quadrature and the mesh wrapper are floating evaluators for that definition. The certificate proves the two-root result at $\eta=0$ with the permitted $\lambda$ bounds above.

The metric is an input for the threefold global Gauss and Codazzi equations. A closed isometric Euclidean embedding carrying a fixed open grip, and its quantitative Hausdorff displacement and reach, require the full nonlinear closure and geometry estimates on the same object.

## Simultaneous physical amplitude and phase controls

For every $|\eta|\le10^{-5}$, $|\lambda|\le.000103$, with the phase column supported on $[.133,1.568]$ and $\|h''\|_\infty\le43$, the modified metric still has precisely two simple curvature zeros. The first now belongs to $(.0395513,.0397514)$, with $-20.659<k'<-20.415$ throughout that window. The second belongs to $(T_{28}-.0001,T_{28}+.0001)$, with $2.2587<k'<2.2882$ there. On the entire phase support interval $-k>.0095978$. The original sharper root location and the exact knot identity apply at $\eta=0$.

The [joint certificate](../notes/2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs) intersects each time box with the actual blend and polynomial boundaries separately for the two companion charts. It takes their first or second jets at the **same physical time**. For the two cutoff factors write their product as $\chi$. The exact amplitude column is $c_1=16384\chi(u_+-u_-)$. Evaluating the product rule for $c_1'$ encloses the true $k=-u'_0-g_r''-\eta c_1'-\lambda h''$. Bounding the last term by $.004429$ on its support suffices. Both root windows lie in actual unblended cubic parts of all three charts. There the second-jet product rule gives $c_1''$ and hence bounds the derivative of $k$, with the first taper's nonzero second derivative included. The [joint receipt](../notes/2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-receipt.json) records 1358 accepted outward 128-bit leaves, the signs at all four window endpoints, and both derivative brackets.

There is also an absolute bound throughout the sphere
$$
 \left|\int_0^T c_1(t)\,dt\right|<1.234,\qquad
 -1.234<\int_0^{T_{60}}c_1(t)\,dt<-1.146 .
$$
The [primitive certificate](../notes/2026-12-06-e68bc6c3-amplitude-two-control-log-radius-primitive.mjs) bounds the companion difference at the midpoint of every interval, then adds its interval first derivative multiplied by the signed displacement from the midpoint. It evaluates the late flat adjustment, includes the taper factors, and sums signed integral intervals in chronological order. Including each partial summand bounds the primitive at every intervening time as well. The [primitive receipt](../notes/2026-12-06-e68bc6c3-amplitude-two-control-log-radius-primitive-receipt.json) records 8359 leaves and a whole-path upper bound below $1.23308$. In particular $\|h\|_\infty\le1$ gives $|\log(w/w_*)|\le1.234|\eta|+|\lambda|$. This compares any selected physical amplitude and phase pair to the first-derivative metric tolerance in R489.
