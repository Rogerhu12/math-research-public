# The second-order budget after the inert deduction

Use the exact raw determinants and $q_{p,n}$ of [R8](R8-two-variable-inert-divisibility-on-the-unchanged-pivot.md). Let $k_i=4i$, $l_s=4j_s$, $m$ range with multiplicity over these $2n$ indices and $W_n=\sum m=4n^2+O_d(n)$. With $\chi=\chi_{-4}$, define the reference Gaussian factorial away from the ramified prime by
$$
   G(m)=\prod_{p\text{ split}}p^{v_p(m!)}
              \prod_{p\text{ inert}}p^{\sum_{h\ge1}\lfloor m/p^{2h}\rfloor}.
$$
Then
$$
    \log G(m)=\tfrac12\log(m!)
       -\tfrac12\Big(\log2+\frac{L'(1,\chi)}{L(1,\chi)}\Big)m+o(m).
                                                                    \tag{1}
$$
The exact exponents one can extract on the R1/R2 minor at all good inert primes in the two-variable sigma estimate have exactly the same *summed second-order coefficient* as the inert part of this reference product. This calculation does not claim pointwise divisibility by every reference prime power.

**Signed factorial asymptotic.** All prime sums use increasing rational primes. At odd primes the split weight is $(1+\chi(p))/2$. The signed difference satisfies
$$
 m^{-1}\sum_{p} \chi(p)v_p(m!)\log p
        \longrightarrow \sum_p \frac{\chi(p)\log p}{p-1}.
$$
For $h\ge2$ the terms from $p^h$ are absolutely dominated after division by $m$. For $h=1$ replace the floor by $m/p$ at $p\le\varepsilon m$ with normalized absolute error $O(\varepsilon)$. For the remaining primes the interval splits into boundedly many ranges of constant floor, and the signed prime number theorem on the fixed modulus four gives $o(1)$ for the normalized floor sum and $o(1)$ for the ordinary reciprocal sum by partial summation. Then let $\varepsilon$ tend to zero. The resulting conditionally convergent series is
$$
 -L'(1,\chi)/L(1,\chi)-2\sum_{p\ \mathrm{inert}}\frac{\log p}{p^2-1}
$$
by comparing its primewise terms with the logarithmic Euler derivative. The omitted ramified factorial gives $v_2(m!)\log2=m\log2+O(\log(m+1))$. Dominated convergence gives $m^{-1}\sum_{p\ \mathrm{inert},h\ge1}\lfloor m/p^{2h}\rfloor\log p\to\sum_{p\ \mathrm{inert}}\log p/(p^2-1)$. This proves (1).

**Actual prime factors.** Fix the excluded set $B$ so the prior ordinary and inert formulas both hold elsewhere. At good inert $p$, take $q_{p,n}$ exactly as in R8, namely the maximum of zero and the double-factorial bound minus its single floor. For fixed $p$, $q_{p,n}/W_n\to 1/(p^2-1)$. The nonzero bound has ratio at most $1/(p^2-1)+1/W_n$ by $v_p(m!)\le m/(p-1)$. The maximum is zero if $p>\max m=O_d(n)$. Hence the weighted contribution from the $1/W_n$ errors is $O_d(1/n)$ by the Chebyshev bound. Truncation followed by dominated convergence proves
$$
 \lim_n W_n^{-1}\sum_{p\notin B,\ \mathrm{inert}} q_{p,n}\log p
                 =\sum_{p\notin B,\ \mathrm{inert}}\log p/(p^2-1).
$$
Together with the actual split R1 factorials the sum of the proved lower valuations at all good odd places is
$$
 \tfrac12\sum_m \log(m!) -
 W_n\left(\frac{\log2+L'(1,\chi)/L(1,\chi)}2
     +\sum_{p\in B,\,\mathrm{split}}\frac{\log p}{p-1}
     +\sum_{p\in B,\,\mathrm{inert}}\frac{\log p}{p^2-1}\right)
     +o_d(n^2).                                                    \tag{2}
$$
In summing $o(m)$ in (1), remove a fixed small-index prefix and use $\max m=O_d(n)$.

**Archimedean norm with an explicit type.** Let $b$ be the number of distinct rotated poles in one fundamental parallelogram for the $z$ variable of the fourfold block, and $c=\pi/\beta^2$. The same nonzero determinant has the upper bound
$$
 \log|D_{d,n}|\le \tfrac12\sum_m\log(m!)
           +\tfrac12 W_n\log(c(1+\sqrt b))+O_d(n\log(n+1)).        \tag{3}
$$
For each periodic pole class $T$ put $s_T(z)=e^{c\bar T z}\sigma(z-T)/\sigma(-T)$, independent of the representative, and $P(z)=\prod_T s_T(z)$. Its constant is one. The set of poles is stable under multiplication by $i$ and $s_{iT}(iz)=s_T(z)$, so $P(z)$ is a series in $z^4$. The same is true of $\sigma(u)/u$. R1's triangular pivot identity applies to these two genuine pole-clearing factors on the exact rows and columns selected there.

For the bound, $|\sigma(w)|e^{-c|w|^2/2}$ is periodic and bounded on the torus and vanishes exactly at the lattice points. The function $|s_T(z)|e^{-c|z|^2/2}$ is likewise periodic and bounded and vanishes at $T+\Lambda$. For an individual summand of the Kronecker kernel the absolute value times $e^{-c\Re(u\bar z)}$ is periodic in both variables, by the sigma transformation and the marked exponential. Multiplying by the normalized sigma and all marked factors cancels its poles and bounds the resulting absolute value on the compact real product torus. For the two separate rotations, bounding the cross term by $c|u||z|$ suffices, and for the subtracted $f(z)$ there is no cross term. Thus on circles $|u|=R, |z|=S$, $R,S\ge1$, the cleaned kernel $F_4(u,z)P(z)\sigma(u)/u^5$ is bounded by a constant times
$$
 \exp\big(\tfrac12 c(R^2+b S^2)+c R S\big)
 \le \exp\big(\tfrac12 c(1+1/\sqrt b)R^2
               +\tfrac12 c(b+\sqrt b)S^2\big).
$$
For its coefficient in degrees $k_i-4,l_s$, take the separate optimal radii from this last Gaussian bound, with $1$ as a lower bound on each radius. Cauchy's formula and Stirling produce the factorial square roots and the extra factors $[c(1+1/\sqrt b)]^{k_i/2}[c(b+\sqrt b)]^{l_s/2}$ with logarithmic errors $O_d(\log(n+1))$ per entry, including the shift by four. In any determinant term $\sum_i k_i-\sum_s l_s=O_d(n)$ by the actual pivot deficiency estimate. Hence the two type factors have joint logarithm $(W_n/2)\log(c(1+\sqrt b))+O_d(n)$. Including $\log n!$ gives (3).

The type of a separate entire multiplier vanishing at all $b$ rotated pole classes cannot be made arbitrarily small. With constant at zero equal to one, Jensen's formula and the lattice count $b\pi R^2/\beta^2+O_d(R+1)$ force $\limsup R^{-2}\log\sup_{|z|=R}|P(z)|\ge bc/2$. The multiplier used above attains this separate type. Thus this particular separate pole clearing loses a conductor-dependent quadratic term. Formula (3) does not prove that the *actual determinant* attains this term: cancellation of principal parts in a determinant can be stronger than in any individual entry. Likewise (2) does not evaluate the original bad-place valuations, which still need to be combined with the actual archimedean size before a subquadratic global remainder could follow.


The proof uses only the registered original kernel, the actual pivot identity from this session's R1, R8's new inert factors, and the prime number theorem for the fixed modulus four. In particular (2) deducts unconditional factors; no part of its coefficient is attributed to joint infinitude of the usual primary groups. Formula (3) is an upper bound, not an evaluation or lower bound for the unchanged determinant.
