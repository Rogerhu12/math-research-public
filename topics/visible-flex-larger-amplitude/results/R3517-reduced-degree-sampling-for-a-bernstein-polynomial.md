# R3517. A reduced-degree sampling bound for a Bernstein polynomial

Let $p(y)=\sum_{k=0}^n b_k\binom nk y^k(1-y)^{n-k}$ with real $|b_k|\le B$. On the circle put $f(t)=p((1-\cos t)/2)$. Let $A$ bound its absolute values on a mesh of covering radius $h$. For any positive integer $d\le n\le2d$ with $dh<\pi/2$,
$$
 \|f\|_\infty\le
 \frac{A+4Bh\sin(dh)\sum_{j=d+1}^n(j-d)
 \sqrt{\binom{2n}{n+j}/\binom{2n}n}}{\cos(dh)}.
$$
The same holds with symmetric matrix controls and operator norms by taking the fixed Rayleigh quotient of R3493.

**Tail bound.** Put $Q_m(i)=[z^m](1-z)^i(1+z)^{2n-i}$. Then
$$
 \sum_{i=0}^{2n}\binom{2n}i Q_m(i)^2=4^n\binom{2n}m.
$$
Indeed with two variables the sum of products of the generating polynomials is $4^n(1+zw)^{2n}$, so take the coefficient of $z^mw^m$. Also
$$
 \sum_{k=0}^n\binom nk^2/\binom{2n}{2k}=4^n/\binom{2n}n
$$
by squaring the generating series $(1-4z)^{-1/2}$ for central binomials. For $z=e^{it}$ use $y=-(1-z)^2/(4z)$ and $1-y=(1+z)^2/(4z)$. The complex coefficient at $j$ is $4^{-n}\sum_k(-1)^k b_k\binom nk Q_{n+j}(2k)$. Weighted Cauchy–Schwarz and the two identities bound its modulus by $B\sqrt{\binom{2n}{n+j}/\binom{2n}n}$.

**Aliasing at an extremum.** Choose sign and origin so $f(0)=M=\|f\|_\infty$. On $a_\ell=\ell\pi/d$ interpolate the values of $f$ by a polynomial $g$ of trigonometric degree at most $d$ with $g'(0)=0$. Use the interpolation identity of R3493 with $M\cos(dt)$ in place of $\cos(dt)$. Its positive weights multiply $M-(-1)^\ell f(a_\ell)\ge0$. Therefore $g(t)\ge M\cos(dt)$ at a nearest sample, orienting the circle so $0\le t\le h$. This uses no bound on $g$ between the interpolation nodes.

For each frequency $d<j\le n$ the cosine interpolant is $\cos((2d-j)t)$ and the sine interpolant matching its original derivative is $-\sin((2d-j)t)+2\sin(dt)$. Summing these replacements gives exactly $g$ because the total derivative is zero. The two remainders are
$$
 2\sin(dt)\big(-\sin((j-d)t),\,\cos((j-d)t)-1\big).
$$
The Euclidean norm is at most $2(j-d)h\sin(dh)$. Multiply by twice the complex coefficient modulus, invariant under translation and reflection, and sum to prove the claim.

**Numerical specialization.** For $n=32,d=22,h=\pi/160$ the first square root is below $.000123$ by $1000^4\binom{64}9<123^2\binom{64}{32}$. Successive ratios are at most $\sqrt{9/56}<.401$. Thus the weighted sum is below $.000123/.599^2<.000343$. Use $h<.019635,\ \sin(22h)<.419,\ \cos(22h)>.908$ by the alternating series. For $B\le352$ the additive numerator term is below $.00398$. The sampled bounds $.5$ and $.625$ then give full bounds $.5551$ and $.6928$ respectively.

This is a certification inequality for an unchanged polynomial. It does not supply a new physical refinement level.
