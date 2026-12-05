# R1171 supplement — Density concentration and an effective separation of the three actual theta coefficient sequences

Here $F\in\{S,H_3,H_5\}$ means the exact [R307](R307-jzero-three-original-sources-exact-reference-values-and-full-first-companion.md) section on $E_{17}$ in the shared degree-$34$ frame. Write
$$
 B_m(F)=\frac{|h_m(F)|^2}{(2\gamma)^m m!},\qquad h_m(F)=F^{(m)}(0).
$$
Use [R1171](R1171-principal-gram-and-joint-frobenius-phases.md)'s normalized torus metric, physical Gaussian $\gamma$, and its actual generators $\pi_p=\psi_1(\mathfrak p)$, $a_p=\pi_p/\bar\pi_p$ for ordinary $p>7$. Put $c_{S,p}=1$, $c_{H_k,p}=\psi_k(\mathfrak p)/\psi_1(\mathfrak p)\in\mu_3$ and $\pi_{F,p}=c_{F,p}\pi_p$. By [R308 (5), (10)–(12)](R308-jzero-rank-zero-reference-full-pcore-and-central-masses.md) the true normalized correspondence $U_p$ acts on each $F$ by $c_{F,p}$. All three $F$ have real Taylor coefficients. The R1171 proof therefore gives the same joint product Poisson law for each of these three actual weights, with its own parameter $\eta_{F,p}=1/\pi_{F,p}$ and the **same sampled coordinate** $a_p^m$. These are the true rank-zero calibrations with common physical scale. For an unweighted sample of $m\equiv r\bmod D$ the corresponding product law is Haar measure: a nontrivial monomial in the $a_p^D$ has a nonzero prime-ideal valuation and cannot be one, so the elementary geometric sum tends to zero.

Fix $D,r$ divisible by six. In the following qualitative statements all averages and ordinary densities may be taken on $m\equiv r\bmod D$. Uniform counting there has mass one. R1171 gives the strictly positive finite average $6(F,F)_\Lambda$ for $B_m(F)$ on that progression. Nevertheless $B_m(F)$ tends to zero in natural density. For any two distinct sources $F,G$ one has
$$
  \lim_{M\to\infty}\frac1M
  \sum_{\substack{m<M\\m\equiv r\ (D)}}
  \sqrt{B_m(F)B_m(G)}=0.                               \tag{1}
$$
The same assertion holds with $B_m(G)=1$ for counting measure. More generally the normalized ordinary means of $B_m(F)^t$ tend to zero for $0<t<1$, and tend to infinity for $t>1$.

Indeed, there is a positive-density set $\mathcal P$ of ordinary rational primes on which $1,c_{H_3,p},c_{H_5,p}$ are pairwise distinct. At $13$ they are $1,\omega^2,\omega$ up to simultaneous conjugation, by R307 and R300's actual $\pi=-\Gamma$. These ratios are fixed finite ray characters by R306–308. Take the Frobenius conjugacy class of a prime over $13$ in a fixed normal closure of their ray class field containing $K$ (using the finite ratio characters, unramified at $13$); Chebotarev gives the assertion, also for conjugate choices since distinctness is conjugation invariant. In particular $\sum_{p\in\mathcal P,\ p\le y}1/p\gg\log\log y$ and $\sum_{p\in\mathcal P,\ p\le y}1/\sqrt p\gg\sqrt y/\log y$ by partial summation and the positive Chebotarev prime density.

For a finite subset compare the two product laws having parameters $\eta_p,\eta'_p$; the ordinary counting law has parameters zero. Put $d_p=\eta_p-\eta'_p$ and $V=\sum |d_p|^2$. Center the statistic $\sum\operatorname{Re}(\bar d_p z_p)$ at the midpoint of its two expectations. Its expectations under the two laws are then $V/2$ and $-V/2$, respectively. In either law its variance is at most $V$ by independence and $|z_p|=1$. For the two actual sources choose primes of $\mathcal P$, giving $V=3\sum1/p$. Against ordinary counting $V=\sum 1/p$. The probability of the wrong sign is at most $4/V$ on each side. At fixed finite set, the zero boundary of this statistic has measure zero for both smooth product laws; the corresponding empirical probabilities have the same limits. Taking larger finite sets separates the two limiting sample energies on complementary subsets with arbitrarily small error. Cauchy–Schwarz separately on the two parts proves (1). Against uniform counting this also proves the density assertion, by keeping the event of small ordinary measure on one part and using Markov's inequality with the vanishing energy on its complement. For $0<t<1$, use Hölder interpolation on subsets where $B_m\le\varepsilon$ and $B_m>\varepsilon$ and the bounded first means. For $t>1$, Hölder on the latter small-density set and the positive limiting first mean force divergence.

## Uniform finite comparison on the full set of sixth weights

For every pair of distinct actual sources and every sufficiently large $M$, there is an integer $M\le m<2M$, $6\mid m$, such that $h_m(F)\ne0$ and
$$
 |h_m(F)|\ge
 \exp\!\left(c\frac{\sqrt{\log M}}{\log\log M}\right)|h_m(G)|.
 \tag{2}
$$
The same holds in the reverse direction at another weight. This is a comparison at the **same** index for each inequality and allows $h_m(G)=0$. There is an absolute-value upper estimate on their simultaneous average,
$$
  \frac1M\sum_{M\le m<2M}\sqrt{B_m(F)B_m(G)}
                 \ll_{F,G}(\log\log M)^{-1/2}.                \tag{3}
