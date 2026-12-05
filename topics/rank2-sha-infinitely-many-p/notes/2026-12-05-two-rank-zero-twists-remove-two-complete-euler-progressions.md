# A second rank-zero factor preserves the fourth digit and removes two complete prime progressions

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Use $E_{D,\pm}:y^2=x^3\pm D$ for $D=17,2125$. Both curves for $D=2125=5^3\cdot17$ have nonzero central complex $L$-value. The pair contributes a second, locally invertible Hecke quotient to the [original rank-zero construction](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md). We prove that the resulting fixed rational sequence $B_n$ has exactly the original valuation at every sufficiently large nonanomalous ordinary study prime on all the original indices. Its Euler expansion is supported on ideals generated over just the two progressions $19,31\bmod60$. Write $v_p(p)=1$.

## Two central values with rigorous bounds

The original conductors are $10404$ and $41616$. Both global signs are $+1$; the original curves have analytic ranks two and zero, respectively, in the rigorously determined conductor range. The $D=2125$ curves are the twists by the fundamental discriminant $5$. Since $5$ is prime to both old conductors, their conductors are multiplied by $5^2$ and their signs by $\chi_5(-N)=1$. This uses the standard coprime-discriminant conductor and sign formulas, stated together by Radziwiłł and Soundararajan in §1, p. 2. Thus the two new square roots of the conductor are $510$ and $1020$. All bad primes are additive: the curves have $j=0$, so potentially good reduction, and these are precisely the primes $2,3,5,17$ in the conductors. [Cremona data for $+17$](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.10000-19999), [data for $-17$](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.40000-49999), [analytic-rank reliability](https://www.lmfdb.org/EllipticCurve/Q/Reliability), [Radziwiłł–Soundararajan, *Moments and distribution of central L-values of quadratic twists of elliptic curves*](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf).

For a weight-two form of conductor $N$ and sign $+1$, splitting the Mellin integral at $1/\sqrt N$ and applying the functional equation to its lower half gives
$$
 L(E,1)=2\sum_{m\ge1}\frac{a_m}{m}r^m,\qquad r=\exp(-2\pi/\sqrt N).
$$
The coefficient bound $|a_m|\le d(m)\sqrt m\le2m$ bounds the absolute tail past $M$ by $4r^{M+1}/(1-r)$. At a good prime $\ell$ the script counts the quadratic residues of $x^3\pm2125$ to compute the Frobenius trace exactly. At bad primes the trace is zero. The prime-power Hecke recurrence and multiplicativity give all $a_m$ through $M=5000$.

Specifically, the identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ gives rational bounds by consecutive partial sums of the arctangent series. For $0<x<1$ the alternating Taylor polynomials of degrees nine and ten enclose $\exp(-x)$. The code uses the upper bound on $x=2\pi/\sqrt N$ for the lower exponential and the lower bound on $x$ for the upper exponential. It then rounds every power and summand outwards with integer scale $10^{24}$, and includes the full geometric tail. The public run gives the rigorous intervals
$$
 4.69<L(E_{2125,+},1)<4.70,\qquad 2.70<L(E_{2125,-},1)<2.72.
$$
The first figure also agrees with the exact algebraic ratio $L/\Omega^{\rm real}=4$ in Cremona's rank-zero row $260100{\rm ee}1$. Only nonvanishing is needed here. The certificate output SHA-256 is `c9b67ea83fbf961f45056f0fb068b345c91181e5f9622b5dee6534c2c518516a`. [Exact script and parameters](../scripts/verify-2125-signed-central-values.py), [public run 47479209933, job 145545871982](https://github.com/Rogerhu12/math-research-public/actions/runs/47479209933/job/145545871982), [rank-zero row](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.260000-269999).

## Original valuation on the fixed product

For each pair use the frames of the original construction: $\Omega_{D,-}>0$, $\Omega_{D,+}=i\Omega_{D,-}$, $\lambda_+=1$ and $\lambda_-=\sqrt{-3}$ in $K=\mathbf Q(\sqrt{-3})$. In passing from $17$ to $2125$ the two complex lattice generators are divided by $\sqrt5$. The finite CM conductors are multiplied by the ideal $(5)$: over $K$ the character of the quadratic twist by $5$ is ramified of conductor exponent one at the inert prime $(5)$ and is unramified elsewhere, prime to the old conductors. Equivalently, conductor-discriminant and the stable old prime exponents give the same ideals. Thus $f_{D,-}=2 f_{D,+}$ in both pairs using the generators of the cited construction. The simple-pole rational source $g_{D,\pm}$ is obtained there with these conductors and residues. The descent computation is identical because the new period scaling is positive real and the new conductor scaling is rational. Writing $b_{D,\pm,n}=[w^{6n}]g_{D,\pm}$, set
$$
 A_{D,n}=-2(-64)^n b_{D,+,n}/b_{D,-,n},\qquad
 B_n=3 A_{17,n}A_{2125,n}\in\mathbf Q .
$$
For $k=6n+1$, each $\sqrt3 A_{D,n}$ is exactly the corresponding quotient of the two imprimitive Hecke values of weight $k$ at $k$, with the same omitted Euler primes in the numerator and denominator.

For each sufficiently large $p\equiv1\bmod6$, set $e=p-1$, $h=e/6$, and take the same connected place of $K$ for all four curves. The $p$-adic multiplicative formal periods within each sign pair may be chosen with the ratio $1/i$ over the completed unramified coefficients. At $N=le$, $l\ge1$, the [original local comparison](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) reads, for each $D$,
$$
 A_{D,N/6}=-2\cdot2^N\,\frac{M_{D,+}(N)}{M_{D,-}(N)}
       \frac{1-\pi_{D,-}^{N+1}/p}{1-\pi_{D,+}^{N+1}/p}.
$$
Both Euler factors are units. For the two new curves the constant of the bounded central tame Mellin measure is
$$
 M_{D,\pm}(0)=6\lambda_\pm f_{D,\pm}
   \frac{L(E_{D,\pm},1)}{\Omega_{D,\pm}}(1-\bar\pi_{D,\pm}^{-1}),\qquad D=2125.
$$
The two complex ratios appearing here are nonzero algebraic numbers independent of $p$. For clarity, modular parametrization gives $L(E,1)/\Omega^{\rm real}\in\mathbf Q$: a multiple of the modular-symbol path between the two cusps maps to a period, by the cuspidal torsion theorem, and the path integral is real. The real primitive period is $\Omega_{D,-}$ for the negative curve and $\sqrt3\Omega_{D,-}$ for the positive curve, since its lattice is $i\Omega_{D,-}\mathcal O_K$ and the curve has one real component. Thus using $\Omega_{D,+}$ changes the real normalization by $-\sqrt{-3}$. See also the algebraic normalization and interpolation in Coates–Liang–Sujatha, Proposition 2.4 and (28). [Primary CM interpolation](https://arxiv.org/pdf/0901.3832).

Outside a fixed finite set the fixed factors are units. The remaining Euler factor at zero is a unit unless the corresponding curve is anomalous. For each of the three rank-zero curves ($E_{17,-}, E_{2125,+}, E_{2125,-}$), and outside small primes, anomaly gives trace exactly one by the Hasse bound. There are $O(\sqrt X)$ such split primes through $X$, by counting elements on the fixed line $\pi+\bar\pi=1$ in the Eisenstein lattice for each curve. Boundedness of the measures gives $M_{2125,\pm}(s)\equiv M_{2125,\pm}(0)\pmod p$ for every $s\in\mathbf Z_p$, since $\langle x\rangle^s\equiv1\pmod p$. Hence on every remaining prime $A_{2125,lh}$ is a unit for every $l\ge1$, and
$$
 v_p(B_{lh})=v_p(A_{17,lh}).
$$
In particular $v_p(B_h)$ is the original CLS valuation for $E_{17,+}$. If the whole usual $\Sha(E_{17,+}/\mathbf Q)[p^\infty]$ is infinite, the original bound gives $v_p(B_{lh})\ge4(1+v_p(l))$ for every $l\ge1$.

## Cancellation of complete Euler factors

Write $\eta(a)=(-4/Na)$ and $\xi(a)=(5/Na)$ on ideals prime to the conductors. The former twists the two signs of each pair, and the latter twists the $17$ pair to the $2125$ pair. For a prime ideal $\mathfrak l$ let $X=\psi_{17,-}(\mathfrak l)^{-k}$, with $k=6n+1$ odd. At $\eta=1$ both quotients contribute one. At $\eta=-1$ their combined factor is
$$
 F(X)F(\xi(\mathfrak l)X),\qquad F(X)=\frac{1-X}{1+X}.
$$
When $\xi=-1$ this is identically one. When $\xi=1$ it is $F(X)^2$. At the additional omitted prime $(5)$, the $17$ pair alone is present and its factor is one since $N(5)=25$ and $\eta((5))=1$. The other omitted primes are shared. Consequently the only surviving rational primes are split in $K$, equal to $7\bmod12$, and congruent to $1$ or $4\bmod5$. These are exactly $19,31\bmod60$, and both prime ideals over each survive.

The identity
$$
 F(X)^2=1+\sum_{j\ge1}4j(-1)^jX^j
$$
gives a nonzero local coefficient at every positive multiplicity. Let $\mathcal T$ be the monoid generated by the surviving prime ideals, and let $v(a)$ be the multiplicative coefficient given by these prime-power values. The exact expansion is
$$
 B_{4n}=\sum_{a\in\mathcal T}\frac{v(a)}{\psi_{17,-}(a)}
         \big(\psi_{17,-}(a)^{-24}\big)^n .
$$
Distinct ideals have distinct nodes, all weights are nonzero, and the series is absolutely convergent after shifting by one. With two split ideals over each rational prime and two residue classes among $\varphi(60)=16$, the bound of the original construction improves to
$$
 \#\{a\in\mathcal T:Na\le X\}\ll X(\log X)^{-3/4}.
$$
Indeed the partial Euler product for the ideal count at one is $O((\log X)^{1/4})$ by fixed-progression Mertens; logarithmically differentiating the counting Dirichlet series and applying Chebyshev's bound gives $\sum_{n\le X}F_0(n)\log n\ll X(\log X)^{1/4}$, where $F_0(n)$ counts ideals of norm $n$. Splitting at $\sqrt X$ as in the original proof gives the claim. Ordered by increasing norm, the nodes satisfy $|x_j|\ll j^{-12}(\log(2j))^{-9}$. The squared Vandermonde argument for the fixed scalar Hankel determinant therefore gives, for each fixed $u\ge1$,
$$
 \log|\det[B_{4(u+i+j)}]_{0\le i,j<s}|
 \le-12s^2\log s-9s^2\log\log s+O_u(s^2).
$$
The infinitely many distinct true poles give arbitrarily large nonzero principal sizes by the [Hankel recurrence argument](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md). For a projective evaluation matrix the single Vandermonde gives coefficients $-6$ and $-9/2$ instead; the fixed spectral minor construction uses, for example, a prime ideal above $19$.

## Cost of using original derivatives

The projective row now uses the product $b_{17,-,4n}b_{2125,-,4n}$ and the product $b_{17,+,4n}b_{2125,+,4n}$ with the displayed elementary scalars. Thus it still avoids inversion of a moving rank-zero derivative. However for $N=24n$ either product of Taylor coefficients equals a product of two actual $N$th derivatives divided by $(N!)^2$. Clearing each source separately at a good prime gives the row cost of two factorials. If the two bounded unit measures are convolved on the multiplicative group, their $N$th moments multiply. Passing from that derivative-moment product to a single $N!$ Taylor normalization restores a factor $N!$ on the archimedean side relative to the displayed Taylor products. The two-dimensional node lattice of the product and the improved logarithmic sparsity do not remove this arithmetic cost. No upper bound on the scalar Hankel denominators or net determinant inequality sufficient for infinitely many study primes has been proved.
