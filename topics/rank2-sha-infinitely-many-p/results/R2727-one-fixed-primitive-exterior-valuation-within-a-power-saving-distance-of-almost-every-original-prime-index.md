# R2727 — One fixed primitive exterior valuation within a power-saving distance of almost every original prime index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-primitive-exterior-valuation-within-a-power-saving-distance-of-almost-every-original-prime-index.md)。以下保留全部证明正文。

# One fixed primitive exterior valuation within a power-saving distance of almost every original prime index

Fix $0<\delta<1/5$ and put $H=X^{1-\delta}$. There is a fixed integer $D_*\ne0$ such that, in every interval $I=[Y,Y+H]$ with $X\le Y\le2X$, all but $O_{B,\delta}(H/\log^B X)$ of its strong-ray prime indices $q$ have at least
$$
                    \gg_{\delta} H/(\log X)^2                       \tag{1}
$$
distinct split primes $Y-2H<\ell<Y-H$ with $v_{\mathfrak l}Q_q=D_*$ at an oriented place above $\ell$. This is the entire valuation of the original global norm-one representative, and $v_{\mathfrak l}W_q=\pm D_*/3$. In particular in a single dyadic interval there is a triangular minor of order $\gg_\delta X^\delta$ with diagonal $D_*$, giving a split injection of this many rows modulo $t^e$ simultaneously for **every** $t\nmid D_*$ and every $e\ge1$. It is already detected above the supports of all periodic short lifts. The selected $q$ may also be taken in any fixed exterior unit progression of modulus coprime to $30$.

## The local classes at a fixed short block

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\mu_3]$, $M=720$. Fix the active pair $(a_0,\beta_0)$ from [the first ordinary coefficient](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md). Here $A=Na_0$ is $144$ or $48$, $N\beta_0=721-A$, and $D_*=72w(a_0,\beta_0)$. We seek triples
$$
                         q=\ell+A r,\qquad r\ \text{prime},
$$
where $r$ splits completely in the $M\mathcal O$ ray field $F$ and $\ell$ has a generator $\rho\equiv\beta_0\bmod M\mathcal O$. With $q\in I$ and $\ell$ in the indicated preceding interval $J_0$, we have $H/A<r<3H/A$ and, for large $X$, $\ell>q/2$. Only $Nb=\ell$ can contribute to $v_{(\rho)}Q_q$, giving the six associates of $\rho$. The complementary coordinate of norm $Ar$ runs over the two orbits of associates obtained from $a_0$ and the two generators of $r$ congruent to one modulo $M\mathcal O$. This gives $D_*$ exactly by the [common prime-index valuation calculation](../notes/2026-12-12-one-prime-hecke-index-simultaneously-separates-any-finite-set-of-the-actual-ordinary-projection-stages.md).

Let $D_0$ be a rational integer supported at $2,3,5$ containing $M$ and a conductor of the maximal abelian subextension of $F/\mathbf Q$. Partition the possible $q$ by their residue $q_*$ modulo $A D_0$. Require $\ell\equiv q_*-A\bmod A D_0$. This fixed unit residue is the norm of a local lift of $\beta_0$ at these primes: modulo $M$ both equal $1-A$, because $q$ is strong. At higher digits use surjectivity of the norm on principal units at the unramified primes two and five and squaring on rational principal units at three. Choosing a prime in the enlarged ray class verifies compatibility with the old Frobenius class. The resulting condition for $\ell$ is a Chebotarev class in $F\mathbf Q(\mu_{A D_0})/\mathbf Q$ (or a fixed finite union). For the allowed $q,\ell$ one has $(q-\ell)/A\equiv1\bmod D_0$, compatible with full splitting of $r$ in $F$.

## Approximating the small prime rather than either long index

Take $G(r)=\log r$ on completely split primes $r\le4H/A$ and zero elsewhere. Use its positive approximation $G^\#$ in [Kane, Theorem 4](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) at length $4H/A$. On $r\equiv1\bmod D_0$ this is a fixed positive multiple of
$$
          \prod_{v<z}(1-1/v)^{-1}\mathbf1_{(r,\prod_{v<z}v)=1},
                           \qquad z=(\log(4H/A))^{L},
