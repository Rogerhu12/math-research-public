# The two fixed rank-zero factors on the original Taylor matrix

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Let $E_{D,\pm}:y^2=x^3\pm D$ for $D=17,2125$. Use the rational coefficients, periods, characters, and certified rank-zero inputs of the [two-twist construction](2026-12-05-two-rank-zero-twists-remove-two-complete-euler-progressions.md). Set
$$
 R_n=b_{17,-,4n}b_{2125,-,4n},\qquad
 P_n=12(-64)^{8n}b_{17,+,4n}b_{2125,+,4n}\quad(n\ge1).
$$
Then $P_n/R_n=B_{4n}$ is the complete original quotient multiplied by a fixed rank-zero unit on all the ordinary central indices away from the sparse anomalous set. The integers used below begin at $u\ge1$. Take the $2d$ consecutive rows $0\le i<2d$ and two copies of the $d$ columns $0\le j<d$, with rational entries
$$
 H_{i,(j,\pm)}=(R\pm P)_{u+i+j}.
$$
These sums and differences are invertible column combinations of the numerator and denominator blocks away from $2$.

## Exact ideal supports

Write $\psi=\psi_{17,-}$, $\eta(a)=(-4/Na)$, and $\xi(a)=(5/Na)$, extending $\xi$ by zero on multiples of the prime above $5$. All ideal sums below are over integral ideals of $K=\mathbf Q(\sqrt{-3})$ prime to the original conductor. Put
$$
 d_\xi(a)=\sum_{b\mid a}\xi(b),\quad
 x_a=\psi(a)^{-24},\quad
 L_0=(f_{17,-}/\Omega_{17,-})(f_{2125,-}/\Omega_{2125,-}),\quad
 c_0=36\lambda_-^2L_0 .
$$
The two products of absolutely convergent critical Hecke series in [the original frames](2026-12-05-a-rank-zero-denominator-and-a-sparse-euler-product-for-e17.md) give
$$
 R_n=c_0L_0^{24n}\sum_a \frac{d_\xi(a)}{\psi(a)}x_a^n,\qquad
 P_n=c_0L_0^{24n}\sum_a \frac{\eta(a)d_\xi(a)}{\psi(a)}x_a^n.
$$
Indeed the weight is $24n+1$, an odd number. Multiplying the two series for the negative curves gives the divisor sum. Twisting both by $\eta$ multiplies its coefficient by $\eta(a)$. The exact period conversion in both sign pairs gives the stated factor $12(-64)^{8n}$, and the prime above $5$ occurs only in the untwisted series. Distinct ideals give distinct nodes since $(\psi(a))=a$.

For $\xi(\mathfrak l)=1,-1,0$, respectively, the coefficient at $\mathfrak l^v$ is $v+1$, the indicator of $2\mid v$, or $1$. Thus the support $\mathcal U$ consists of the ideals having even exponent at every prime with $\xi=-1$. The two columns use the disjoint parts $\mathcal U_\pm=\{a\in\mathcal U:\eta(a)=\pm1\}$. Both are infinite. In particular primes above $19\bmod60$ and those above $1\bmod60$ occur in the two different parts. The first possible norm in the negative part is $19$: some $\eta=-1$ prime must have odd multiplicity, and such a prime must lie over a rational prime $19$ or $31\bmod60$. Both primes above $19$ have nonzero coefficient.

Let $U(X)=\#\{a\in\mathcal U:Na\le X\}$. Then
$$
 U(X)\ll X/(\log X)^{1/2}.
$$
Here the unrestricted prime ideals of rational-prime norm occur over rational primes split in both $K$ and $\mathbf Q(\sqrt5)$, with rational Dirichlet density $1/4$ and two prime ideals at each. Progression Mertens gives their partial Euler product at one $O((\log X)^{1/2})$. All even-power Euler factors and prime ideals of residue degree two contribute a bounded factor. For completeness the logarithmic derivative of the support counting series has nonnegative coefficients on allowed prime powers, bounded by twice the ordinary ideal von Mangoldt weights. Their summatory function is $O(X)$ by Chebyshev. Convolution gives $\sum_{Na\le X,\,a\in\mathcal U}\log Na\ll X\sum_{Na\le X,\,a\in\mathcal U}1/Na\ll X\sqrt{\log X}$. Split the count at $\sqrt X$ using the elementary $O(X)$ ideal count. This proves the displayed estimate. In order of increasing norm, in the full union or in either individual set, $|x_{a_j}|\ll j^{-12}(\log(2j))^{-6}$. The absolute weights after a shift by one are summable since $d_\xi(a)$ is at most the number of ideal divisors.

