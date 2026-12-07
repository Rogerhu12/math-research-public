# A quadratic determinant unit and the prime support of the original contact with 1728

Let $E/\mathbf Q$ be non-CM and let $p>37$ be a prime for which its mod $p$ representation lies in a nonsplit Cartan normalizer. Write $K$ for the actual quadratic Cartan field, $\varepsilon$ for its character, $J=j(E)$ and $k=\mathbf Q(\sqrt{J-1728})$. For each fixed $k$ and each $\eta>0$, the following hold for all sufficiently large $p$.

1. If $J$ is an integer and $|J-1728|$ has at most $s$ distinct prime factors, with $s$ fixed, then
$$
 \prod_{\ell\mid J-1728}\log(2\ell)>p^{1/2-\eta}.
 \tag{1}
$$
In particular if $k=\mathbf Q(\sqrt2)$ and $J=1728+2u^2$ is integral, the exponents in $u$ are unrestricted. For fixed $s,C$, an integer $u$ supported on at most $s$ primes of size at most $p^C$ cannot occur. The prime factors in $J$ can vary freely.
2. Let $P^+(r)$ for a nonzero rational number $r$ denote the largest prime dividing its numerator or denominator in lowest terms, with value $1$ for $\pm1$. There is no integrality or support-size hypothesis in
$$
 P^+(J-1728)>(1/2-\eta)\,
 {\log p\,\log\log p\over\log\log\log p}.
 \tag{2}
$$
In particular, for each fixed finite set $S$, the exceptional primes of all curves with $J-1728$ a rational $S$-unit are uniformly bounded, even when $k$ is allowed to vary. In this last statement only finitely many quadratic square classes occur. These conclusions do not assume a bound on the ramification of the cubic part of the two-division field, on the cube-free numerator of $J$, or on the exponents of the primes in $S$.

## The two colors and the weight at the chosen cusp

Suppose first $J$ is integral. We use the original full marking and the Siegel functions $g_a$ as in the [three-color determinant construction](2026-12-07-the-determinant-cubic-units-and-a-near-quadratic-height-for-every-original-quotient.md). Let $\eta_p$ be the Legendre character, $Q$ the anisotropic Cartan norm form on $\mathbf F_p^2$, and use the full products of $g_{(x/p,y/p)}^{12p}$ over the two sets $\eta_p(Q(x,y)/Q(0,1))=\pm1$, omitting the origin. Denote the quotient of the positive product by the negative product by $U$. This choice puts all nonzero vertical vectors in the positive set at the one actual complex cusp used below. Reversing a global labeling replaces $U$ by its inverse. Under the full arithmetic action the two sets are interchanged exactly by the sign character
$$
 \xi=\eta_p(\det)\,\varepsilon^{(1-\eta_p(-1))/2}.
$$
Indeed the norm multiplier of a semilinear element is its determinant times $-1$, and for a Cartan element is its determinant. Thus $U\in L$, the real quadratic field of $\xi$, and the other conjugate is $U^{-1}$. The field is real because complex conjugation has determinant $-1$ and is in the exterior Cartan coset. The character has actual ramification at $p$ because $K$ is unramified there, so $L$ has exactly one place above $p$. All its non-$p$ valuations vanish by integrality of the Siegel unit and its inverse up to a cyclotomic $p$-unit over $\mathbf Z[j]$. At $p$ the valuation is equal to its own negative. Therefore $U$ is an ordinary unit. If $p\equiv1\bmod4$ then $L=\mathbf Q(\sqrt p)$; otherwise its character is the product of those of $\mathbf Q(\sqrt{-p})$ and $K$, and $|\Delta_L|\ll p|\Delta_K|$.

Set $q=e^{2\pi i\tau}$ at the chosen representative in the standard fundamental domain, and $T=-\log|q|$. In the cusp range $h(J)=T+O(1)$. The exact cusp order of the ratio is
$$
 w=6p\sum_{(x,y)\ne0}\eta_p(Q(x,y)/Q(0,1)) B_2(\{x/p\})=p^2-1.
$$
The vertical terms give $(p-1)B_2(0)$. For each nonzero $x$ the sum over $y$ of the sign is $-1$, by completing the nonsingular quadratic square; also $\sum_{x\ne0}B_2(x/p)=-(p-1)/(6p)$. The product of the vertical leading factors is exactly $\prod_{y\ne0}(1-\zeta_p^y)^{12p}=p^{12p}$. The $p$th-root multipliers from the leading exponents cancel in each product: each color is stable under every scalar, so its sum of $xy$ vanishes modulo $p$ on multiplying by a scalar with square different from one. Hence, uniformly over all actual markings, for $T\ge100p\log(2p)$,
$$
 U=p^{12p}q^w(1+O(p^3 e^{-T/p})).
 \tag{3}
$$
This follows by the ordinary Siegel product on each vector, with smallest positive exponent $1/p$, and the geometric series bound on its absolute logarithmic error. The number of vectors is less than $p^2$. For real $J$ in this range the standard $q$ is real, since the local inverse of the rational Laurent series for $j$ in $1/J$ is real.

## The nonzero logarithmic form

The $q$-expansion gives $(J-1728)q=1+O(e^{-T})$. Consider
$$
 Z=U^2\,|J-1728|^{2w}p^{-24p}.
$$
Equation (3) gives $|Z-1|\ll p^3e^{-T/p}$. This remains true for negative $J-1728$ by the square, with the $O(w e^{-T})$ error absorbed in the displayed bound. If $Z=1$, the valuation extending $v_p(p)=1$ gives $w\,v_p(J-1728)=12p$. The integer $w=p^2-1$ is larger than $12p$ for $p>37$, so this is impossible. In particular this step allows $p\mid J-1728$.

