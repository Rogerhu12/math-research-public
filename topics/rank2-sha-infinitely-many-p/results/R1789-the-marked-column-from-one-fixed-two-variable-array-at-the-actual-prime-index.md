# R1789 — The marked column from one fixed two-variable array at the actual prime index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-marked-column-from-one-fixed-two-variable-array-at-the-actual-prime-index.md)。以下保留全部证明正文。

# The marked column from one fixed two-variable array at the actual prime index

Keep the [Hankel identity](../notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md), including its normalization $F=d^{-1}\operatorname{Tr}(M_c\phi^p)$ at an inert prime for $E_{225}$. We specify the replacement column without a moving-weight modular form or any variable-precision logarithm. The only data from the fixed CM test differential needed are finitely many initial coefficients at the old cusps. The old level and all clearing primes are independent of the index of the array.

Use a fixed test $\phi$ in the old weight-two CM summand, taking its characteristic-zero model in a finite Galois extension $D$ containing $K=\mathbf Q(\sqrt{-3})$, the required roots of unity and all the old coefficients below. Allow one such array for each vector of a fixed basis. Fix the lattice $\Lambda=180\mathcal O_K$ for the norm and write $\Lambda^\vee$ for its dual under the associated bilinear form. Choose the principal level $e$ sufficiently divisible, so $\Lambda^\vee$ has norms in $e^{-1}\mathbf Z$ and cusp exponents are in the same group. Take the effective deck group $G$ and representatives as in [the level one projection](../notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md). Write
$$
       \phi|_2\gamma=\sum_{r\ge1} u_{\gamma,r}\,q^{r/e}.
$$
Only $1\le r\le\lfloor e/4\rfloor$ will be used. Choose a prime over $p$ in $D$ outside fixed exclusions and let $\sigma$ be its arithmetic Frobenius.

## The fixed array

Let $\rho$ be the discriminant Weil representation of $\Lambda$ in the convention of [Müller, introduction, pp. 1–2](https://arxiv.org/pdf/2407.01205). Use the original integer weights $w_c(a,b)$ extended by zero from pairs of integral classes to pairs of dual classes. Put
$$
       w_c^\gamma(s,t)=\sum_{a,b}w_c(a,b)
                              \rho(\gamma)_{a,s}\rho(\gamma)_{b,t}.
$$
For $\alpha,\beta\in\Lambda^\vee$ read the arguments of $w_c^\gamma$ modulo $\Lambda$. No change of old support is made before the transformation. Define
$$
    D_\alpha(U)=
       \frac{\alpha-\bar\alpha}
         {1-(\alpha+\bar\alpha)U+N\alpha\,U^2}.
$$
This includes $D_0=0$. We have $[U^l]D_\alpha=\alpha^{l+1}-\bar\alpha^{l+1}$, by writing it as $\alpha/(1-\alpha U)-\bar\alpha/(1-\bar\alpha U)$.

Let $z=\Delta/E_4^3$, $I=E_6 E_4^{-1/2}$, and take $q=q(x^e)$ by inverse expansion in $z=x^e$. Rational powers use $q^{1/e}=x(q(x^e)/x^e)^{1/e}$ with the unit series of constant one. For each of the finitely many $\sigma$ define the **fixed** array by
$$
 \begin{split}
 \mathscr A_{c,\phi,\sigma}(x,T)
  =\frac1{d I(q)}\sum_{\gamma\in G}
  \sum_{1\le r\le e/4} \sigma(u_{\gamma,r})
  \sum_{\alpha,\beta\in\Lambda^\vee}
   &w_c^\gamma(\alpha,\beta)\,q^{N\alpha+N\beta}\\
   {}\cdot &\big(D_\alpha(T x^r)+D_\beta(T x^r)\big).
 \end{split}                                                       \tag{1}
$$
Every coefficient is a finite sum. Off a fixed finite set it is integral. Indeed the norms and traces have fixed denominators, and all unit-series roots here are integral away from the primes of their orders, by the simple-root recursion. There are only finitely many old constants and transformations. In particular (1) has no coefficient denominators at arbitrarily large new study primes.

For any integer $l=12m+5$ or $12m+11$ set $a,b,N$ by the corresponding row of the Hankel table, whether or not $l$ is prime, and form the column and determinant
$$
 Y(l)_i=[x^{e(a+1+i)} T^l]\mathscr A_{c,\phi,\sigma},\quad
  0\le i\le b,\qquad
          \mathscr D(l)=\det L[Y(l)] .
$$
The Hankel columns come from the same fixed rational series in the chosen progression. At the prime index $l=p$,
$$
    \boxed{\quad Y(p)\in p\mathcal O_{D,\mathfrak p}^{b+1},\qquad
       \mathcal B_{p,c}(\bar\phi)
          =-144d\;\frac{\overline{\mathscr D(p)/p}}{\overline{\det L}} .
          \quad}                                                   \tag{2}
$$
Thus the assertion to exclude under the bad hypothesis is an **additional** factor of $p$ in this determinant. The first factor holds automatically entry by entry. For a nonzero test one needs valuation exactly one.

## Proof with the cusp shifts

For each $\alpha\in\Lambda^\vee$, $\alpha^p\equiv\bar\alpha$ at the chosen place, since $p$ is inert in $K$. Hence the degree-$p$ coefficient of every $D_\alpha(U)$ belongs to $p\mathcal O_{D,\mathfrak p}$. This proves the divisibility assertion, including for entries with fractional lattice coordinates. After division by $p$ the Fourier polynomials of the two norm variables are exactly those defining the marked weight-$p+3$ input. Specifically the Poisson formula for the vector of dual theta classes has the same matrix $\rho(\gamma)$ for homogeneous harmonic polynomials of degrees zero and $p+1$. Its weight factor has already been removed in the slash actions. Thus the series with $w_c^\gamma$ and the two divided degree-$p$ coefficients, before the shift by $rp$, is the expansion of $M_c|_{p+3}\gamma$. This calculation is made with the divided coefficients in characteristic zero, and then reduced. There is no need to divide a zero vector in the residue field.

In characteristic $p$,
$$
     (\phi|_2\gamma)^p
                  =\sum_{r\ge1}\overline{\sigma(u_{\gamma,r})}\ q^{rp/e}.
$$
The other expansion starts in positive degree, since the zero pair has zero harmonic weight. Through degree $N=\lfloor(p+1)/4\rfloor$ in $z$ only $r\le e/4$ is possible for all sufficiently large $p$. Indeed the first strictly larger $r/e$ differs from $1/4$ by at least $1/(4e)$, while $N/p\le1/4+1/(4p)$. Moreover
$$
      q^{rp/e}=x^{rp}(1+O(x^{ep}))
$$
on reduction by Frobenius. Therefore the degree-$p$ coefficient in (1), divided by $p$ and reduced, gives $F/I$ through $x^{eN}$, with every fractional exponent included until after averaging. The use of $\sigma$ and the replacement of $q^{rp/e}$ by a monomial require only reduction modulo $p$ because the harmonic division has already been made. This proves $\overline{Y(p)/p}=y$ and then (2) by linearity in the last column.

All old lattice variables used in (2) satisfy $N\alpha+N\beta\le N-p/e$. This is a bound in the actual dual lattice. In particular the normalized column is obtained from a strip in a single two-variable array for each of finitely many old choices. The additional divisibility for every sufficiently large inert prime would concern different strips and determinants. No common determinant estimate excluding it is assumed here.
