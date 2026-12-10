# R1807 — The exact ordinary common denominator of the first Euler primitive of the integerized squared Hermite sequence

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-ordinary-common-denominator-of-the-first-euler-primitive-of-the-integerized-squared-hermite-sequence.md)。以下保留全部证明正文。

# The exact ordinary common denominator of the first Euler primitive of the integerized squared Hermite sequence

Let $h_n=D^n C(0)$ for the marked coefficient-$225$ degree-ninety section $C$ on $E_1$. Its leading Néron term is $35z^6$, and its only nonzero Taylor coefficients have indices divisible by six. Fix a finite set $S$ containing the exceptional primes of [the two original interpolations](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md), the small primes through $7$, and the prime divisors of $h_6$. For $p\notin S$ put $r_p=p-\chi_K(p)$ and define the fixed rational sequence
$$
 H(n)=\prod_{p\notin S}p^{\lfloor n/r_p\rfloor},\qquad
                   b_n=H(n)\frac{h_n^2}{n!}.
$$
Write $\operatorname{den}_S$ for the positive generator of the common rational denominator outside $S$. Then $b_n$ is integral outside $S$ and, for $N\ge6$,
$$
 \operatorname{den}_S\{b_n/n:1\le n\le N\}
     = \prod_{\substack{p\notin S\\p\ {\rm split}}}
            p^{\lfloor\log_p(N/6)\rfloor}.                         \tag{1}
$$
For a fixed positive integer $s$ the split part of the common denominator of $b_n/n^s$ is the $s$-th power of the right side of (1). The logarithm in (1) is asymptotic to $N/12$ by the prime number theorem in the two classes modulo three.

At any one $p$, the valuation of $b_n$ is the floor of the valuation of $[\!T^n]Q(\varpi T)$ in [the common Cartier profile](../notes/2026-12-10-the-common-rational-cartier-profile-at-both-types-of-prime-of-the-fixed-squared-hermite-series.md), where $Q(T)=\sum h_n^2 T^n/n!$ and $v_p(\varpi)=1/r_p$. That note proves boundary integrality at every good prime and, at inert primes, integrality after the first Euler integration, coefficient by coefficient in every angle. At split primes, all the moments at $n=6p^j$ reduce to the sixth unit moment after division by the unit period and the connected Euler factor. Legendre's formula gives
$$
          v_p(b_{6p^j})=0\qquad(j\ge0).
$$
At an index $n\le N$ divisible by six, $v_p(n)\le\lfloor\log_p(N/6)\rfloor$. The indices $6p^j$ attain this upper bound and have nonzero coefficient. This proves (1) and the assertion for all $s$. At inert primes the same digit calculation gives $v_p(b_{6p^{2j}})=2j$. Thus the absence of the inert primes from (1) uses exactly one full Euler integration.

## Exact local slopes on every native progression

Fix $p\notin S$ and a positive multiple $L$ of $r_p$. Let $e_p$ be the vanishing order of the actual interpolation $A_p$ of the native component at weight zero, in the convention of the Cartier profile. On that component, for $n=r_pt$,
$$
 v_p(b_n)=
 \begin{cases}
   \displaystyle {s_p(n)\over p-1}+2v_p(A_p(t)),
                                     &p\ {\rm split},\\[4pt]
   \displaystyle v_p\binom{(p+1)t}{t}+2v_p(A_p(t)),
                                     &p\ {\rm inert}.
 \end{cases}                                                       \tag{2}
$$
Here the split division by the connected Euler factor is by a unit, and $s_p(n)$ is the sum of the base-$p$ digits. In the inert formula the other factors are the units $L_p(t)$ and $(p^2\gamma^2)^t$ of the interpolation. Both factorial contributions are nonnegative integers. Along $n=Lp^j$ each is independent of $j$, since insertion of zero base-$p$ digits preserves digit sums and carries.

