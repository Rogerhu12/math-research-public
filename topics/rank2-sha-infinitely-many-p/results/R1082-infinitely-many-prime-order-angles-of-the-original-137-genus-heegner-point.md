# Infinitely many prime-order angles of the original 137-genus Heegner point

状态：已证明。这里的非零是原整标记 Heegner 点非挠及相应复 $L$ 函数的精确消失阶。辅助圆的阶为真素数，随辅助导子无界增长。

Let $I=\mathbf Q(i)$ and $K=\mathbf Q(\sqrt{-7})$. Write $\psi_D$ for the Gaussian Hecke character of the congruent-number curve $E_D$, with analytic centre $s=1$. For all large $x$ there are $\gg x/\log x$ primes $q\le x$, inert in both $I$ and $K$, with the following properties. There is a prime $p>x^{67/100}$ dividing $q+1$. In particular $p\parallel q+1$. For every Gaussian anticyclotomic character $\eta$ of exact order $p$ on the conductor-$q$ ring class circle,
$$
\operatorname{ord}_{s=1} L(\psi_{137}\eta,s)=1,
\qquad L(\psi_{959}\eta,1)\ne0 .
$$
The original 137-genus Heegner point for the weight-two Gaussian representation $\mathrm{AI}_{I/\mathbf Q}(\psi_1\eta)$ is nontorsion. The test uses both original horizontal $32$ markings with the comparison in the preceding Gaussian-angle theorem and the complete ramified genus test at $137$, comprising all 136 off-apartment neighbours. In particular the angle is faithful on the $p$-primary quotient of the actual ring class circle. The cofactor bound and coprimality make this a statement after the entire prime-to-$p$ projection.

## A fixed progression in the large-prime-factor argument

For each fixed $M\ge1$,
$$
\#\{q\le x:\ q\ \mathrm{prime},\quad q\equiv-1\pmod M,\quad P^+(q+1)>x^{67/100}\}
 \gg_M x/\log x .
\tag{1}
$$
The residue $-1$ is also the shift that defines the large prime factor. This equality allows the mean Brun–Titchmarsh estimate to be applied to the composite moduli $M\ell$ with the **fixed** residue $-1$.

Use the established bounds for almost all integer moduli for this fixed residue. Konyagin, Pomerance and Shparlinski, *On the distribution of pseudopowers*, Canad. J. Math. 62 (2010), pp. 586–589, (3.7), the proof of Lemma 3.2 and the numerical integration in Lemma 3.3, give an admissible nondecreasing majorant $C$ with
$$
\int_{1/2}^{0.6759}C(u)\,du<0.49999 .
\tag{2}
$$
The estimates for the fixed residue arise from Fouvry and Baker–Harman. For the dyadic almost-all-moduli statement with the fixed class $a\ne0$, see also P. Xi, *How strong can primes be*, Acta Arith. 179.4 (2017), pp. 363–374, Lemma 3.2 and §4.1. Only the fixed class $a=-1$ is used here. The fixed factor $M$ is independent of $x$.

The prime number theorem in the fixed progression gives
$$
\sum_{q\le x,\ q\equiv-1\ (M)}\log(q+1)=(1+o(1))x/\phi(M).
$$
All sums over $q$ below are over primes. Expand $\log(q+1)=\sum_{\ell^k\mid q+1}\log\ell$. Terms with $k\ge2$ cost $o(x)$. For $\ell^k\le\sqrt{x}$ ordinary Brun–Titchmarsh, with the $M$ condition discarded, gives $O(x/\log x)$ since $\sum_{\ell,k\ge2}\log\ell/\phi(\ell^k)$ converges. Above $\sqrt{x}$ use $(x/\ell^k+1)\log\ell$. For the first term the tail of the same convergent series tends to zero. The sum of the second terms is $O(\sqrt{x}\log^2 x)$. The finitely many $\ell\mid M$ at $k=1$ contribute $O_M(x/\log x)$.

