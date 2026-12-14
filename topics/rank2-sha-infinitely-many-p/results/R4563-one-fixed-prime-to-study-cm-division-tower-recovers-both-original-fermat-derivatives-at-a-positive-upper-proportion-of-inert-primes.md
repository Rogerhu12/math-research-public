# R4563 — One fixed prime-to-study CM division tower recovers both original Fermat derivatives at a positive upper proportion of inert primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-prime-to-study-cm-division-tower-recovers-both-original-fermat-derivatives-at-a-positive-upper-proportion-of-inert-primes.md)。以下保留全部证明正文。

# One fixed prime-to-study CM division tower recovers both original Fermat derivatives at a positive upper proportion of inert primes

Put $K=\mathbf Q(\sqrt{-3})$ and $E=X_0(27):y^2=x^3-432$. There exists a single fixed split prime ideal $(a)$ of $K$ such that, for a set of inert rational study primes $p$ of positive upper density relative to the primes, both actual signed Fermat readings for $q=19,37$ can be recovered to arbitrary $p$-adic precision from points in the **same** old field $K(E[a^\infty])$. The points used are exactly kernels of powers of $a$ on $E$. No $p$-division points are required. A fixed finite list of twenty possible old prime ideals covers a set of positive lower relative density. The choice of the ideal for a given $p$ works for both rows independently of their values.

We use the [actual elliptic expansion and normalized division trace](../notes/2026-12-14-a-convergent-elliptic-partial-fraction-expansion-of-the-original-inert-differential-and-almost-a-prime-of-digits-on-one-wild-fibre.md). Write $Y$ for the ordinary *modular* domain, $S\subset E[p+1]$ for its excluded lifted supersingular centres, and $f=f_{q,p}=\beta/\omega$ for the full original traced differential divided by the invariant differential. The constant we recover, in the normalization of that expansion, is
$$
 \lambda=-\frac{288\deg\Phi}{qc_M}\frac{\log_p\gamma}{p^2\delta^2}B'_q(0).
$$
The existence of this recovery asserts no lower bound on $|\lambda|_p$. Its content concerns the fixed global support, the spectral denominator and the precision of an explicit convergent sequence at that support.

## The tame spectral denominator

For a nonreal integral $b$ of norm greater than one, prime to $p$ and congruent to $1$ modulo $(p+1)$, let
$$
 {\cal B}_bF(P)=(Nb)^{-1}\sum_{[b]R=P}F(R),\qquad
 Q_M(T)=\prod_{n=0}^{M-1}\frac{\bar b T-b^{n+1}}{\bar b-b^{n+1}}.
 \tag{1}
$$
Every denominator is nonzero by complex absolute value for $n>0$ and by $b\ne\bar b$ for $n=0$. Let $D$ be the order of the residue of $b$ in $\mathbf F_{p^2}^{\times}$ and $w=v_p((Nb)^{p-1}-1)$. Suppose $D>p$. The total denominator valuation $s_M$ in (1) satisfies
$$
 s_M\le \frac M D\left(w+\frac1{p-1}\right)+O\big(w+\log_p(M+1)\big).
 \tag{2}
$$
Indeed conjugation on residues is the $p$-power map. The only indices contributing satisfy $n\equiv p-1\bmod D$, all positive. For $\nu_n=b^{n+1}/\bar b$, its norm is $(Nb)^n$. Consequently $v_p(1-\nu_n)\le v_p(1-(Nb)^n)\le w+v_p(n)$ at these indices by lifting the exponent. There are at most $M/D+1$ indices, and there are at most $M/(Dp^j)+1$ also divisible by $p^j$, since $(D,p)=1$. Summing the latter bound up to $\log_p(M+1)$ proves (2).

The true global expansion is $f=\lambda+\sum_{s\in S,n\ge0}d_{s,n}X_n(P-s)$, where $X_n=(-1)^nD_E^nx/(n+1)!$, $D_E=d/\omega$. All $s$ are fixed by $b$. The division-trace identity gives eigenvalue $\nu_n$ on each translated column, and the eigenvalue of constants is one. Thus $Q_M(1)=1$ and the first $M$ columns vanish *exactly*. On $Y$ the individual remaining columns prior to application of the operator have valuation at least
$$
 A_p n+2/(3(p+1))-2-v_p(n+1),\qquad
 A_p=1/(3(p+1))-1/(p^2-1).
$$
Since $\nu_n$ is a unit, applying (1) costs at most $s_M$. The trace preserves the ordinary domain because $b$ fixes all excluded centres, and is integral there, since $p\nmid Nb$. We obtain
$$
 v_Y(Q_M({\cal B}_b)f-\lambda)
 \ \ge\ \left(A_p-\frac{w+1/(p-1)}{D}\right)M-O_p(w+\log(M+2)).
 \tag{3}