## Consecutive determinants and their archimedean size

Factor $L_0^{24(u+i)}$ from row $i$, $L_0^{24j}$ from each column, and the remaining fixed constants as appropriate. Apply Cauchy–Binet to the $2d$ union nodes in the row matrix and then to each sign separately in the column matrix. The expansion has one Vandermonde of size $2d$ and one Vandermonde of size $d$ on each of the two disjoint subfamilies. For nodes arranged by decreasing modulus, each factor $|x_i-x_j|$ for $i<j$ is at most $2|x_i|$. Reserve one power of every node for absolute summability of the independent weights. The remaining $u-1$ powers of all $2d$ nodes can be bounded by the product of the first $2d$ moduli to the same exponent. The elementary sums of $(t-i)\log i$ and $(t-i)\log\log(2i)$ for $1\le i\le t$ are respectively $\frac12t^2\log t+O(t^2)$ and $\frac12t^2\log\log(2t)+O(t^2)$. The corresponding unweighted sums are $t\log t+O(t)$ and $t\log\log(2t)+O(t)$. We obtain
$$
 \log|\det H|\le -(36d^2+24du)\log d
 -(18d^2+12du)\log\log(2d)+O(d^2+du)
 \qquad(d\ge2).
$$
This includes the fixed period factors, with constants depending on the fixed curves.

For each fixed $d$, nonzero consecutive determinants occur at arbitrarily large $u$ with bounded gaps depending on $d$. Work in the ideal Dirichlet ring and its difference field, with $\sigma([a])=x_a[a]$. The proof in the [projective Euler matrix](2026-12-05-a-projective-euler-matrix-for-the-original-rank-two-curve.md) gives fixed field $\mathbf C$ and nonzero difference determinant for constant-linearly-independent columns. It applies on all conductor-prime ideals with the same norm and lexicographic refinement. On either sign support, a constant relation between these $2d$ columns is the vanishing of the corresponding polynomial of degree $<d$ at infinitely many distinct $x_a$. Both polynomials vanish identically, so the formal difference determinant is nonzero. Its least nonzero norm shell has distinct node phases, and the tail after division by that shell decays geometrically as $u$ tends to infinity. The Vandermonde of these finitely many phases gives the claimed bounded gaps as in the linked proof. No uniform bound on the first such $u$ relative to $d$ follows.

## The minimum cost of integer row and column clearings

Fix $C>0$ and $1\le u\le Cd$. For positive integers $r_i,s_{j,\pm}$ making all $r_i s_{j,\pm}H_{i,(j,\pm)}$ integral, let $D$ be the least possible product of the $2d$ row and $2d$ column factors. Define
$$
 a_i=24(u+i),\qquad b_j=24j,\qquad
 T=\sum_i a_i+2\sum_j b_j=24(3d^2-2d+2du).
$$
We claim
$$
 \log D=T\log d+O_C(d^2).
$$

For the upper bound, away from a fixed finite set the elliptic functions and invariant derivations are integral on a formal neighborhood of the good origin. At a good inert rational prime $q$, the reductions of these CM curves are supersingular. The $q$-fold iterate of an invariant derivation is the Hasse scalar times the invariant derivation in characteristic $q$, hence vanishes here. Consequently $D_E^q/q$ preserves the integral formal power series ring, and $v_q(D_E^N g(O))\ge\lfloor N/q\rfloor$. For either product with total index $N=24n$, the remaining denominator at inert $q$ has exponent at most $2\sum_{k\ge2}\lfloor N/q^k\rfloor$. One integer of logarithm $O(N_{\max})$ suffices for every inert prime and every $N\le N_{\max}=24(u+3d-2)$, by convergence of $\sum_q\log q/(q(q-1))$. At the finitely many excluded primes an exponential clearing $c^{O(N_{\max})}$ suffices. For example fix an integral local parameter at the origin. The expansions of each fixed rational function and the coefficient of each invariant derivation converge on a positive-radius disk, with rational coefficients. After rescaling the parameter by a fixed prime power, all coefficients are integral up to a common fixed factor, and differentiation preserves integral power series. Each of $N$ applications therefore loses only a fixed power of the prime; division by $N!$ also costs $O(N)$. The fixed rational scalar in $P_n$ has the same type of bound.

