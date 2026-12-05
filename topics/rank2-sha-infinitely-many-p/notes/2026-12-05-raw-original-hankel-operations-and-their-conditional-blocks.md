# Integral Hankel row operations on the raw original derivatives

For the original $g$ on $E:y^2=x^3+17$, put $a_n=D^{6n}g(O)$, where $D$ is the invariant derivation. Fix an integer $u\ge1$ and let $H_s=(a_{u+i+j})_{0\le i,j<s}$. All these matrices are defined over $\mathbb Q$, independently of the primes. All fixed finite exclusions below include the primes of bad reduction and the denominators of the model, $g$ and its regular expansion at $O$.

For $H_s$ with nonzero determinant the archimedean upper bound is
$$
 \log|\det H_s|\le 6s^2\log s+O_{g,u}(s^2).
$$
The integral operations below supply lower bounds on the sum of the logarithms of prime powers dividing the determinant. At split good primes the displayed divisors have logarithm $3s^2\log s+O_{g,u}(s^2)$ altogether; at inert good primes they have logarithm $3s^2\log s+O_{g,u}(s^2)$. The leading terms therefore match. The calculation leaves the terms of order $s^2$ and the additional effect of the original central condition open.

In fact $g(w)$ is holomorphic on a fixed disk in the Abelian coordinate $w$ at $O$. Cauchy's estimate gives $|a_n|\le C^{n+1}(6n)!$. In the determinant expansion the sum of the $u+i+\sigma(i)$ is $s(u+s-1)$, proving the upper bound. Denominators at the finitely many excluded places cost at most $\exp(O_{g,u}(s^2))$: a fixed integral algebraic local model has $g$ with a rational expression whose denominator does not vanish at $O$. At any excluded place, a change of scale of this parameter by a sufficiently divisible fixed element makes the Taylor coefficients integral up to one fixed scalar, and a further fixed multiple of $D$ preserves this integral power series ring.

## Integral operations and the leading divisors

At an inert good prime $q$, $D^q$ on the special fibre equals zero, by the vanishing of the Hasse invariant of the supersingular CM reduction. The invariant derivation preserves the algebraic local ring along the identity section of the smooth integral model. Thus $D^q F$ lies in $q$ times that ring for every integral germ $F$. Iteration gives $v_q(a_n)\ge\lfloor6n/q\rfloor$. In particular
$$
 v_q(\det H_s)\ge 2\sum_{i<s}\lfloor6i/q\rfloor .
$$

At a good split prime $p=6h+1$, let $b$ be the ordinary formal period with $d\log(1+\eta)=b\varpi$. Write $\mu$ for the original integral Amice measure. The full raw moment is exactly
$$
 a_n=\int_{\mathbb Z_p} X^n\,d\mu(x),\qquad X=b^6 x^6 .
$$
This uses the full measure, including multiples of $p$. Take a unit $H$ in the unramified valuation ring congruent to $b^{p-1}$ modulo $p$. The monic polynomial $J(X)=X(X^h-H)$ takes values in $p$ times this ring for every $x\in\mathbb Z_p$, including nonunits. Write $i=(h+1)e_i+r_i$ with $0\le r_i\le h$. Replacing the monomial $X^i$ by $X^{r_i}J(X)^{e_i}$ is an integral unitriangular basis change. Apply it on both sides of the Gram matrix with weight $X^u$. The row and column factors give
$$
 v_p(\det H_s)\ge 2\sum_{i<s}\lfloor i/(h+1)\rfloor .
$$
The estimates hold over the unramified coefficient ring and the determinant is rational. In the inert sum only $q<6s$ can contribute; in the split sum only $h+1<s$ can contribute. Summing the floors costs $O(s^2)$ in logarithmic size by the Chebyshev bound. The prime number theorem in the two reduced classes modulo three, in its usual fixed-modulus form, gives $\sum_{q\le x,\,q\equiv a\bmod3}\log q/q=\frac12\log x+O(1)$ for $a=1,2$. Also $(h+1)^{-1}=6/p+O(p^{-2})$. These estimates give the two stated leading terms.