$$
with fixed $L$ sufficiently large for the chosen Fourier error. Its Fourier difference from $G$ has supremum $O_E(H/\log^E X)$ for any fixed $E$ upon choosing $L$ accordingly. Let $G_0(\ell)$ be the logarithmic prime weight for the stated $\ell$-class on $J_0$. For the convolutions with $q=\ell+Ar$ Parseval gives
$$
 \sum_q \left|\sum_{\ell+Ar=q}G_0(\ell)(G(r)-G^\#(r))\right|^2
                   \ll_E H^3(\log X)^{2-2E}.                       \tag{2}
$$
Indeed $\sum_\ell G_0(\ell)^2\ll H\log^2 X$, and the multiplier for the shorter variable is evaluated at $A\alpha$, preserving its supremum. This uses no prime estimate for a Fourier transform localized far out at distance $X$.

For each fixed prime $q$ in the chosen part of $I$, count the $\ell$ on $J_0$ for which $r=(q-\ell)/A$ has no prime divisor below $z$. At $v\mid D_0$ it is already a unit. The residue parts at $2,3,5$ include all divisors of $A$. At each other $v<z$ a single unit residue $\ell=q\bmod v$ is excluded among the $v-1$ possible unit classes. The prime $q$ exceeds $z$. The dimension-one lower-bound sieve at level $z^k$, for fixed sufficiently large $k$, gives a logarithmically weighted count $\gg H/\log z$. Indeed its density product $\prod_{v<z,\ v\nmid D_0}(1-1/(v-1))$ is comparable with $1/\log z$.

For the distribution estimate in this sieve, the field $F\mathbf Q(\mu_{A D_0})$ is abelian over $K$, and our Frobenius classes fix $K$. There is an abelian subgroup of index at most two meeting each class. Therefore [Thorner, Theorem 1.1](https://arxiv.org/pdf/1405.5486) gives a positive level of distribution in every interval of length $H$, for $\delta<2/(5\cdot2)$. To accommodate fixed factors in $X,H$, apply the theorem with an intermediate exponent strictly between $\delta$ and $1/5$. The sum of maximum progression errors at the required moduli $\le z^k$ is $O_E(H/\log^E X)$; the moduli are prime to the fixed discriminant. For a squarefree modulus the simultaneous excluded $\ell$-class is a single residue. Thorner's prime-power formulation can be used directly after deleting higher powers: even over all $\le z^k$ moduli their total error is $O(\sqrt X(\log X)^{O(1)})=o(H/\log^E X)$. This verifies the claimed sieve lower bound uniformly in $q$ and in $Y$.

Multiplying by the normalization $\asymp\log z$ shows that the model convolution in (2) is $\gg H$ throughout the prime rows of this block. By (2), outside $O_{B,\delta}(H/\log^B X)$ exceptions the true convolution is $\gg H$ as well. There are only finitely many old residue parts. Each pair weighs $O(\log^2 X)$ and for a fixed $q,\ell$ the prime $r$ is uniquely determined. This proves (1).

## The integral minor

Partition a fixed interior portion of $[X,2X]$ into disjoint groups of length $4H$, putting the row interval of length $H$ in the final quarter and the corresponding column interval $J_0$ in the second quarter. Each row interval contains $\gg H/\log X$ strong-ray primes by the same short-interval theorem. With an additional fixed exterior progression, use the cyclotomic compositum with its modulus, still abelian over $K$ and with compatible Frobenius. The exceptional bound ensures at least one successful row and marked column in each group. A column from a later group exceeds all earlier row indices and has zero valuation there by the definition of $Q_q$. The matrix is therefore lower triangular, with constant diagonal $D_*$. Its square submatrix is invertible over $\mathbf Z/t^e\mathbf Z$ for every $t\nmid D_*$. This also splits the corresponding row span by projection to the selected columns and inversion of this minor. All columns have norm $\asymp X$, above the whole support of [the short direction lifts](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md).

The primitivity here concerns the global representatives and their divisors at the marked exterior primes. Their respective residues at the row primes remain to be determined.
