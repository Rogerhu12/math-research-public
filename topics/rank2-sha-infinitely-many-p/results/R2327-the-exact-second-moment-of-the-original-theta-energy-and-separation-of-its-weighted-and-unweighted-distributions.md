# R2327 — The exact second moment of the original theta energy and separation of its weighted and unweighted distributions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-second-moment-of-the-original-theta-energy-and-separation-of-its-weighted-and-unweighted-distributions.md)。以下保留全部证明正文。

# The exact second moment of the original theta energy and separation of its weighted and unweighted distributions

Let $C=s_{225}$, $d=90$, $a=\pi d/\operatorname{area}(\mathbf C/\Lambda)$ and $b_n=|C^{(n)}(0)|^2/(n!a^n)$ in the original Néron variable. Use the [weight-one Hermitian form and its cusp constants](../notes/2026-12-12-square-root-discrepancy-for-the-original-theta-energy-at-moving-split-prime-cusps-and-in-fixed-angular-progressions.md)
$$
 B(w)=\sum_{n\ge0}b_n w^n=(1-w)^{-1}f(\tau(w)),\qquad
 \tau_*=\frac{i}{2d\sqrt3},\qquad y_*=\operatorname{Im}\tau_* .
$$
In particular $a_0(f)=\mu>0$, the compact mean of $e^{-a|z|^2}|C(z)|^2$. Fix a principal level $N\ge3$ for $f$, killing its multiplier. For a primitive residue row $\rho=(c,h)\bmod N$, which means $\gcd(c,h,N)=1$, put $H_\rho=a_0(f|_1\gamma^{-1})$, where $\gamma$ has a primitive integral bottom row reducing to $\rho$. This depends only on the residue: two completed matrices with the same bottom row modulo $N$ have top rows differing modulo $N$ by a multiple of that row. Indeed the difference of top rows has determinant zero with a unimodular row and so is a multiple of it over $\mathbf Z/N$. Left translation changes the top row by that multiple and preserves the constant at infinity. The remaining change is in $\Gamma(N)$, which is normal. Define
$$
 D_C=\frac{\pi}{y_* N^2}
       \prod_{p\nmid N}(1-p^{-2})
       \sum_{\rho\ {\rm primitive}\bmod N}|H_\rho|^2>0 .
$$
Then
$$
                  \sum_{n\le X} b_n^2\ \sim\ \frac{D_C}{2}X\log X.   \tag{1}
$$
The [angular second-moment theorem](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md) gave the upper bound $O(X\log X)$ and positive first moments in fixed progressions. The [finite Fock Gram theorem](../notes/2026-12-10-finite-fock-gram-bounds-on-simultaneously-growing-native-progressions-of-the-original-theta-moments.md) gave nondegeneracy with a growing stride and finitely many fixed prime rotations. Formula (1) identifies the full leading constant from the actual scalar form $f$.

For each fixed $t,T>0$ there are also the distribution bounds
$$
 \#\{n\le X:b_n\ge t\}\ll_{C,t}\frac{X}{\log\log X},\qquad
 \sum_{\substack{n\le X\\b_n\le T}} b_n
                  \ll_{C,T}\frac{X}{\log\log X}.                     \tag{2}
$$
In particular $b_n$ tends to zero in natural density, including on the six-divisible weights. Almost all its mass comes from terms exceeding each fixed threshold. Both statements concern the genuine nonnegative energy, including its original archimedean normalization.

## Summing the original cusp energies

Take $X\ge2$, $r=e^{-1/X}$. For a primitive bottom row modulo simultaneous sign, put $v=h+c\tau_*$, $q_v=|v|$, $\eta_v=v/\bar v$, $A_v=H_\rho/v$. The preceding cusp calculation gives
$$
 Y_v=\frac{y_*(1-r^2)}{q_v^2|1-r e^{i\theta}/\eta_v|^2}.
$$
The arcs $Y_v>Y_0$ for a fixed $Y_0>2$ are disjoint. On their union approximate $B(re^{i\theta})$ by $A_v/(1-re^{i\theta}/\eta_v)$ on the corresponding arc; on the complement approximate it by zero. Denote the resulting function by $P_r$. The cusp Fourier expansions and the compact part of a modular fundamental domain give $|B-P_r|\ll_C\sqrt X$ uniformly, by the estimates establishing the square-root discrepancy theorem.

Use normalized angular measure. The full-circle squared norm of each individual pole is $|A_v|^2/(1-r^2)$. For all $q_v\le c_0\sqrt X$, with fixed $c_0$ small enough, the arc $Y_v>Y_0$ contains the interval $|\theta-\arg\eta_v|<c_1/(q_v\sqrt X)$. This follows by bounding $|1-r e^{it}|^2\le(1-r)^2+t^2$ and choosing both constants sufficiently small. The squared norm omitted outside that interval is $O_C(\sqrt X/q_v)$, by integration of $q_v^{-2}t^{-2}$. The sum of these losses is $O_C(X)$ because the fixed lattice has $O(Q^2)$ vectors of length at most $Q$ for $Q$ above its minimum. All remaining arcs are supported on $c_0\sqrt X<q_v<C_1\sqrt X$ by the formula for $Y_v$. Their total squared norm is at most $O_C(X)$ by the same counting bound and the full-circle pole integrals. Consequently
$$
 \|P_r\|_2^2
  =\frac1{1-r^2}\sum_{q_v\le c_0\sqrt X}|A_v|^2+O_C(X).             \tag{3}
$$