Let $\epsilon>1$ be the absolute value, at this embedding, of a fundamental ordinary unit of $L$ and $R=\log\epsilon$. Up to a sign $U=\epsilon^m$ after choosing this generator at the fixed real place. Since quadratic regulators have an absolute positive lower bound, (3) gives $|m|\ll p^2(T+\log(2p))$. Put $b_\ell=v_\ell(|J-1728|)$ and $S=\{\ell:b_\ell>0\}$, $s=|S|$. The other exponents $2w b_\ell$ and $24p$ have the same polynomial bound, because $\log|J-1728|\le T+O(1)$. Apply Matveev's real logarithm bound to the nonzero form in the positive algebraic numbers $\epsilon,p,\ell$ for $\ell\in S$, omitting zero exponents and combining duplicate bases where $p\in S$. In the two-dimensional ambient field, for $n$ logarithms the constant can be taken at most $C^{n+1}(n+1)^5$. The factors for the generators are bounded by $C(1+R)$, $C\log(2p)$, and $C\log(2\ell)$ respectively. Together with (3) this gives, also absorbing bounded $T$ and the preliminary range,
$$
 T\ll p\,Y\log(2pT),\qquad
 Y=C^{s+1}(s+2)^5(1+R)\log(2p)\prod_{\ell\in S}\log(2\ell).
$$
Solving the elementary inequality gives an absolute bound
$$
 1+h(J)\ll p\,Y\log(2pY).
 \tag{4}
$$
The bound retains the exact support at $J-1728$. Its use of the linear forms theorem is the real, multiplicative version of E. M. Matveev, *An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II*, Izvestiya Math. 64 (2000), 1217–1269, [DOI](https://doi.org/10.1070/IM2000v064n06ABEH000314). The real quadratic class number formula and the elementary bound for a primitive quadratic $L(1,\xi)$ give $1+R\ll \sqrt{|\Delta_L|}\log(2|\Delta_L|)$.

## The original first prime

For fixed $k$, [R1318](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) puts every odd prime ramified in $K$ among those ramified in $k$. Thus $K$ ranges through a finite set, and $1+R\ll_k\sqrt p\log(2p)$. The principal CM-lattice period comparison holds for each such $K$ on the original integer point and gives $p^2\ll_k1+h(J)$; see the [varying-field comparison](2026-12-07-mixed-periods-at-the-principal-cm-lattice-for-a-varying-original-cartan-field.md). For $k=\mathbf Q(\sqrt2)$ the two possible fields are $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-2})$, both already covered by [R2061](../results/R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md).

With $s$ fixed, if the product in (1) were $\le p^{1/2-\eta}$ then $Y\ll_{k,s}p^{1-\eta}\log^2(2p)$; (4) contradicts the period bound for sufficiently large $p$. To prove (2) let $y=c\log p\,\log\log p/\log\log\log p$ with fixed $0<c<1/2$. If $P^+(J-1728)\le y$ and $J$ is nonintegral, a pole prime belonging to the denominator of $J-1728$ belongs to the denominator of $J$ as well; every such prime is at least $2p-1$ by the original Tate condition, which is impossible. For integral $J$, $s\le\pi(y)=(1+o(1))y/\log y$, and
$$
 \log\left(C^{s+1}(s+2)^5\prod_{\ell\in S}\log(2\ell)\right)
 \le (1+o(1))\,{y\log\log y\over\log y}
 =(c+o(1))\log p.
$$
Equation (4) would give $h(J)\le p^{3/2+c+o(1)}$, again contradicting $p^2\ll_k1+h(J)$. This proves the rational assertion. In the fixed-$S$ consequence the square classes of $J-1728$ form a finite set, including the possibilities of negative sign and of the rational sign field. No estimate for the largest pole or numerator prime of $J$ itself was used.

The comparison fields have bona fide CM examples with the same two-division sign: $8000=1728+2\cdot56^2$ for discriminant $-8$, and $287496=1728+2\cdot378^2$ for discriminant $-16$. They fall outside the non-CM hypotheses. The restriction in (1) is effective in the displayed logarithmic-form step and applies without a bound on the cube-free part of $J$; it leaves open $\mathbf Q(\sqrt2)$ with unrestricted positive-contact support.


## All varying sign fields

The same argument gives a bound for each original point with both quadratic fields unrestricted. Fix $\eta>0$. For sufficiently large $p$,
$$
 P^+(J-1728)>
 \begin{cases}
 (1-\eta)\log p,&p\equiv1\bmod4,\\
 (1/2-\eta)\log p,&p\equiv3\bmod4 .
 \end{cases}                                                   \tag{5}
$$
To see this assume that all support is $\le c\log p$ with $0<c<1$ in the first row, or $0<c<1/2$ in the second. The pole test already gives integrality. For $D=|\Delta_K|$, the odd ramification inclusion of R1318 gives $D\le8\prod_{q\le c\log p}q\le p^{c+o(1)}$. Exactly as in (2), the contribution $C^{s+1}(s+2)^5\prod_{\ell\in S}\log(2\ell)$ is $p^{o(1)}$ in this shorter range. The actual quadratic field of the unit in (3) gives $h(J)\le p^{3/2+o(1)}$ for $p\equiv1\bmod4$ and $h(J)\le p^{3/2+o(1)}\sqrt D$ for $p\equiv3\bmod4$. The absolute integral lower bound from the principal CM lattice is $1+h(J)\gg p^2/(\sqrt D\log^2(2D))$. The first row would require $D\ge p^{1-o(1)}$, and the second would require $D\ge p^{1/2-o(1)}$. Both contradict the chosen $c$. The constants here do not depend on which Cartan field occurs.
