# Many saturated odd characters without regularity assumptions

Use the notation, equation numbers (1)–(4) and hypotheses of [the two-factor Bernoulli test](R2119-the-two-bernoulli-factors-of-the-actual-odd-angular-index.md). The actual source may have a different sign field from the auxiliary quadratic field. Take $p$ sufficiently large.

**Theorem (proved).** In either CM row the number of odd $3\le j\le p-2$ satisfying (1) is at least
$$
          \left(\frac12\log\frac{\pi^2}{\sqrt{D_0}}-o(1)\right)
                                   \frac p{\log p}.                   \tag{5}
$$
In particular the constant $0.79$ works for both rows for sufficiently large $p$. This gives simultaneously that many components of global saturation at the actual source, with no regular-prime hypothesis on either Bernoulli family.

## Proof

We first verify the generalized congruence needed for the count. If $3\le j\le p-2$ is odd, put $\nu=\omega^{j-1}$, so $\nu$ is even nontrivial. Then
$$
                  B_{1,\epsilon\nu}\equiv B_{j,\epsilon}/j\pmod p.       \tag{6}
$$
Indeed group the sum defining $B_{1,\epsilon\nu}$ by residues $1\le a<p$ modulo $p$. The constant term $a$ cancels in each group and we obtain
$$
     B_{1,\epsilon\nu}
            =\frac1{D_0}\sum_{a=1}^{p-1}\nu(a)
                       \sum_{t=0}^{D_0-1}t\,\epsilon(a+pt).
$$
Expanding $(a+pt)^j$ modulo $p^2$ and using $\nu(a)\equiv a^{j-1}$ shows
$$
    \sum_{b=1}^{pD_0}\epsilon(b)b^j
             \equiv pD_0 j B_{1,\epsilon\nu}\pmod{p^2}.
$$
The multiples of $p$ omitted in the grouping contribute zero here. The same sum equals $pD_0 B_{j,\epsilon}$ modulo $p^2$ by expanding
$$
  \sum_{b=1}^{pD_0}\epsilon(b)e^{bZ}
       =\frac{e^{pD_0 Z}-1}{Z}
                    \sum_{r\ge0}B_{r,\epsilon}\frac{Z^r}{r!}.
$$
All terms through this degree are $p$-integral. This proves (6).

The product
$$
   \mathcal I=p\prod_{\chi\bmod p,\ \chi\ {\rm odd}} B_{1,\chi}
                 \prod_{\nu\bmod p,\ \nu\ {\rm even},\ \nu\ne1}
                                   B_{1,\epsilon\nu}
$$
is a nonzero rational integer. Rationality follows by Galois invariance and nonvanishing by the finite Fourier identity of §2 of the two-factor test (the same logarithm proof applies at conductor $pD_0$) and the nonvanishing bounds in [the angular regulator calculation](R2119-all-odd-angular-regulators-and-their-exact-order-class-number-factors.md). For a nontrivial $\nu$ the numerator of $B_{1,\epsilon\nu}$ is divisible by $p$ and $D_0$ in the ring of algebraic integers, by grouping first by residues modulo $p$ and then modulo $D_0$. In the first product denominators are only at $p$. For a chosen embedding in $\mathbf Q_p$ just $B_{1,\omega^{-1}}$ has valuation $-1$, by reduction of $\sum a\chi(a)$, and all other terms are integral. By (3) and (6) every failure of (1) costs at least one in $v_p(\mathcal I)$.

For clarity we prove the mean estimate used to bound this integer. For each of the two families $\xi=\chi$ or $\xi=\epsilon\nu$ above, one has
$$
                     \limsup_{p\to\infty}
           \frac1{\#\{\xi\}}\sum_\xi \log|L(1,\xi)|\le0.              \tag{7}
$$
Fix $y$ and multiply each $L$-value by $P_y(\xi)=\prod_{\ell\le y}(1-\xi(\ell)/\ell)$ over primes. The mean of $\log|P_y(\xi)|$ tends to zero. Indeed for each fixed prime power $\ell^r>1$ the relevant character average tends to zero by orthogonality since $\ell^r\not\equiv\pm1\bmod p$ for large $p$. Omitting the trivial even character costs $O(1/p)$ in such an average, and the logarithm series is absolutely convergent.

The modified $L$-series has the additional restriction $(n,\prod_{\ell\le y}\ell)=1$. Its coefficients are periodic of mean zero, with period $O_y(p)$, since $p>y$ and the $p$-character is nontrivial. Truncating at $p^2$ costs $O_y(1/p)$ by partial summation. In the second moment of the truncation one may bound the sum for the even subfamily by including the omitted principal $p$-character, changing the normalizing factor by $1+O(1/p)$. Orthogonality then permits only indices $a\equiv\pm b\bmod p$. The diagonal is bounded by
$$
                \sum_{(a,\prod_{\ell\le y}\ell)=1}a^{-2}.
$$
The off-diagonal absolute sum with weights $1/(ab)$ is $O(\log^2 p/p)$. Indeed the weight in residue $r$ for $1\le r<p$ is $1/r+O(\log p/p)$. For equal residues remove the term $1/r^2$ and for opposite residues use $\sum_{r=1}^{p-1}1/(r(p-r))=O(\log p/p)$. Thus the upper limit of the mean square is at most the displayed diagonal bound. Applying the arithmetic-geometric mean inequality and then letting $y\to\infty$ proves (7).

Finally $|B_{1,\xi}|=\sqrt{f_\xi}|L(1,\bar\xi)|/\pi$ with $f_\xi=p$ and $pD_0$ respectively. With $n=(p-1)/2$, (7) gives
$$
               \log|\mathcal I|
                 \le n\log p+n\log\frac{\sqrt{D_0}}{\pi^2}+o(p).
$$
Subtracting the resulting upper bound on $\log|\mathcal I|/\log p$ from $n-1$ proves (5).