For one primitive residue row $\rho\bmod N$, counting all signed rows with $q_v\le Q$ gives
$$
 \frac{\pi Q^2}{y_*N^2}\prod_{p\nmid N}(1-p^{-2})
                         +O_N(Q\log(2Q)+1).
$$
Indeed use Möbius inversion on the common divisor, which is prime to $N$. For each divisor $k$ the translated congruence lattice in the ellipse of radius $Q/k$ has its area count with error $O_N(1+Q/k)$ by boundary cells. Only $k\ll_N Q$ are needed, and the tail of the sum of $k^{-2}$ costs $O_N(Q)$. Exclude the zero vector, whose residue is nonprimitive since $N\ge3$. Halve the sum of the signed counts because $|H_{-\rho}|^2=|H_\rho|^2$. Partial summation then yields
$$
                     \sum_{q_v\le Q}|A_v|^2=D_C\log Q+O_C(1).
$$
The row $(0,1)$ already has $H_{(0,1)}=\mu$, giving strict positivity. Formula (3), the error $\|B-P_r\|_2\ll_C\sqrt X$, Cauchy–Schwarz and Parseval now give
$$
 \sum_{n\ge0} b_n^2e^{-2n/X}
           =\frac{D_C}{4}X\log X+O_C\big(X\sqrt{\log(2X)}\big).      \tag{4}
$$

For completeness apply the elementary Laplace Tauberian argument to the nonnegative sequence in (4). Its transform at $s\downarrow0$ is asymptotic to $(D_C/2)s^{-1}\log(1/s)$. On $[0,1]$ place masses $b_n^2e^{-n/X}/(X\log X)$ at $e^{-n/X}$. Their moment of index $k\ge0$ tends to $D_C/(2(k+1))$. Polynomial approximation on the compact interval yields weak convergence to $(D_C/2)\,dt$. Testing $1/t$ on $[e^{-1},1]$ is valid because the endpoints carry no limiting atoms. This proves (1).

## A statistic separating the two samplings

Take the split primes $\ell$ of the fixed strong ray, selecting one generator $\varpi_\ell\equiv1\bmod 12dN\mathcal O_K$ per such rational prime. This set has positive Dirichlet prime density with the Mertens estimate
$$
    S_Y=\sum_{\ell\le Y}\frac1\ell \asymp_C \log\log Y
$$
by the prime ideal theorem in the fixed ray class and partial summation. Conjugation preserves the modulus and the identity ray class, and prime ideals of inert degree two contribute a convergent sum. Put $\eta_\ell=\varpi_\ell/\bar\varpi_\ell$, $z_\ell(n)=e^{i\arg\varpi_\ell}\eta_\ell^n$ and
$$
                  Z(n)=\sum_{\ell\le Y}
                         \frac{\operatorname{Re}z_\ell(n)}{\sqrt\ell}.
$$
On the independent product of unit circles compare Haar probability with the probability under which the $z_\ell$ have independent Poisson kernels centered at the real parameter $\ell^{-1/2}$. The latter means that $\mathbb E z_\ell^k=\ell^{-|k|/2}$ for every integer $k$. The Haar expectation of $Z$ is zero, the Poisson expectation is $S_Y$, and both variances are at most $S_Y$ by independence.

We compare polynomials of total trigonometric degree at most two for these two products with the averages over $0\le n\le m=\lfloor X\rfloor$, unweighted and weighted by $b_n/\mu$, respectively, dividing both sums by $m+1$. The constant term of the weighted empirical distribution is $1+O_C(X^{-1/2}\log^3(2X))$. For a monomial in the $z_\ell$ with signed exponents $k_\ell$ and $0<\sum|k_\ell|\le2$, form
$$
 \alpha=\prod_{k_\ell>0}\varpi_\ell^{k_\ell}
                   \prod_{k_\ell<0}\bar\varpi_\ell^{-k_\ell}.
$$
This has no rational prime divisor, is on the same ray and has $|\alpha|\le Y$. Its representation $h+c\tau_*=\alpha$ has primitive bottom row: any common divisor outside $6d$ would divide it as an element of $\mathcal O_K$, and its coordinates satisfy $h\equiv1\bmod6dN$, $c\equiv0\bmod N$. Its direction equals the product of the $\eta_\ell^{k_\ell}$. Hence (6) of the square-root discrepancy theorem supplies the weighted model moment, including the compensating phases in $z_\ell$, to error $O_C(X^{-1/2}\log^3(2X))$ for $Y\le c_0\sqrt X$. The direction differs from one by at least a constant times $1/Y$ by primitive cusp separation from $(0,1)$, or by the imaginary part of $\alpha$. The ordinary geometric sum therefore gives the Haar moment to error $O_C(Y/X)$.

Set $Y=X^{1/4}$. The sums of the absolute Fourier coefficients of $Z^2$ and $(Z-S_Y)^2$ are $O_C(Y)$ because $\sum_{\ell\le Y}\ell^{-1/2}\ll\sqrt Y$. Thus the empirical unweighted mean of $Z^2$ and the empirical weighted mean of $(Z-S_Y)^2$ are $O_C(S_Y+1)$. Chebyshev's inequality shows that $Z>S_Y/2$ has unweighted mass $O_C(S_Y^{-1})$ while its complement has weighted mass $O_C(S_Y^{-1})$. For the first inequality in (2) count at most all indices in this event, and use $b_n/t$ to majorize the desired count on the complement. For the second use the bound $T$ on the event and all the weighted mass on its complement. This proves both inequalities. Neither a real second moment nor the local complex phase of a split-prime rotation controls the principal $p$-adic derivative by itself.
