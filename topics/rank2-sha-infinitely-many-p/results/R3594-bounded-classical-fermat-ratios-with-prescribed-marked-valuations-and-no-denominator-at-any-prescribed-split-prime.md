# R3594 — Bounded classical Fermat ratios with prescribed marked valuations and no denominator at any prescribed split prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-bounded-classical-fermat-ratios-with-prescribed-marked-valuations-and-no-denominator-at-any-prescribed-split-prime.md)。以下保留全部证明正文。

# Bounded classical Fermat ratios with prescribed marked valuations and no denominator at any prescribed split prime

Use the ideal-character notation of the [rational factorial-weight comparison](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md). Set
$$
  C_\xi(m)=L_K(D^{2m+1}\xi,m+1),\qquad
  A_n(m)=C_{\nu_n}(m)/C_{\nu_n^{-1}}(m)\qquad(n=19,37;\ 6\mid m).
$$
Fix a sufficiently large positive $m_*$ divisible by six. All sufficiently large positive sixfold weights have nonzero values in these ratios, and $a_n(m)=A_n(m)/A_n(m_*)$ is positive and rational. This time the numerator and denominator use the **same primitive conductor**, and the denominator specializes at the original weight to the rank-zero inverse cubic twist.

Fix one of the two targets. For every finite set $S$ of split rational primes of $K$, including $n$ if desired, there are finite integers $s_{n,p}\ge1$, constants $c_{n,p}$, and thresholds $h_p$ such that
$$
           v_p a_n(m)=s_{n,p}\,v_p(m)+c_{n,p}
                    \quad(p\in S)                                      \tag{1}
$$
whenever $p-1\mid m$ and $v_p(m)\ge h_p$ for all $p\in S$ and $m$ is sufficiently large. At retained study primes $s_{n,p}$ is precisely the original anticyclotomic Katz order $r_{n,p}$. The thresholds can ensure that no prime of $S$ divides the reduced denominator.

There is an archimedean size bound on the **same weights**, uniform in all those prescriptions. For every fixed $\epsilon>0$ and every sufficiently large $X$, in each residue class imposing the prescriptions and the sixfold weight condition there are
$$
      \gg_\epsilon \frac{X}{M^2(\log X)^5}
       \quad\text{distinct }X\le m\le2X,\qquad 0<A_n(m)\le1+\epsilon,    \tag{2}
$$
where $M$ is the modulus of the class. The estimate holds for $6\mid M$, the residue zero modulo six, and $M\le\exp(c\sqrt{\log X})$ with a sufficiently small absolute $c$ (for fixed $n$ and fixed desired error exponent). In particular, writing $a_n(m)=P/Q$ in positive lowest terms on these weights gives the genuine lower bound
$$
      Q\ \ge\ \frac{A_n(m_*)}{1+\epsilon}
                       \prod_{p\in S}p^{\,s_{n,p}v_p(m)+c_{n,p}},
                  \qquad (Q,\prod_{p\in S}p)=1.                         \tag{3}
$$
This remains available after imposing exact deep valuations by congruences modulo $p^{h+1}$. Both targets satisfy this assertion separately. A simultaneous variant with a common reference is given below.

## The local comparison at every split prime

By multiplication of CM periods, the high complex ratios at different weights on the same pair differ by a factor in $K^\times$. They are real. Greenberg gives nonvanishing for large weights; positivity also follows from Lapid–Rallis, Theorem 1. Indeed the unitary induction of the Hecke character is cuspidal and has trivial central character. Its degree-two exterior square is trivial, hence it is symplectic. These statements apply both to the positive-sign targets and to the rank-zero references. [CM periods and sign verification](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md), [Lapid–Rallis](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf)

At a split $p$ evaluate the primitive Katz measures for the two characters
$$
   \chi_{\xi,m}=(D^{2m+1}\xi)^{-1}N^m=(D\xi)^{-1}(\bar D/D)^m
$$
with identical period choices. The group-ring coordinate for the variable factor on $p-1\mid m$ is $(1+p)^{e_pm}-1$ with $e_p\ne0$. If $p\ne n$ the two completed local corrections are each $1+O(p^m)$ for $m>0$, by the two Euler factors in the linked comparison. At $m=0$ neither completed factor vanishes: its unramified complex Frobenius parameters come from weight one and have absolute value $\sqrt p$ or its inverse.

