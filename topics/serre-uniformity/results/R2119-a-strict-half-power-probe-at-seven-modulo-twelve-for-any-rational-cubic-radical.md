# A strict half-power probe in the class seven modulo twelve for any rational cubic radical

Let $D\in\mathbf Q^\times$ be a noncube and put
$$
                      R=\prod_{q\ge5,\ 3\nmid v_qD}q,\qquad H=20+R.
$$
**Theorem.** For absolute effective $c,C>0$ there is a prime
$$
             q\equiv7\bmod12,\qquad q\nmid6R,\qquad
             D\notin\mathbf Q_q^{\times3},\qquad q\le C H^{1/2-c}.       \tag{1}
$$
A nonzero valuation divisible by three at a prime outside $R$ causes no deletion. This distinction will matter when $D$ is the product of two radicals with cancelling local conductors.

## 1. Two Euler products

Let $M=\mathbf Q(\sqrt{-3})$, $\omega$ the nontrivial cubic Kummer character given by $D$ over $M$, $\lambda=\chi_{-4}\circ N_{M/\mathbf Q}$ and $\nu=\omega\lambda$. Rational cube classes inject over $M$ by taking norms. The cubic character is inverted by conjugation and is trivial on rational ideals prime to its conductor. The character $\lambda$ is nontrivial since $i\notin M$. Delete all ideals above $6R$, denoting deletion by a star. Set
$$
 A=\zeta_M^* L_M^*(\nu),\qquad B=L_M^*(\omega)L_M^*(\lambda)
$$
with rational Dirichlet coefficients $a,b$. At each prime over a divisor of $R$ the cubic conductor exponent is one and elsewhere away from six it is zero by tame Kummer theory. The local possibilities at six are bounded since local cubes have finite index. Thus the three rational conductor parameters away from six are $R,1,R$ respectively.

Fix $0<e<1/20$ and $X=H^{1/2+e}$. The estimates of [the two moving supports comparison](R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion.md), §§2–3, applied with $U=R,T=1$, give
$$
 \sum_{n\le X}(a(n)-b(n))=\rho X+O_e(XH^{-\gamma_e}),\qquad
 \rho=(\operatorname{Res}_{s=1}\zeta_M^*)L_M^*(1,\nu)
                                     \gg H^{-o(1)}                       \tag{2}
$$
for some effective $\gamma_e>0$. Those sections use just the characters, not the geometric origin of the conductors. In particular the quadratic sum has a fixed primitive modulus before deletion, the other two are primitive at both factors over a split divisor of $R$ or over the inert residue field, and $\nu$ has exact order six. The residue is positive by the real positive Euler values to the right of one and the effective nonvanishing estimate there.

## 2. Positivity after grouping over rational primes

At an undeleted inert prime both characters are trivial and the local factor of $A$ is $(1-x^2)^{-2}$, where $x=q^{-s}$. At split primes use the conjugate pair $\nu,\bar\nu$, and let $\zeta$ be a primitive cubic root. The possibilities are
$$
\begin{array}{c|c}
 \nu(\mathfrak q)& A_q\\\hline
 1 &(1-x)^{-4}\\
 -1 &(1-x^2)^{-2}\\
 \zeta^{\pm1}&((1-x)(1-x^3))^{-1}\\
 -\zeta^{\pm1}&(1+x)/((1-x)^2(1+x^3)).
\end{array}
$$
In particular the logarithmic coefficients (with multiplier $1/j$ removed) are nonnegative: at split primes they are $2+2\Re(\nu(\mathfrak q)^j)$. Thus $a(n)\ge0$, and for $q\equiv1\bmod12$ the first logarithmic coefficient is at least one.

For $s_v=1+1/\log v$ and $z=X^\delta$, $0<\delta<1/4$ fixed, we obtain with absolute constants
$$
                A(s_X)\ll\rho\log X,\qquad
                A(s_z)\ll\delta^{1/4} A(s_X).                         \tag{3}
$$
For the first bound use the nonreal primitive Hecke logarithmic-derivative estimate used for (6) of [the strict positive-support theorem](R2119-a-strict-fourth-power-positive-support-bound-or-the-same-eisenstein-companion-at-twice-the-original-level.md), §2. The order-six character is nonreal and has conductor norm $O(H^2)$ over the same fixed field. The real logarithmic derivative is $O(\log H)$ between $1$ and $s_X$, with no real exceptional character required. Integrate and use the simple zeta pole. For both estimates the removed factors change ratios by $1+o(1)$ for fixed $\delta$, since their logarithmic derivatives are $O((\log\log(30H))^2)$ by summing $\log q/(q-1)$ over divisors, splitting at $(\log H)^2$. For the second inequality keep just the first logarithmic term for $q\equiv1\bmod12$ in $\log A(s_X)-\log A(s_z)$. Orthogonality modulo twelve and nonvanishing at one for the three fixed nonprincipal Dirichlet characters give
$$
    \sum_{q\equiv1\bmod12}(q^{-s_X}-q^{-s_z})
                         =\tfrac14\log(1/\delta)+o(1).
$$
Indeed the prime powers of exponent at least two contribute a continuous function at one. This proves (3) for sufficiently large $H$ depending effectively on $\delta$.

## 3. Removing a short final range

The local parameters of $A,B$ agree as multisets at every prime ideal where either $\lambda$ or $\omega$ is trivial. Thus all prime-power coefficients agree except possibly at the primes sought in (1). Suppose none occurs up to $y=X^{1-\delta}$. Then every nonzero difference through $X$ has index $n=qm$ with one prime $q>y$ to the first power, $m\le z$ and $(q,m)=1$. In particular $a(m)=b(m)$ and $|a(n)-b(n)|\le8a(m)$. Chebyshev's prime upper bound and (3) now give
$$
 \left|\sum_{n\le X}(a(n)-b(n))\right|
       \ll {X\over\log X}\sum_{m\le z}\frac{a(m)}m
       \ll {X\over\log X} A(s_z)
       \ll\delta^{1/4}\rho X .
$$
The second inequality uses $m^{1/\log z}\le\exp(1)$. Choose $\delta$ first to make the last bound less than $\rho X/2$, then $e$ so small that $(1/2+e)(1-\delta)<1/2$. This contradicts (2) for large $H$. For bounded $H$ there are finitely many rational cube classes, and the two characters of coprime orders take simultaneously nontrivial values by Chebotarev. Such a prime ideal lies over a split rational prime since both characters are trivial on inert rational primes. Finite search handles this bounded range effectively.