At all remaining split primes the raw powers multiplied by $(N!)^2$ are integral. Denote the split-prime part of an integer $m$ by $m_{\rm sp}$. Use $(a_i!)_{\rm sp}^2$ and $(b_j!)_{\rm sp}^2$ as row and column factors. Since $\binom{a_i+b_j}{a_i}$ divides $\operatorname{lcm}(1,\ldots,N_{\max})$ by the carry formula, an extra factor of this least common multiple squared in each row suffices. Incorporating the inert and fixed primes likewise once per row costs $O_C(d^2)$ in the logarithm. Progression Mertens and Legendre give
$$
 \sum_{q\ {\rm split}}v_q(m!)\log q=\tfrac12m\log(2m)+O(m)
$$
for $m\ge1$. Summing over rows and columns gives the upper bound $T\log d+O_C(d^2)$; individual $m=0$ factors equal one.

Conversely fix a large ordinary nonanomalous split $q\le d$, and let $h'=(q-1)/\gcd(24,q-1)$. Whenever $u+i+j\equiv0\bmod h'$, the exact rank-zero Mellin unit theorem in the two-twist construction says that $(N!)^2R_{N/24}$ is a $q$-unit. The original positive curve has vanishing central constant, so its bounded Mellin transform at every positive multiple of $q-1$ is in $q$; the other positive factor is integral there. Therefore $(N!)^2P_{N/24}\equiv0\bmod q$ and **both** normalized sign entries are units. This baseline uses only the original positive rank, without hypothesizing an infinite primary group.

Match row residues $i\bmod h'$ to the two copies of column residues $j\equiv-u-i\bmod h'$. Each class has $\lfloor 2d/h'\rfloor$ or $\lceil2d/h'\rceil$ rows and twice $\lfloor d/h'\rfloor$ or twice $\lceil d/h'\rceil$ columns. Match within each residue pair, leaving $O(h')=O(q)$ rows and equally many columns unmatched. For the matched edge of exponent $N=a_i+b_j$, clearing the entry requires $v_q(r_i)+v_q(s_{j,\pm})\ge2v_q(N!)$. All factors are positive integers, so the cost at $q$ is at least the sum over disjoint matched edges. The missing $O(q)$ terms in the separable sum of the $a_i,b_j$ cost $O_C(d)$ after division by $q-1$. Legendre's digit formula for each of at most $2d$ matched terms now gives
$$
 v_q\!\left(\prod_i r_i\prod_{j,\pm}s_{j,\pm}\right)\ge
 \frac{2T}{q-1}-O_C\left(d+d\frac{\log(2d)}{\log q}\right).
$$
Summing after multiplication by $\log q$ over the indicated $q\le d$ costs $O_C(d^2)$ in error, by Chebyshev and the elementary upper bound for $\pi(d)$. The harmonic prime sum is $\frac12\log d+O(1)$. Removing the finitely many bad primes and the $O(\sqrt X)$ anomalies through $X$ changes it by $O(1)$ by partial summation. This yields the lower bound for every clearing product, hence for its minimum.

Thus the same Taylor determinant has a verified archimedean gain from thinner ideal support and a sharp entrywise separable integral normalization cost. In the bounded-start regime the leading quantities are $-36d^2\log d$ and $+72d^2\log d$. An intrinsic divisibility of the determinant after normalization, beyond entrywise clearing, would require a further argument. The two estimates alone do not give infinitude for the original curve.
