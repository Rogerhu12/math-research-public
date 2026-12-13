# The full unnormalized product of the unit-matched original first-layer quotients has polylogarithmic archimedean size in both directions

Keep the actual rational sources $H=h,G_0$ on $E:y^2=x^3+225$, their old moduli $d=2\sqrt{-3},90$ and the derivative $\partial$ of the [six-torsion comparison](2026-12-13-both-sides-of-the-genuine-six-torsion-reference-quotient-have-only-polylogarithmic-archimedean-cost-while-its-marked-valuation-reads-the-entire-original-moment.md). Let $\rho$ generate a marked split prime of $K=\mathbf Q(\sqrt{-3})$ of norm $p$, and let $S$ generate $E[\rho]$. At the chosen complex orientation let $\mathcal C$ consist of all characters of $(\mathcal O_K/\rho)^\times$ restricting to $u\mapsto u$ on $\mu_6$. Its size is $N=(p-1)/6$. Define the two actual sums and their quotient by
$$
 D_H(\chi)=\sum_{a\ne0}\chi(a)\partial H([a]S),\qquad
 A(\chi)=90D_h(\chi)/D_{G_0}(\chi).
$$
There are fixed positive constants $c_h,c_G,B$ such that for both rows and every sufficiently large marked split prime
$$
  (\log p)^{-B}\ \le\ 
       \prod_{\chi\in\mathcal C}\frac{|D_H(\chi)|}{c_Hp}
    \ \le\ (\log p)^B.                                                   \tag{1}
$$
In particular, for $C=90c_h/c_G$, both $\prod_{\chi\in\mathcal C}|A(\chi)|/C^N$ and its reciprocal cost at most a fixed power of $\log p$. The product in (1) is taken without an $N$-th root. Every factor is nonzero and the tautological member $A(\theta)$ has marked valuation exactly the negative of the original positive ordinary moment valuation. The product $\prod_{\chi\in\mathcal C}A(\chi)$ belongs to $K$. Its estimate includes the characters of proper order in this coset. A valuation of the full product can include contributions from them.

## A finite Euler sum uniform in the whole coset

The CRT identity of the linked comparison gives
$$
 |D_H(\chi)|=c_Hp\, |L(1,\xi_\chi)|,\qquad
 \xi_\chi((b))=\alpha_d(b)\chi(b)(|b|/b)^2
$$
on ideals prime to $d\rho$, with all other Euler factors deleted. Indeed the two old single-orbit residue rows have fixed nonzero scales and the complex phase from changing generators has modulus one. The weight on $\mu_6$ makes the ideal character independent of the generator. Every $\chi$ is nontrivial modulo $\rho$. The bounds for the imprimitive series in the linked proof give $|L(1,\xi_\chi)|\gg(\log p)^{-10}$. The derivative bound $O((\log p)^2)$ also holds in $|s-1|\le 4(\log p)^{-13}$: split at $p^2$, with absolute values below and partial summation of the bound $O(p+\sqrt{pX})$ above. The factor $(p^2)^{4(\log p)^{-13}}$ is bounded. It follows that $|L(s,\xi_\chi)-L(1,\xi_\chi)|\le |L(1,\xi_\chi)|/2$ throughout this disc for all sufficiently large $p$.

Set $\varepsilon=(\log p)^{-15}$, $J=\lceil\log p\rceil$ and choose the logarithm by its absolutely convergent Euler expansion at $s_0=1+\varepsilon$. Its value there is $O(\log\log p)$ by $\log\zeta_K(1+\varepsilon)$. Throughout the disc of radius $(\log p)^{-13}$ about $s_0$ this branch changes by $O(1)$, by the preceding lower and derivative bounds. Cauchy's estimate for Taylor expansion to $1$ after degree $J$ gives a remainder $O(p^{-3})$ per character, uniformly. At $s_0$ all differentiated Euler expansions converge absolutely, hence
$$
 \log L(1,\xi_\chi)=
 \sum_{\mathfrak l,\ k\ge1}
 \frac{\xi_\chi(\mathfrak l)^k}
 {k(N\mathfrak l)^k} W_J(\varepsilon\log (N\mathfrak l)^k)+O(p^{-3}),
 \qquad W_J(u)=e^{-u}\sum_{j=0}^J\frac{u^j}{j!}.                         \tag{2}
$$
The sum is over prime ideals away from $d\rho$. Here $0\le W_J\le1$, and $W_J(u)\le e^{-u/2}$ for $u\ge(\log p)^2$ and $p$ large, for example by bounding the sum by $2u^J$ there. The contribution of $(N\mathfrak l)^k>\exp((\log p)^{17})$ after summing over $\mathcal C$ is $o(1)$. Indeed each prime-power ideal occurs just once, the number of all ideals of norm $\le X$ is $O(X)$, and the weighted tail is $O(p\varepsilon^{-1}\exp(-(\log p)^2/2))$.