At $p=n$, take the prime-to-$p$ part of the conductor as the tame Katz modulus and retain the finite local characters when evaluating the measure. Both characters at each of the two places have conductor exponent one. The complete local correction at the marked place is the inverse local epsilon factor, and there is no Euler factor at the other ramified place. The unramified change $\rho_m=(\bar D/D)^m$ multiplies both epsilon factors by the same factor. Indeed in the local Gauss-sum formula an unramified multiplier is one on units and evaluates on exactly the same power of a uniformizer, determined by the conductor exponent and the fixed additive character. Thus the ratio of the completed local factors is **constant in $m$**, including at zero. This cancels the possible linear-in-weight valuation at the old prime.

At every split $p$ the companion series therefore has nonzero central value, by the rank-zero complex centre. The target series has zero central value and is nonzero by its high specializations. After dividing out its finite order $s_{n,p}$, its analytic quotient by the companion has nonzero value at zero. Substitution of the above coordinate proves (1), with the rational normalization $A_n(m_*)$ absorbed into $c_{n,p}$. At retained primes the companion in this ratio has the same nonzero centre as in the crossed comparison, so the order is the specified $r_{n,p}$. This also explains why an old prime of additive reduction on the rational cubic can be removed from the denominator here. No Selmer consequence at that old prime is needed. [Katz interpolation including ramified characters, Theorem 2.1.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)

## Effective first moments on the sixfold weight progressions

Put $\eta=\chi_{-3}$. Write $N_\xi$ for the fixed conductor of the induced form, $b_\xi=2\pi/\sqrt{N_\xi}$, and $V_m(y)=e^{-y}\sum_{j=0}^m y^j/j!$. Greenberg's convergent formula (1) in §2 at the positive self-dual centre becomes twice the real part of
$$
 \sum_{(\mathfrak a,\mathfrak f_\xi)=1}
  \frac{D(\mathfrak a)\xi(\mathfrak a)}{N\mathfrak a}
        \left(\frac{D(\mathfrak a)}{\bar D(\mathfrak a)}\right)^m
                          V_m(b_\xi N\mathfrak a).                       \tag{4}
$$
The conductor and sign are fixed on $6\mid m$. The conjugate ideals give conjugate terms. For $\xi=\nu_n^{\pm1}$, uniformly in $6\mid M$, $r\equiv0\bmod6$ and $M$ in the range of (2), one has for any fixed $A>0$
$$
 \frac{1}{H}\sum_{\substack{X\le m\le2X\\m\equiv r\bmod M}} C_\xi(m)
    =2L(1,\eta)(1-1/n)+O_A((\log X)^{-A}),                              \tag{5}
$$
where $H$ is the number of indices in the progression in the interval. For $\xi=1$ the constant is $2L(1,\eta)$. Greenberg's §2, (4)–(6), already gives the fixed-progression Abel means. We give a finite interval estimate for the split Eisenstein lattice. [Greenberg, Inventiones 79 (1985), pp. 83–87](https://doi.org/10.1007/BF01388657)

Every ideal has a generator $k\gamma$ with $k$ a positive rational integer and $\gamma$ primitive in the rank-two Eisenstein lattice, taken in a fixed half-open unit sector. Restrict to norms $\le C X$ for sufficiently large fixed $C$: the omitted tail in (4) is exponentially small by the exponential bound for the Poisson lower tail with mean $b_\xi N\mathfrak a$ and threshold $m\le2X$. The diagonals have $\gamma/\bar\gamma$ a root of unity. A line with this property has direction an integer multiple of $\pi/6$, since the only roots of unity in $K$ are the sixth roots. The rays outside the unit orbit of the rational line have primitive generator divisible by the prime over $3$ and are excluded. The surviving summands before the factor two are $\eta(k)/k$ with $(k,n)=1$, weighted by $V_m(b_\xi k^2)$. They sum to $L(1,\eta)(1-1/n)+O(X^{-1/2})$: for $k<c_0\sqrt X$ with small fixed $c_0$ the weight differs from one exponentially little, and the remaining weighted and unweighted tails use the bounded partial sums of the nonprincipal periodic character, along with monotonicity of $V_m(b_\xi k^2)/k$ in $k$. Removing the condition at $n$ gives the stated constant for the untwisted reference.

For a nonreal primitive ray put $\rho=\gamma/\bar\gamma$ and $\theta=\arg(\rho)/(2\pi)$. On $6\mid m$ the angular factor in (4) is $\rho^m$, as the finite unit is killed. For fixed $k,\gamma$ the $V_m$ increase in $m$ and are bounded by one. Summation by parts along the progression therefore bounds the absolute normalized angular sum by $O(\min(1,(H\|M\theta\|)^{-1}))$. The absolute sum over $k$ costs at most $O(\log X)/|\gamma|$.