$$
Here and in the proof of (2)–(3) the sum over all integer indices uses the actual sequences, which vanish outside $6\mid m$. For a prescribed additional congruence class the qualitative (1) applies on its own; no growing-conductor plane orthogonality is needed for (2)–(3).

We record a uniform correlation estimate. For $k_p\in\mathbf Z$ of finite support set $c=\prod_{k_p\ge0}\pi_p^{k_p}\prod_{k_p<0}\bar\pi_p^{-k_p}$ and $v=c/\bar c$. Let $L_F(v)=\prod_{k_p\ge0}\eta_{F,p}^{k_p}\prod_{k_p<0}\bar\eta_{F,p}^{-k_p}$. Then
$$
 \frac1M\sum_{M\le m<2M}B_m(F)v^m
 =(F,F)_\Lambda L_F(v)+O_F\!\left(\sqrt{\frac{\mathrm Nc}{M}}+
                                \sqrt{\frac{\log M}{M}}\right).    \tag{4}
$$
The plane proof for R1171 (5) yields the indicated torus average exactly. The Gaussian cross product is bounded uniformly in $v$ since rotation preserves $|z|$. It is periodic on $\bar c\Lambda$, a lattice with fundamental cell diameter $O(\sqrt{\mathrm Nc})$. Tiling a disk by those cells bounds its normalized mean error by $O_F(\sqrt{\mathrm Nc}/R)$: for cells smaller than $R$ this is the proportion in the boundary strip, and otherwise the trivial uniform bound suffices. The Gaussian norms of the sums and differences used in positive polarization enjoy the same bounds. In the positive Poisson comparison of R1171 choose $X=M\pm C\sqrt{M\log M}$; the lower-tail and upper-tail errors are $O_F(M^{-1})$ in normalized means for $C$ sufficiently large. Specifically $B_m$ and its polarized positive variants are $O_F(\sqrt{m+1})$ uniformly in $c$. For $m\le2M$ use the usual exponential-moment Poisson deviation bound at distance $C\sqrt{M\log M}$; for $m>2M$ the tail decays exponentially in $m$ after a fixed positive tilt. Dividing by $M$, the change $X/M-1$ costs $O_F(\sqrt{\log M/M})$. Subtract the corresponding prefix estimates at $2M$ and $M$ to get (4).

For (3) take all $p\in\mathcal P$ up to $M^{1/5}$ in the statistic above. Its first and second raw moments under the $B_m(F)$ or $B_m(G)$ samples differ from the infinite-product moments by $o(1)$. Indeed every nonconstant single or double term with coefficient bounded by $O((p q)^{-1/2})$ (the single case omits $q$) has $O(1/\sqrt M)$ error from the first error of (4). There are $O(M^{2/5})$ double terms. The other error contributes at most $O(\sqrt{\log M/M}\,(\sum_{p\le M^{1/5}}p^{-1/2})^2)=o(1)$. The constants and normalization of the sample masses in (4) introduce $o(1)$ also after centering by $O(\log\log M)$. Thus the wrong-sign fractions of both samples are $O(1/V)$, where $V\gg\log\log M$. The same two-part Cauchy–Schwarz inequality gives (3).

For (2) take $y=\varepsilon\log M$ with a sufficiently small fixed positive $\varepsilon$. Set $\mathcal P_y=\{p\in\mathcal P:p\le y\}$ and form the nonnegative multiplier
$$
 R_m=\prod_{p\in\mathcal P_y}|1+u_p a_p^m|^2,
       \qquad u_p=\pi_{F,p}/\sqrt p .
$$
In each factor the three Fourier coefficients are $2,u_p,\bar u_p$. Thus (4) bounds the total absolute error for its $B_m(F)$ or $B_m(G)$ weighted mean by
$$
 O\!\left(M^{-1/2}\prod_{p\in\mathcal P_y}(2+2\sqrt p)
       +\sqrt{\frac{\log M}M}\ 4^{|\mathcal P_y|}\right)=o(1).
$$
Indeed Chebyshev's prime bound gives $\sum_{p\le y}\log(2+2\sqrt p)\ll y$, and $\varepsilon$ may be fixed so the exponent is less than $(\log M)/4$. The two positive main terms are
$$
 (F,F)_\Lambda\prod_{p\in\mathcal P_y}(2+2/\sqrt p),\qquad
 (G,G)_\Lambda\prod_{p\in\mathcal P_y}(2-1/\sqrt p).
$$
The first follows from $u_p\eta_{F,p}=1/\sqrt p$. The second uses that $c_{F,p}/c_{G,p}$ is a nontrivial cube root, with real part $-1/2$. Their ratio is at least $\exp(c_1\sqrt y/\log y)$ for large $y$, since the sum of $p^{-1/2}$ on this set has that order from below. Taking a fixed smaller exponent and using $R_m\ge0$ yields a single $m$ with $B_m(F)>0$ and $B_m(F)\ge \exp(c_2\sqrt y/\log y)B_m(G)$. Their common factorial and Gaussian cancel exactly, giving (2). Interchanging the two sources exchanges the inequality. This proves a growing Archimedean separation of the actual original/reference rational jets. A specified ordinary $p$-adic slope is not determined by these archimedean extremes.