Summing (2) over the coset gives zero unless a generator $\alpha$ of $\mathfrak l$ satisfies
$$
                    \alpha^k\bmod\rho\ \in\ \mu_6.                     \tag{3}
$$
The absolute value of the coefficient sum is then at most $N$. We bound the sum of these absolute contributions, so no angular sign estimate is required.

## A uniform upper sieve for the surviving prime powers

Write $\gamma=\alpha^k=u+\rho\beta$ with $u\in\mu_6$. Since $\gamma$ is a nonunit, $\beta\ne0$ and $|\gamma|\ge\sqrt p-1$. Consider dyadic intervals $T\le N\gamma<2T$ starting at $p/4$. Write $Y=T/p$ and $Y_1=\max(2,Y)$. For one fixed $u$ the corresponding $\beta$ lie in a shifted disc of area $O(Y)$ in the fixed Eisenstein lattice. For each ideal $\mathfrak b$ prime to $\rho$, the condition $\mathfrak b\mid u+\rho\beta$ selects one residue class and the count in the full disc of radius $\sqrt{2Y}$ is
$$
 \frac{cY}{N\mathfrak b}
       +O\big(1+\sqrt{Y/N\mathfrak b}\big),                             \tag{4}
$$
with absolute constants. Every ideal lattice is a rotation and dilation of the Eisenstein lattice, which proves uniformity in its modulus and center.

For $Y\ge2$, choose $z=Y^{1/10}$. The count in this disc for which $u+\rho\beta$ has no prime ideal divisor of norm $\le z$ apart from $\rho$ is $O(Y/\log(2Y))$. Here are details of the upper sieve. Use the square of $\sum_{\mathfrak b\mid u+\rho\beta}\lambda_{\mathfrak b}$ on squarefree $\mathfrak b$ prime to $\rho$ of norm $\le z$, with $\lambda_1=1$. Set $\phi(\mathfrak r)=\prod_{\mathfrak l\mid\mathfrak r}(N\mathfrak l-1)$ on squarefree ideals and $G(z)=\sum_{\mathfrak r}1/\phi(\mathfrak r)$ on that support. In the quadratic main term of (4) the identity
$$
 \sum_{\mathfrak b,\mathfrak c}\frac{\lambda_{\mathfrak b}\lambda_{\mathfrak c}}{N[\mathfrak b,\mathfrak c]}=
 \sum_{\mathfrak r}\phi(\mathfrak r)
   \left(\sum_{\mathfrak r\mid\mathfrak b}
             \frac{\lambda_{\mathfrak b}}{N\mathfrak b}\right)^2
$$
allows the inner sum to be chosen as $\mu(\mathfrak r)/(\phi(\mathfrak r)G(z))$. Möbius inversion gives $\lambda_1=1$ and $|\lambda_{\mathfrak b}|\le1$: the absolute weight equals $N\mathfrak b/\phi(\mathfrak b)$ times the portion of $G(z)$ from ideals coprime to $\mathfrak b$ of norm $\le z/N\mathfrak b$, divided by $G(z)$. Multiplying each such ideal by every divisor of $\mathfrak b$ proves the bound. The quadratic main term is $1/G(z)$. The squarefree-ideal harmonic sum gives $G(z)\gg\log(2z)$ uniformly at large $p$. Indeed the harmonic sum over squarefree ideals of $K$ is asymptotic to a positive constant times $\log z$ by Möbius inversion over square divisors and the ideal lattice count; removing multiples of $\rho$ costs $O(p^{-1}\log(2z))$. The total error from (4) is $O(z^2(1+\sqrt Y))$, which is $O(Y/\log(2Y))$. Bounded $Y$ is covered directly by (4) at modulus one.

This sieve counts all surviving $\gamma$ whose underlying prime ideal has norm $>z$. For each $\gamma$ its ideal determines its underlying prime and exponent. For the omitted prime powers, the underlying prime has norm $\le z$, so there are $O(z)$ possible such primes. Each admits at most two exponents in a dyadic interval. This estimate also covers prime ideals from rational inert primes. The six choices of unit and the six possible generators are bounded factors. Thus in this shell the absolute contribution to the summed (2) is at most
$$
 \ll \frac{1}{\log(2Y_1)}+Y_1^{-9/10}.                                  \tag{5}
$$
We used $1/k\le1$ throughout. Summing over the dyadic shells up to the cutoff of (2) costs $O(\log\log p)$, since the number of shells is $O((\log p)^{17})$ and the first term in (5) is harmonic in the shell index. The real part of the resulting complex log bound gives both directions of (1).

Finally $A(\chi)$ is unchanged when the generator $S$ is replaced by a nonzero multiple: the two sums acquire the same scalar. Over $K$ the line is stable and every automorphism permutes $\mathcal C$, since it fixes $\mu_6$ and the two rational sources. Hence it fixes the full product. Bounds for that fixed-field element at its conjugate complex place follow by complex conjugation. No step here bounds external denominator ideals of either full product or the primitive factor.
