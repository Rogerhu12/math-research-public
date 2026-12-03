# A split-prime valuation bound for the original nonzero Kronecker minor

**Proved intermediate result.** Let $D_{n,d}$ be the first independent minor of R1. For every sufficiently large ordinary split prime $p$ and the fixed embedding over $\bar\pi$, one has, uniformly in $p,n$,
$$
 v_p(D_{n,d})\ge {4n^2\over p-1}
                  -O\big(n(1+\log n/\log p)\big).                 \tag{1}
$$
Consequently $\sum_{p\le n,\;p\equiv1\bmod4} v_{\bar\pi}(D_{n,d})\log p\ge 2n^2\log n-O_d(n^2)$, with the finitely many excluded primes omitted. The proof applies to any distinct nonnegative column indices on the multiples-of-four grid and the same positive row indices. No bad-Sha hypothesis is used.

## An integral measure for the raw moments, including the formal axis

In the [R68 full grid supplement](../../Astra-TwoSha-421b40c0-20261203/results/R68-supplement-original-two-euler-factors-and-full-divisibility-grid.md), let $\mu$ be the bounded integral measure on $\mathbf Z_p^\times\times\mathbf Z_p$ before formal depletion, and $M(k,l)=\int v^kx^l\,d\mu$. In that paper's exact-depth splitting of the whole étale kernel, before formal depletion, the primitive stratum formula and the convergent geometric sum give for $k>0,l\ge0$
$$
 (-\lambda_p)^{-k}\Omega^{k+l}S_{k,l,d}
    = \sum_{j\ge0}(\epsilon/\pi)^j
          \int (\bar\pi^jv)^k (\pi^{-j}x)^l\,d\mu .                \tag{2}
$$
The fixed embedded local image of $\pi$ is a rational $p$-adic unit and that of $\bar\pi$ has valuation one. In particular all arguments stay in $\mathbf Z_p^2$. This calculation also applies when the *other* Euler factor at $l=0$ vanishes, since its multiplicative removal has not been inverted. The displayed rescaling uses only units and separates into one row and one column factor.

For a continuous $\mathcal O$-valued function $g$ on $\mathbf Z_p^2$, with $\mathcal O$ the complete unramified valuation ring containing the coefficients, define
$$
 \nu(g)=\sum_{j\ge0}(\epsilon/\pi)^j
 \int\{g(\bar\pi^jv,\pi^{-j}x)-g(0,\pi^{-j}x)\}\,d\mu .
$$
Uniform continuity gives uniform convergence of the differenced integrands to zero as $j\to\infty$, independently of $v,x$. The series therefore converges, and the integral functional has norm at most the norm of $\mu$. In particular $\nu$ is bounded and integral. Its moments at $k>0$ equal (2); its $k=0$ moments vanish, as do the corresponding raw entries. By (2) the valuation of the determinant of its selected moments equals that of $D_{n,d}$.

## Alternants on fourth powers in $\mathbf Z_p$

For any $n$ integral $p$-adic points $z_t$, put $W(z)=\prod_{t<u}(z_u^4-z_t^4)$. For $p\equiv1\bmod4$ the four fourth roots of unity belong to $\mathbf Z_p$. For fixed $r\ge1$ they act freely on the nonzero residues in $\mathbf Z/p^r$ because their pairwise differences are units. Write $m_0$ for the occupancy of zero and $m_o$ for the occupancy of each nonzero orbit. At this level the contribution to $v_p(W)$ is
$$
 4\binom{m_0}{2}+\sum_o\binom{m_o}{2}
 \ge 2n^2/p^r-2n.
$$
Indeed the left side counts, for each $t<u$, the number of $\zeta\in\mu_4$ with $z_t=\zeta z_u$ modulo $p^r$, by factoring the fourth-power difference. Cauchy–Schwarz gives $4m_0^2+\sum m_o^2\ge n^2/(1/4+(p^r-1)/4)=4n^2/p^r$. Summing for $1\le r\le\lfloor\log_p n\rfloor$ and accounting for the geometric tail yields
$$
 v_p(W)\ge 2n^2/(p-1)-O(n(1+\log_p n)),                           \tag{3}
$$
also valid when a factor is zero.

Let $H_{st}=\int X^{4s}Y^{4j_t}\,d\nu$, $1\le s,t\le n$. By expanding both determinants and permuting the $n$ pairs of integration variables,
$$
 n!\det H=\int
 \det[X_a^{4s}]_{s,a}\det[Y_a^{4j_t}]_{t,a}
 \prod_{a=1}^n d\nu(X_a,Y_a).
$$
Each alternant is a polynomial with integer coefficients in the fourth powers, divisible over $\mathbf Z$ by their Vandermonde. Indeed it vanishes after identifying any two variables; their pairwise differences are distinct prime factors in the polynomial ring. Therefore (3) applies to *each* determinant in the integrand irrespective of the spacings of the $j_t$. Integration against the bounded integral product measure preserves its uniform divisibility. The loss $v_p(n!)\le n/(p-1)$ is absorbed in (1). For the sum over split primes, the classical prime number theorem in arithmetic progressions for fixed modulus four with its logarithmic error gives $\sum_{p\le n,\ p\equiv1(4)}\log p/(p-1)=\tfrac12\log n+O(1)$ by partial summation. The total cost in (1) is $O(n^2)$ by the Chebyshev bounds for $\sum_{p\le n}\log p$ and $\pi(n)$.

Equation (1) supplies the ordinary contribution for the same nonzero minors as R1. It is the ordinary integrality bound and does not provide a strict excess from simultaneous positive usual Sha coranks.