$$
For instance $\log(n+1)\le\log(M+1)+(n-M)/(M+1)$ for $n\ge M$ gives the tail estimate for large $M$ at fixed $p$. Alternatively one may always use the exact lower bound $\inf_{n\ge M}\{A_p n+2/(3(p+1))-2-v_p(n+1)\}-s_M$.

For each sufficiently large inert $p$ separately, the positive slope condition is automatic for some $b$. Choose a primitive residue modulo $p$, lift modulo $p^2$ so that $w=1$, and impose $b\equiv1\bmod(p+1)$ by CRT. Varying the lift by $1+pz$ changes the first norm digit by the surjective finite-field trace. Then $D=p^2-1$, and $\nu_0\ne1$ already on residues. What follows makes the external division prime independent of $p$ on a positive proportion.

## A large divisor of $p+1$ and the exponent of the old markings

We give the elementary density estimates, including the exponent lost when $b$ is forced to fix the markings. There is an absolute $c>0$ such that $\gg X/\log X$ primes $cX<p\le X$ satisfy
$$
 p\equiv-1\bmod3,\qquad l=P^+(p+1)>X^{3/5}.
 \tag{4}
$$
Here and below the positive implicit constant can be fixed *before* the twenty auxiliary primes are chosen. One can use the stronger [published fixed-progression estimate](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md). For completeness, the lower exponent in (4) needs only Bombieri–Vinogradov and ordinary Brun–Titchmarsh. Expand $\sum_{p\le X,\ p=-1\ (3)}\log(p+1)\sim X/2$ into prime-power divisor weights. The repeated powers cost $o(X)$: below $\sqrt X$ use Brun–Titchmarsh and convergence of the weighted prime-power series for exponents at least two, above it use $X/d+1$ and the elementary count $O(\sqrt X\log X)$ of such powers. The fixed factor $3$ also costs $o(X)$. Prime factors $l\le\sqrt X$ cost $(1/2+o(1))X/2$ by Bombieri–Vinogradov up to $\sqrt X/\log^B X$ at moduli $3l$ and Brun–Titchmarsh in the short remainder. Between $\sqrt X$ and $X^{3/5}$, Brun–Titchmarsh at modulus $3l$ and partial summation give at most
$$
 \left(2\int_{1/2}^{3/5}\frac{dt}{1-t}+o(1)\right)\frac X2
  =\left(2\log(5/4)+o(1)\right)\frac X2.
$$
This is strictly less than $X/4$. The remaining mass gives (4) after removing $p\le cX$ for small fixed $c$ by the prime number theorem.

Choose twenty sufficiently large distinct split rational primes $\ell_i=a_i\bar a_i$, with $a_i\in\mathcal O_K$, so that deleting $p\equiv-1\bmod\ell_i$ for all $i$ together removes less than half the lower bound just proved. This uses the prime number theorem in each fixed progression and the fact that the $\ell_i$ may be taken arbitrarily large. Exclude also the finitely many bad primes. Set $m=(p+1)/l$, $e=\exp((\mathcal O_K/(p+1))^\times)$, $e_m=\exp((\mathcal O_K/m)^\times)$. For large $X$, $m\le2X^{2/5}<l-1$. The prime $l$ occurs just once, and
$$
 e\mid \mathrm{lcm}(e_m,l^2-1),\qquad l\nmid e,\quad p\nmid e.
$$
Indeed at a rational prime $u\mid m$ the residual orders divide $u^2-1$ and extra factors are powers of $u$. Each $u+1<l$. These assertions include the ramified prime $3$. At $l$ the group has order exponent dividing $l^2-1$, and $p$ divides neither $l-1$ nor $l+1$ since $l\le(p+1)/2$. Also $e_m\le m^2$.

Put $\varepsilon=1/200$. With $o(X/\log X)$ exceptions,
$$
                         \gcd(e,p-1)\le X^{2\varepsilon}.                 \tag{5}
$$
In fact $\gcd(l^2-1,p-1)\mid m^2-4$ since $ml=p+1$. For each $m>2$, either large gcd from $e_m$ or $|m^2-4|$ would require one of the $X^{o(1)}$ divisors $d>X^\varepsilon$ of these fixed integers to divide $ml-2$. Necessarily $\gcd(m,d)\le2$, giving $O(X/(m d)+1)$ possible $l$ for this $m,d$. Summing gives $O(X^{1-\varepsilon+o(1)}+X^{2/5+o(1)})$. In (4), $3\mid m$ and $2\mid m$ once $l>3$, so $m\ge6$. This proves (5).

