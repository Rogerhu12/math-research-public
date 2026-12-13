# R2984 — The full ideal of integral corrections to the one-sided Artin period product and a height lower bound for tests of arbitrary support

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-full-ideal-of-integral-corrections-to-the-one-sided-artin-period-product-and-a-height-lower-bound-for-tests-of-arbitrary-support.md)。以下保留全部证明正文。

# The full ideal of integral corrections to the one-sided Artin period product and a height lower bound for tests of arbitrary support

Keep the good split conductor $q$, large angular prime $p$, cyclic group $\Delta=\langle s\rangle$ of order $p$, and $n=p-1$ from [the individual conductor pole formula](../notes/2026-12-13-the-exact-ramified-tame-pole-of-each-individual-cm-value-and-of-every-low-degree-moment-of-the-true-one-sided-period-product.md). Let $V=P P^*=\sum_i V_i[s]^i$ be that note's actual one-sided Artin period product at this conductor, with its true algebraic CM readings. It has trivial augmentation. Set $C=\mathbf Q(\zeta_p)$. For an integral test $u=(u_0,\dots,u_{p-1})$ put
$$
               m(u)=\sum_i u_i V_i,\qquad
               x_u=\sum_i u_i\zeta_p^i\in\mathcal O_C.
$$
Both maps ignore the addition of a constant vector to $u$. The second identifies $\mathbf Z^p/\mathbf Z(1,\ldots,1)$ with $\mathcal O_C$.

Label the $n$ primes $\mathfrak Q_\tau$ of $C$ above $q$ using Fourier inversion, so that $x_u$ evaluated at $\mathfrak Q_\tau$ is the weight $\sum_i u_i\eta_\tau(s)^{-i}$ applied to the specialization with angular character $\eta_\tau$ of $V$. The character in the CM central value is $\eta_\tau^2$. Write $h_\tau$ for the length of its actual rational augmentation-variety $q$-primary at the corresponding place of $K(\mu_p)^+$, and $d_\tau/p$ for the corresponding ramified Lie jump. Thus
$$
              v_q V(\eta_\tau)=h_\tau-d_\tau/p,
           \qquad \{d_\tau\}=\{1,\ldots,n\},\qquad h_\tau\in2\mathbf Z_{\ge0}.
$$

**Theorem.** For every integer $b\ge0$, the full lattice of tests with $v_q m(u)\ge b$ corresponds to the ideal
$$
       \mathfrak a_b=\prod_\tau
            \mathfrak Q_\tau^{(b+1-h_\tau)_+},\qquad (x)_+=\max(0,x).       \tag{1}
$$
In particular its index is $q^{A_b}$ with $A_b=\sum_\tau(b+1-h_\tau)_+$. With $\mathfrak a_{-1}=\mathcal O_C$, one has
$$
       \mathfrak a_{2j+1}\,\mathfrak a_{2j-1}=\mathfrak a_{2j}^2
                    \quad(j\ge0),\qquad
       A_b-A_{b-1}=\#\{\tau:h_\tau\le b\}.                              \tag{2}
$$
In particular $A_0=N_0=\#\{\tau:h_\tau=0\}$. The full $q$-integrality condition is a congruence of index $q^{N_0}$ even when the support and the degree of the test are unrestricted.

For a nonconstant integral test define
$$
      \bar u=p^{-1}\sum_i u_i,\qquad
      H_2(u)=\left(\frac{p}{p-1}\sum_i |u_i-\bar u|^2\right)^{1/2}.
$$
Any such test satisfying $v_q m(u)\ge b$ has $H_2(u)\ge q^{A_b/n}$. In particular
$$
       v_q m(u)\ge0\quad\Longrightarrow\quad
               H_2(u)\gg_\beta q^{3/4}(\log q)^{1/4}.                    \tag{3}
$$
Consequently every nonconstant bounded-integer test, including one with all $p$ labels, retains a conductor pole. For any nonconstant test with $N_0>n\log H_2(u)/\log q$, its remaining pole satisfies
$$
        -v_q m(u)\ \ge\
          \frac{N_0-\lfloor n\log H_2(u)/\log q\rfloor}{p}.              \tag{4}
$$
The lattice index also gives an integral test with $v_q m(u)\ge b$ and representatives
$$
               0=u_{p-1},\qquad \max_i|u_i|\le \lceil q^{A_b/n}\rceil.
                                                                            \tag{5}