For $\ell\nmid M$, the two conditions on $q$ are equivalent to $q\equiv-1\bmod M\ell$. Up to $\ell\le x^{1/2}/(M\log^B x)$ Bombieri–Vinogradov and partial summation give
$$
(1/2+o(1))x/\phi(M).
$$
Indeed the sum of the error terms with weights $\log\ell$ is $o(x)$ if $B$ is sufficiently large, and the main sum is $\operatorname{Li}(x)\sum_\ell\log\ell/[\phi(M)(\ell-1)]$. The transition to $\sqrt{x}$ costs $O_M(x\log\log x/\log x)$ by ordinary Brun–Titchmarsh.

In the range $\sqrt{x}<\ell\le x^{67/100}$ apply the almost-all-moduli upper bound to $M\ell$. In a dyadic interval $D<M\ell\le 2D$, at most $O_A(D/\log^A x)$ of the admissible moduli can be exceptional. For those of shape $M\ell$, ordinary Brun–Titchmarsh and $\phi(M\ell)=\phi(M)(\ell-1)$ show that the total exceptional cost over all such intervals is $O_M(x/\log^{A-1}x)$. For the remaining terms the ordinary prime sum of $\log\ell/(\ell-1)$ gives, exactly as in the partial summation in Konyagin–Pomerance–Shparlinski (proof of Lemma 3.2),
$$
\sum_{\sqrt{x}<\ell\le x^{67/100}}\log\ell\;\pi(x;M\ell,-1)
\ \le\
\frac{x}{\phi(M)}\left(\int_{1/2}^{67/100}C(u)\,du+o(1)\right).
$$
One can take upper Riemann sums on a fixed mesh, using the dyadic almost-all estimate on each interval, and then refine the mesh. The fixed factor $M$ shifts endpoints in the exponent by $O_M(1/\log x)$. By (2) a positive proportion of the total logarithmic mass still has $\ell>x^{67/100}$. Every $q$ contributes at most $\log(x+1)$ to this remaining mass, proving (1).

## Actual prime-order specializations

Set $M=28$. Quadratic reciprocity gives $(-7/q)=(q/7)=-1$, and $q\equiv3\bmod4$ gives $(-1/q)=-1$. Fix $0<\delta<67/100-2/3$. In each dyadic range $Q<q\le2Q\le 2x$ occurring up to $x$, the preceding [full Gaussian-angle theorem](R1082-the-original-137-genus-cartan-heegner-point-at-large-gaussian-orders.md) for $p>Q^{2/3+\delta}$ has at most $O_\delta(Q^{1-c_\delta})$ exceptional $q$. Summing those bounds costs $O_\delta(x^{1-c_\delta})$, which is $o(x/\log x)$. For each remaining $q$ of (1), the true Gaussian circle has order $(q+1)/2$, with unique quotient of order $p$ and prime-to-$p$ kernel. The primitive-character statement of that theorem therefore applies to *every* nontrivial angle of this quotient. It proves the two analytic assertions and nonvanishing of the specified genus point. The primes $p$ are unbounded since $p>x^{67/100}$.

The argument permits any fixed extra divisibility $M\mid q+1$. For example, requiring $137\mid M$ gives $(137/q)=+1$. The estimate above supplies neither a separate negative $137$ Frobenius prescription nor an ordinary splitting prescription for the growing primes $p$. The theorem controls the complex rank and the nontorsion of the marked point. Its index at $(1-\zeta_p)$ and the normalized first logarithmic moment at $p$ remain to be determined.

Primary references: [Konyagin–Pomerance–Shparlinski, published article](https://doi.org/10.4153/CJM-2010-020-4), [Ping Xi, fixed-residue mean Brun–Titchmarsh and weighted shift](https://www.impan.pl/shop/en/publication/transaction/download/product/92216), [Fouvry, Théorème de Brun–Titchmarsh: application au théorème de Fermat](https://eudml.org/doc/143202).