For each of our finitely many $i$ the order of $\ell_i$ modulo $p$ is at least $X^{1/2-\varepsilon}$ outside $O_{\ell_i}(X^{1-2\varepsilon}/\log X)$ exceptions: count prime divisors of the product of $\ell_i^j-1$ up to that bound. Likewise the norm-one residue of $a_i/\bar a_i$ has order divisible by $l$ except at $O_{a_i}(X^{4/5}/\log X)$ primes. Otherwise its order divides $m$, and $p$ divides the nonzero integer $N(a_i^m-\bar a_i^m)$, whose logarithm is $O_{a_i}(m)$. The split prime ideals $(a_i)$ and $(\bar a_i)$ are distinct, so none of those differences vanish in characteristic zero.

Take $b_i=a_i^e$. It fixes all old centres, is nonreal, and is a $p$-unit. The norm order of $b_i$ modulo $p$ is at least $X^{1/2-3\varepsilon}$ by (5), and its anti-norm order still contains $l$. The former divides $p-1$, prime to $l$. Both divide the order $D_i$ of $b_i$. Thus
$$
                     D_i> X^{\,3/5+1/2-3\varepsilon}.
$$
It remains to bound the depth $w_i=v_p((Nb_i)^{p-1}-1)=v_p(\ell_i^{p-1}-1)$, where the equality uses $p\nmid e$. If $w=\min_i w_i$, all twenty rational $\ell_i$ belong modulo $p^w$ to the subgroup of roots of $x^{p-1}=1$, of order $p-1$. The products $\prod_i\ell_i^{k_i}$ with $0\le k_i\le\lceil p^{1/20}\rceil$ are distinct integers and number more than $p-1$. Two coincide modulo $p^w$, giving $w\log p\ll_{\ell_1,\ldots,\ell_{20}}p^{1/20}$. Choose an $i$ attaining the minimum. Then
$$
           (w_i+1/(p-1))/D_i=o(1/p),\qquad
           A_p-(w_i+1/(p-1))/D_i>1/(4p)
$$
for all sufficiently large retained $p$. Equation (3) therefore converges with positive linear precision at each such prime. The union of the twenty choices has positive lower relative density by (4) for all large $X$ and the exceptional bounds above. Some one choice has positive upper relative density, as asserted. This argument makes no individual non-Wieferich assumption.

## Field of definition and costs

At $P=O$, the $k$th term $(\mathcal B_b^k f)(O)$ is the normalized full sum at all $E[b^k]=E[a_i^{ek}]$, with degree $\ell_i^{ek}$. These points all lie in the indicated single ray division tower. They are ordinary as moduli points: their orders are powers of $\ell_i\nmid p(p+1)$, hence their reductions cannot hit any excluded centre in $E[p+1]$; the common origin is an ordinary cusp. The true differential still depends on the study prime. For an algebraic finite calculation one may instead evaluate its [global rational harmonic approximant](../notes/2026-12-14-linear-pole-growth-at-all-precisions-for-the-actual-inert-fermat-differential-by-two-ended-logarithmic-interpolation.md). If its ordinary-domain error is divisible by $p^{h+s_M}$, the error after the polynomial trace is divisible by $p^h$. No further loss comes from the normalized prime-to-$p$ kernel sums.

A common algebraic integer clearing every coefficient multiplying individual values at these kernels is
$$
                    (Nb)^M\prod_{n<M}(\bar b-b^{n+1}).
$$
Its logarithmic absolute norm is $O((M+1)^2\log(2Nb))$, thus $O_{\ell_i}(e(M+1)^2)$ in the fixed tower, with $e\le(p+1)^2$. Equivalently one may retain an integral numerator away from the fixed prime $\ell_i$ by using the polynomial $\prod_{n<M}(1-\bar b b^{-n-1}T)$ and carrying its value at $1$ on the constant side. Its complex coefficient $\ell^1$ norm is at most $\prod_{n<M}(1+|b|^{-n})$, uniformly bounded for $|b|\ge\sqrt2$. For the normalized polynomial in (1) the corresponding bound is $\prod_{n<M}(1+|\nu_n|)/|1-\nu_n|$, bounded independently of $M$ for fixed $b$. Both assertions concern the filter coefficients. An external height bound on the rational harmonic approximants at the division points, in particular at primes where a section meets one of their Hasse poles, is a separate question. The argument gives full precision at the study place with a fixed prime supporting the points. It does not prove nonvanishing of either central derivative.