$$
Here the test giving (5) is nonconstant. Thus the index supplies an upper bound within $O(\sqrt p)$ of the lower bound in the centered Euclidean norm.

## The local lattice

For integral $u$ the inverse discrete Fourier transform gives
$$
        m(u)=p^{-1}\sum_\tau V(\eta_\tau)
                            \sum_i u_i\eta_\tau(s)^{-i}.
$$
A nonzero weight has integral $q$-valuation since $q\equiv1\bmod p$. The summand valuations have distinct fractional parts by the individual pole formula, so the valuation of this expression equals their minimum. A summand reaches level $b$ precisely when the weight has valuation at least $b+1-h_\tau$. Integral weights require no extra condition when this last number is nonpositive. The character weights are precisely the $q$-adic evaluations of $x_u$, and this proves (1). For a nonconstant integral test $x_u\ne0$, and every characteristic-zero evaluation is nonzero by irreducibility of $\Phi_p$. The exact index follows from residue degree one. Subtracting consecutive exponents gives the second identity of (2), with $A_{-1}=0$. Locally that difference is the indicator of $h_\tau\le b$. As no $h_\tau$ is odd, the differences coincide for the two consecutive indices $2j,2j+1$, giving the stated ideal equality. In particular $\mathfrak a_1=\mathfrak a_0^2$.

## Size and support of corrections

If $x_u\in\mathfrak a_b$ is nonzero, its absolute integer norm is at least $q^{A_b}$. On the other hand Parseval after removing the trivial character gives exactly
$$
      \frac1n\sum_{j=1}^{p-1}\left|\sum_i u_i\zeta_p^{ij}\right|^2
               =\frac p{p-1}\sum_i|u_i-\bar u|^2.
$$
The geometric mean is at most the root mean square, giving the first height bound. By [the global auxiliary norm and component estimate](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md),
$$
                   N_0/n\ge\frac34+
                           \frac{\log\log q-O_\beta(1)}{4\log q}.
$$
This proves (3). If all coefficients are bounded by an absolute constant then $H_2(u)\ll\sqrt p\ll\sqrt q$. More generally the number of nontrivial weights vanishing modulo $q$ is at most $\lfloor n\log H_2(u)/\log q\rfloor$, by the same integer norm. Thus at least the numerator of (4) of the zero-Selmer components retain a pole. Their jumps are distinct positive integers divided by $p$, proving (4). In all of these cases a surviving negative valuation has denominator exactly $p$ in lowest terms and forces ramification index divisible by $p$ in the field of the value.

To see (5), choose representatives with last coordinate zero and put $L=\lceil q^{A_b/n}\rceil$. The $(L+1)^n$ vectors with the other coordinates in $\{0,\ldots,L\}$ outnumber the $q^{A_b}$ classes in the quotient by the correction ideal. The difference of two distinct representatives in the same class is nonconstant, belongs to the ideal and has the required bound.

There is also a version for coefficients in any one fixed number field $D$, integral away from a fixed denominator and of bounded archimedean absolute value. Outside a fixed set, $D\cap C=\mathbf Q$ because $p$ is the only finite prime ramified in $C$ and tends to infinity, whereas every nontrivial subfield of $C$ is ramified at $p$. At a chosen place above $q$, all sufficiently large $q$ are unramified in $D$. For a nonconstant test in $\mathcal O_D^p$, its Fourier polynomial is nonzero at every primitive root by the same degree argument over $D$. If it is supported on at most $s$ labels with coefficients bounded by $H$ in every complex embedding, its absolute norm from $DC$ to $\mathbf Q$ is at most $(sH)^{[D:\mathbf Q]n}$. Each vanished weight modulo the chosen place contributes at least one $q$ to that norm: over the fixed place of $D$ the $p$th roots already belong to $\mathbf Q_q$, giving different primes of $DC$ for the different weights. The same argument applies after a fixed denominator is cleared. Consequently if $s,H$ are bounded independently of $q$, only $O_{D,s,H}(n/\log q)$ of the $N_0$ poles can be removed. For a test with globally varying support the displayed norm bound still applies with its actual $s,H$. A fixed set of old algebraic coefficients on a bounded number of arbitrarily chosen angular labels cannot remove the moving ramification by cancellation.

The integrality in (1) concerns the actual algebraic moment at the conductor $q$. The lattice formula does not give divisibility at the different angular prime $p$, where the primitive characters coalesce.