For $R\le|\gamma|<2R$ the phases of distinct primitive directions have circular spacing $\gg R^{-2}$. In fact the area of a nonparallel parallelogram in the lattice is at least the covolume and sector representatives exclude the parallel duplicates. Hence
$$
 \#\{\gamma:R\le|\gamma|<2R,\ \|M\theta\|\le\delta\}
                    \ll M+R^2\delta \qquad(0\le\delta\le1/2).
$$
Splitting into dyadic distances from the $M$ roots bounds the sum of the preceding minima by $O(M+R^2\log(2H)/H)$. Over dyadic $R\ge R_0=M(\log X)^{A+2}$ through $O(\sqrt X)$, the total contribution to the normalized mean is
$$
       O\!\left(\frac{M\log X}{R_0}+
                      \frac{\sqrt X(\log X)^2}{H}\right).
$$
For the remaining rays, apply the two-logarithm lower bound to $M\log\rho-2l\log(-1)$, choosing the integer $l$ nearest the angular multiple. It is nonzero, both numbers are in a field of degree two, $|l|\le M$, and the logarithmic height of $\rho$ is $O(\log(2R_0))$. The Baker–Wüstholz bound yields
$$
     |1-\rho^M|\ \ge\ \exp(-C_1\log(2R_0)\log(2M)).
$$
Consequently the small-ray total is $O(R_0\log X\,\exp(C_1\log(2R_0)\log(2M))/H)$. For $M\le\exp(c\sqrt{\log X})$ choose $c$ small enough to make this $O(X^{-1/2})$ for large $X$. This proves (5). In the smaller range $M\le c_A\log X/\log\log X$ it suffices to use the elementary lower bound $|\gamma^M-\bar\gamma^M|\ge1$ on the same rays. [Baker–Wüstholz, *Logarithmic forms and group varieties*](https://doi.org/10.1515/crll.1993.442.19)

## Many bounded actual ratios

For completeness each of the three fixed-conductor families satisfies
$$
                      \sum_{\substack{X\le m\le2X\\6\mid m}}
                              |C_\xi(m)|^2\ll X(\log X)^5 .              \tag{6}
$$
In (4) use monotonicity in $N\mathfrak a$ to bound the sum by the maximal absolute sharp norm partial sum through $CX$, with exponentially small error. A norm prefix is a disjoint union of at most $O(\log X)$ intervals from the binary partition of $[1,\lceil CX\rceil]$ (enlarge to a power of two). Cauchy–Schwarz bounds its square by $O(\log X)$ times the sum of squares over **all** the binary intervals. For each such interval $I$ group the coefficients on primitive directions. Their absolute values are bounded by
$$
            |b_{\gamma,I}|\le|\gamma|^{-1}
                   \sum_{k:\ k^2N\gamma\in I}1/k.
$$
At one generation of the partition, $\sum_{I,\gamma}|b_{\gamma,I}|^2\ll(\log X)^3$ by disjointness for each $\gamma$, the harmonic bound, and $\sum_{|\gamma|\ll\sqrt X}|\gamma|^{-2}\ll\log X$. The angles have spacing $\gg1/X$. Thus for each $I$ the sum over $m$ of the squared trigonometric polynomial is $\ll X\sum_\gamma|b_{\gamma,I}|^2$. One can extend this bound to all integer $m$ before restricting to $6\mid m$: use a translated triangular weight, of width $O(X)$ and bounded below on $[X,2X]$, whose Fourier transform is bounded by $O(X(1+X\|\theta\|)^{-2})$. Its kernel matrix has row sums $O(X)$ by the spacing. Summing over the $O(\log X)$ generations gives (6).

On the part of the progression with $A_n(m)>1+\epsilon$, the companion mass is at most $(1+\epsilon)^{-1}$ times the numerator mass. Both means in (5) are the same positive constant. Therefore the remaining part has companion mass $\gg_\epsilon H$. Cauchy–Schwarz and (6) give (2). Equation (1) on this set proves (3).

With the common reference $C_1(m)$, (5) also gives a simultaneous assertion on the two targets. The weights with
$$
 \frac{C_{\nu_{19}}(m)}{(1-1/19)C_1(m)}
     +\frac{C_{\nu_{37}}(m)}{(1-1/37)C_1(m)}\le 2+\epsilon
$$
have untwisted mass $\gg_\epsilon H$ and the same count bound. This variant uses a different conductor in its denominator; the cancellation at $p=n$ established for (1) applies to the companion ratio. Formula (3) places an unconditional lower bound on reduced denominators while excluding any previously specified finite set of split sources. An upper bound for the remaining denominator contributions, or an independent bound on $s_{n,p}$ itself, is still required to deduce the target at infinitely many primes.