The native analytic functions are integral restricted series on the integral disk. For the unit measure at a split prime this follows by expanding $(x^{p-1})^t$ using $\log(x^{p-1})\in p\mathbf Z_p$. For the inert branch this is the restricted interpolation in the source. Consequently $A_p(t)/t^{e_p}$ is also integral. At $t=(L/r_p)p^j$ the valuations equal $e_p j+O_{p,L}(1)$ for large $j$ by the nonzero leading coefficient. It follows that
$$
 v_p\,\operatorname{den}_S
     \{b_n/n^s:1\le n\le N,\ L\mid n\}
       =(s-2e_p)_+\log_p N+O_{p,L,s}(1).                            \tag{3}
$$
When $s\le2e_p$ the valuation on the left is identically zero. If $s>2e_p$, (2) gives the upper bound for every index in the progression and the indices $Lp^j$ supply the matching lower bound. In particular a finite usual $p$-primary group gives slope one for $s=3$, whereas an infinite usual $p$-primary group gives an integral third primitive throughout every native progression.

A single global formulation is obtained by putting
$$
       d(n)=\prod_{\substack{p\notin S\\r_p\mid n}}p^{v_p(n)},
                   \qquad v_n=b_n/d(n)^3 .
$$
For every $p\notin S$, all $v_n$ are $p$-integral if the original usual $p$-primary group is infinite. If it is finite, their $p$-denominators are unbounded already at $n=r_p p^j$. Indeed off that progression the local denominator in $d(n)$ disappears unless $r_p\mid n$, and on every native index (2) applies. Thus the existence of infinitely many primes in the original question is equivalent to the failure of the single fixed sequence $(v_n)$ to be integral outside any finite set. The factor $d(n)$ divides $n$ and is strongly divisible in the sense $d(\gcd(n,m))=\gcd(d(n),d(m))$, as follows from the displayed local factors and $p\nmid r_p$.

## Cost of the global scale

One has
$$
 \log\frac{H(n)}{n!}
   = n C_S+O_S(\sqrt n\,\log^2(2n)),\qquad
 C_S=\sum_{p\notin S}\left({1\over r_p}-{1\over p-1}\right)\log p
             -\sum_{p\in S}{\log p\over p-1}.                       \tag{4}
$$
The infinite sum converges absolutely. Compare first $\sum_p\lfloor n/r_p\rfloor\log p$ with $\sum_p\lfloor n/p\rfloor\log p$. The error after extracting the linear difference for $p\le\sqrt n+2$ is $O(\sqrt n\log n)$. Above that cutoff a nonzero difference of floors requires an integer $k\ll\sqrt n$ between $n/p$ and $n/(p\pm1)$. For each $k$ only a bounded number of integers $p$ qualify, since $p$ must be within one of $n/k$. The tail of the linear correction is also $O(\sqrt n\log n)$. For the remaining terms in Legendre's formula, approximate each $\lfloor n/p^j\rfloor$, $j\ge2$, by $n/p^j$. Those with $p^j\le n$ give total error $O(\sqrt n\log^2 n)$ by counting prime powers. For $p\le\sqrt n$, the geometric tail beyond $p^j>n$ is bounded by a constant for each prime, and for $p>\sqrt n$ the entire tail is $O(\sqrt n\log n)$ by comparison with the integer-square sum. Removing the fixed set $S$ gives (4).

In particular the exponential series $\sum v_n T^n/n!$ has the same complex radius as $\sum b_nT^n/n!$, since $1\le d(n)\le n$. That common radius is $e^{-C_S}/(2\tau)$, with $\tau$ the type of the original section, by the [actual second-moment law](../notes/2026-12-10-the-second-moment-in-every-fixed-angular-progression-and-a-common-denominator-of-the-original-cm-inverse-jet.md). Indeed $\limsup (h_n^2/n!)^{1/n}=2\tau$, and (4) supplies the remaining exponential factor. The local slopes in (3) do not by themselves decide finite-set integrality of $(v_n)$.
