# R45 supplement. Algebraic independence of genuine entire primitives at distinct fixed dilation primes

Keep R43's original theta $U$ and the entire marked factors $P_d$ for $d=137,219$. Write $s=\sigma/U$, $c=s'$, so $c^2=1-s^4$. Let $\Omega>0$ generate the real periods of the Gaussian lattice $\Omega\mathbb Z[i]$. For each index $i$ select an actual curve $d_i\in\{137,219\}$, an integer $r_i\ge1$, and a rational prime $b_i$ with $b_i-1>d_i$. Assume the primes $b_i$ are pairwise distinct. Then [R45's entire functions](R45-original-annular-measures-and-integral-entire-dilation-primitives.md)
$$
 Y_i(z)=\sum_{k\ge r_i}\binom{k-1}{r_i-1}P_{d_i}(z/b_i^k)
$$
are algebraically independent over the field of meromorphic functions $\mathbb C(z,s(z),c(z),U(z))$. The statement allows repetitions of the chosen curve at different primes. It uses one primitive per dilation prime.

## Growth along real periods

For every integer $n$ and real $x$ the quasi-periods of the square lattice give
$$
 |P_d(\Omega(x+n))|
      =\exp\!\left(\frac{\pi d}{2}((x+n)^2-x^2)\right)|P_d(\Omega x)|.
                                                                                \tag{1}
$$
Indeed, with $\eta=\zeta(z+\Omega)-\zeta(z)$, rotation by $i$ and the Legendre relation give $\eta\Omega=\pi$. At $T_0=(1+i)\Omega/2$, $2\zeta(T_0)=(1-i)\eta$ by oddness and quasi-periods. Inserting this in $U(z)=\sigma(z+T_0)e^{-\zeta(T_0)z}/\sigma(T_0)$ gives $|U(\Omega(x+n))/U(\Omega x)|=\exp(\pi((x+n)^2-x^2)/2)$ for real $x$ and $U(4n\Omega)=\exp(\pi(4n)^2/2)$. The ratio $s=\sigma/U$ has at most a sign under a real period and $s,c$ are periodic under $4\Omega$. The formulas $P_{137}=U^{137}A_{137}(s^4)$ and $P_{219}=U^{219}c A_{219}(s^4)$ give (1). These are nonzero entire sections of degree $d$, as the quasi-periods or their fixed divisors show. Each has a zero of order four at each real lattice point.

Choose $1\le a_i<b_i$ such that $P_{d_i}(a_i\Omega/b_i)\ne0$. The $b_i-1$ nonzero real $b_i$-torsion points are distinct, and a nonzero degree-$d_i$ section has only $d_i$ zeros counted with multiplicities. Given any integers $L_i\ge r_i$, the Chinese remainder theorem supplies arbitrarily large positive integers $N$ satisfying simultaneously
$$
 N\equiv0\pmod4,\qquad
 N\equiv b_i^{L_i} a_i\pmod{b_i^{L_i+1}}\quad\hbox{for each }i.                 \tag{2}
$$
For $k\le L_i$, the $k$-th summand of $Y_i(N\Omega)$ is zero. For $k=L_i+1$ its absolute value, by (1), is a fixed nonzero constant times $\exp(\pi d_i N^2/(2b_i^{2(L_i+1)}))$ with $L_i$ fixed. The remaining infinite tail has a strictly smaller quadratic exponent. For detail, periodicity in (1), compactness on the real period and the fourth-order zero at the origin yield
$$
       |P_d(\Omega x)|\le C_d |x|^4\exp(\pi d x^2/2),\qquad x\in\mathbb R.
$$
For $k\ge L_i+2$ the sum of the bounds is at most a constant depending on the fixed data times $N^4\exp(\pi d_i N^2/(2b_i^{2(L_i+2)}))$, since $\sum_k\binom{k-1}{r_i-1}b_i^{-4k}$ converges. Consequently, along (2),
$$
 \lim_{N\longrightarrow\infty}\frac{2}{\pi N^2}\log|Y_i(N\Omega)|
               =\frac{d_i}{b_i^{2(L_i+1)}}.                                   \tag{3}
$$

## Separation of the original monomials

Suppose a nonzero polynomial over the asserted field annihilates the $Y_i$. Clear a common field denominator and collect terms as
$$
       \sum_{I,j,k} R_{Ijk}(s,c)z^k U^j \prod_iY_i^{I_i}=0                     \tag{4}
$$
with nonnegative $I_i,j,k$ and rational functions $R_{Ijk}$ on $c^2=1-s^4$. At least one collected rational coefficient is nonzero. At $(s,c)=(0,1)$ the function $s$ is a local parameter. Let $v$ be the smallest order there *among all* the nonzero $R_{Ijk}$. Divide (4) by $s^v$ before specializing. The resulting coefficients are all regular there and at least one has nonzero value. At $z=N\Omega$ with $4\mid N$ the point $(s,c)$ is always $(0,1)$. After grouping by $(I,j)$ this gives finitely many coefficient polynomials in $N$ over $\mathbb C$, at least one of them nonzero. Discard the zero polynomials. Along any of the progressions (2), each remaining polynomial is nonzero for sufficiently large $N$ and has logarithm of its absolute value $o(N^2)$.

For the resulting finite set of distinct pairs $(I,j)$ choose $L_i\ge r_i$ so that the real numbers
$$
                         j+\sum_i I_i d_i b_i^{-2(L_i+1)}                       \tag{5}
$$
are pairwise distinct. For instance take $b_i^{2(L_i+1)}$ larger than every absolute difference of the finitely many $i$-th exponents. If two numbers in (5) were equal, clear the pairwise coprime prime-power denominators and reduce modulo each $b_i^{2(L_i+1)}$. Since $b_i\nmid d_i$, the differences in all $I_i$ would be zero, and the two $j$ would then be equal. With these $L_i$, (3) and $U(N\Omega)=\exp(\pi N^2/2)$ show that (5) are precisely the normalized logarithmic growth rates of the terms of (4) along the common progression. The term with largest rate dominates the sum of the others in absolute value. This contradicts (4) and proves the assertion.

This supplies a characteristic-zero nondegeneracy statement over the full fixed theta field for arbitrarily many genuine native primitives. A bound for the first nonzero jet at controlled coefficient height, and a global comparison with the ordinary and inert local costs, are separate issues.