For the pure step without the extra factor $X$, write $\Delta_h a_n=a_{n+h}-H a_n$. Choose $H\in\mathbb Z_p$ lifting the Hasse scalar for $D$ so that $D^p-HD$ induces zero on the special fibre. Then for every $k\le6n$ one has the independent integral identity
$$
 (\Delta_h^k a)_n=
 \left[(D^p-HD)^kD^{6n-k}g\right](O)\in p^k\mathbb Z_p .
$$
It is a genuine operation using rows a distance $h$ apart. At $n=0$ this identity with a negative derivative has no meaning. If the whole usual primary group is infinite, the [original rank and parity comparison](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) gives order at least four on the trivial tame Mellin branch. Therefore $a_{\ell h}\in p^4$ for $1\le\ell\le4$, by the original positive-weight interpolation, and $a_0=g(O)=0$. It follows separately that $(\Delta_h^4a)_0\in p^4$. This supplies a boundary row. Additional rank loss in a full matrix requires information beyond that single row.

## The actual conditional moment blocks

To describe the first normalized layers precisely, now choose an integer $r\ge1$, put $s=rh$, and allow $u$ satisfying $6u>2(r-1)$. Replace $X^{ah+j}$ by $X^j(X^h-H)^a$ for $0\le a<r$, $0\le j<h$ on both sides. After dividing by the row and column powers $p^a$, the nonunit contribution vanishes modulo $p$ because its valuation before division is at least $6u$. On units put $J_1=(X^h-H)/p$. For each of the $h$ distinct nonzero residues $\lambda=\bar b^6\bar x^6$ in the residue field define
$$
 m_{\lambda,k}=\int_{\bar X=\lambda} X^u J_1^k\,d\mu\pmod p .
$$
The entry indexed by $(a,j),(c,d)$ in the normalized matrix reduces to $\sum_\lambda\lambda^{j+d}m_{\lambda,a+c}$. The Vandermonde matrix of the distinct $\lambda$ is invertible. Consequently this is congruent over the residue field to
$$
                   \bigoplus_\lambda (m_{\lambda,a+c})_{0\le a,c<r}.
$$
For $u=h$ and fixed $r$ with $p$ sufficiently large, $X^u=H+pJ_1$ on units. If the true central branch has order at least four, expanding $J_1^k$ as $p^{-k}(b^{p-1}\langle x\rangle^{p-1}-H)^k$ and using all the true moments at $\ell(p-1)$ shows $\sum_\lambda m_{\lambda,k}=0$ for $0\le k\le3$. Equivalently, for the extra factor $X^h$ use the same original moments at $(\ell+1)(p-1)$ with valuation at least four. This conclusion is a sum over the blocks. It supplies no vanishing of the individual blocks.

Already for $r=1$ the full first-layer matrix has rank $h$ at a relative density-one set of good split primes. The exact [étale mass formula](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) and sixfold invariance identify $m_{\lambda,0}$ with a unit times six times $g([a]Q/f)$ modulo the selected place, for a generator of the opposite kernel and any class in the given orbit. All these values are nonzero outside a density-zero set: after fixed exclusions the reductions of the finite geometric zero divisor of $g$ are defined over residue extensions of bounded degree, say dividing $D_0$. If a nonzero opposite $p$-torsion point reduced to one of them, its Frobenius scalar would satisfy $a_p^{D_0}\equiv1\bmod p$, since $\pi$ acts on the opposite kernel as $a_p=\pi+\bar\pi$ modulo $\bar\pi$. In $[Y,2Y]$ there are $O(\sqrt Y)$ possible integer traces by Hasse's inequality. For each trace with $a_p^{D_0}\ne1$ its nonzero value minus one has only $O_{D_0}(1)$ prime divisors in the interval. A trace with $a_p^{D_0}=1$ gives $O(\sqrt Y)$ CM lattice points on its trace line. This proves the claimed density estimate. Thus even exact central cancellation coexists with a full first-layer Gram matrix for the original function. Controlling a common minor through the higher conditional blocks remains unresolved.
