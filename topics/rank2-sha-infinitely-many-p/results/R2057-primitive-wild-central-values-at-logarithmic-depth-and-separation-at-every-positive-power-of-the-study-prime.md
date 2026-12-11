# R2057 — Primitive wild central values at logarithmic depth and separation at every positive power of the study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-primitive-wild-central-values-at-logarithmic-depth-and-separation-at-every-positive-power-of-the-study-prime.md)。以下保留全部证明正文。

# Primitive wild central values at logarithmic depth and separation at every positive power of the study prime

Keep $K=\mathbf Q(\sqrt{-3})$ and the three fixed rational curves $A=E_{225}$, $C=E_{25}$, $R=E_{5625}$. Write $\psi_D$ for the arithmetic CM character of any of them. Let $p$ tend to infinity through the good inert study primes of the original comparison, let $n\ge1$ be odd, and put $k=n+1$. Let $\mathcal X_{p,n}$ be the full orbit of anticyclotomic characters of exact order $p^n$, with conductor $p^k$. All logarithms of positive real numbers below are natural.

There is an absolute constant $C_0$ such that, for every sufficiently large such $p$ and every odd
$$
                    n\ge C_0\,\frac{\log p}{\log\log p},                  \tag{1}
$$
every $\chi\in\mathcal X_{p,n}$ has $L_K(\psi_D\chi,1)>0$. In fact there is a constant $C_1$ independent of $p,n$ such that their counting mean is at least $\exp(-C_1(\log p)^{3/4})$. The assertion includes all three curves with their own old conductor exponents.

For any fixed $\epsilon>0$, in the range $n\ge p^\epsilon$ the counting means for each of the three curves are bounded above and bounded away from zero uniformly. Write $\nu_D$ for the probability on $\mathcal X_{p,n}$ proportional to $L_K(\psi_D\chi,1)$. For $A$ and $C$,
$$
           \sum_{\chi\in\mathcal X_{p,n}}
                    \sqrt{\nu_A(\chi)\nu_C(\chi)}\longrightarrow0         \tag{2}
$$
uniformly in that range. The same assertion holds for each of the pairs formed from $A,C,R$. Consequently the absolute value of the actual primitive Heegner quotient $|\Theta_p(\chi)|$ tends to zero in $\nu_C$-probability and to infinity in $\nu_A$-probability. The proof allows exceptional multiplicative relations among small split prime directions. Their possible limits affect the individual means.

## The arithmetic group and the folded moment

Let $J$ be the free abelian group on one chosen prime ideal over each rational prime $\ell\nmid30$ split in $K$. Write $g=(e_\ell)_\ell$ for its finitely supported vectors. Every $g$ has a unique primitive integral ideal representative, using the chosen ideal to exponent $e_\ell$ for $e_\ell>0$ and its conjugate to exponent $-e_\ell$ for $e_\ell<0$. If $(z)$ is this ideal, the generator is unique up to $\mu_6$. Set
$$
 H(g)=|z|=\prod_\ell\ell^{|e_\ell|/2},\qquad
 b_D(g)=\frac{\psi_D((z))}{|z|^2}.
$$
In particular $|b_D(g)|=H(g)^{-1}$ and $H(gh)\le H(g)H(h)$. The old elements $2,3,5$ do not enter $J$. The inert prime $p$ cannot occur in a primitive direction. A general integral ideal prime to $30p$ is a positive rational integer prime to $30p$ times one of these primitive ideals.

For $j=k,k-1$ denote by $K_{p,j}\subset J$ the subgroup whose primitive generators have $z/\bar z$ in the norm-one Teichmüller group modulo $p^j$. Unit ambiguities and rational rescaling do not affect membership. The test $a\in J$ below denotes a fixed ideal vector; $1$ is the empty test. The primitive character projector on $(z)/a$ is the difference $p\,1_{aK_{p,k}}/(p-1)-1_{aK_{p,k-1}}/(p-1)$. For a representative in either coset the rational multiples give the factor
$$
 S_p(t)=\sum_{\substack{m\ge1,\, (m,30p)=1}}
              \frac{\chi_{-3}(m)}m e^{-tm^2},\qquad
 S_p(0)=L(1,\chi_{-3})\prod_{\ell\mid30p}(1-\chi_{-3}(\ell)/\ell).
$$
There are fixed positive numbers $c\le S_p(0)\le C$. The folded exponential weight is $t=c_D H(g)^2/p^k$ in **both** parts of the primitive projection, with a positive fixed $c_D$. At old primes the common bad *support* suffices; the conductor factor $c_D$ is kept separately for each curve. All signs on these odd $n$ layers are $+1$. With
$$
 M_j(a)=\sum_{g\in aK_{p,j}} b_D(g)\,S_p(c_D H(g)^2/p^k),
$$
the primitive Fourier mean equals
$$
 \mathbb E_{\rm unif}\big[\chi(a)^{-1}L_K(\psi_D\chi,1)\big]
          =2\,\frac{pM_k(a)-M_{k-1}(a)}{p-1}.                          \tag{3}
$$
These statements, including positivity by the Lapid–Rallis theorem and the local conductor calculation, follow from the signed folded weight-two Mellin formula. For $R$ one uses the same three bad places as in the three-curve primitive field theorem. [The folded Mellin sum and the primitive direction count](../notes/2026-12-11-separation-of-the-two-primitive-central-value-distributions-in-every-sufficiently-deep-wild-layer.md) [The three original CM characters and Galois normalization](../notes/2026-12-11-a-primitive-central-value-generating-the-two-dimensional-cm-division-subfield.md)

We record the required uniformity of the radial sum. Its coefficient sequence before division by $m$ has bounded partial sums uniformly in $p$ by inclusion-exclusion at $2,5,p$. Partial summation gives $S_p(t)=O(e^{-t})$. For $0<t<1$, truncating both sums at $t^{-1/3}$ gives $S_p(t)-S_p(0)=O(t^{1/3})$. In fact the unsmoothed tail and the smoothed tail are each $O(t^{1/3})$, and the change below the cutoff is $O(t\sum_{m\le t^{-1/3}}m)$.

## The group generated by small kernel directions

Fix the cutoff $X=p^3$. For the fixed test $a$ let $H_{p,j}(a)$ be the subgroup of $J$ generated by all $g\in K_{p,j}$ with $H(g)\le H(a)X$. This subgroup is contained in $K_{p,j}$, and the cosets $aH_{p,j}(a)$ and $aK_{p,j}$ agree on $H(g)\le X$. Indeed there $H(a^{-1}g)\le H(a)X$. For large $p$ the cutoff defining the subgroup is at most $p^4$.

Suppose $d$ independent directions lie among these generators. Choose primitive generators $z_1,\ldots,z_d$ of absolute value at most $p^4$. For any product $\beta=\prod_i z_i^{e_i}$ with all $e_i\ge0$, the quotient $\beta/\bar\beta\bmod p^j$ lies in the group of order $p+1$. If two such products $\beta,\beta'$ have the same quotient, then the integer of $K$ given by $\beta\bar\beta'-\bar\beta\beta'$ is divisible by $p^j$. A nonzero such multiple has absolute value at least $p^j$. In particular it vanishes if $2|\beta||\beta'|<p^j$. In that case the ratio of the two products is rational. The corresponding vectors in $J$ are equal, which contradicts independence if their exponent vectors differ. A change of a primitive generator by an old root of unity makes no difference to this pigeonhole argument; we choose the generators once before multiplying.

First take $d=\lceil(\log p)^{3/2}\rceil$ and form products over all subsets of size $h=\lceil 4\log p/\log\log p\rceil$. For all sufficiently large $p$,
$$
       \binom dh\ge(d/h)^h>p+1,\qquad
                     2|\beta||\beta'|\le2p^{8h}.
$$
For example $C_0=80$ in (1) ensures $j\ge n>8h+1$. We obtain
$$
                  \operatorname{rank} H_{p,j}(a)<d .                     \tag{4}
$$
For $n\ge p^\epsilon$ choose instead a fixed integer $d_\epsilon$ with $1/d_\epsilon<\epsilon$ and form all products with $0\le e_i\le\lceil 2p^{1/d_\epsilon}\rceil$. Their number exceeds $p+1$ and each pair has $2|\beta||\beta'|<p^j$ for large $p$. The rank bound in this range is therefore $<d_\epsilon$. Independence here is independence of global ideal directions; none of the estimates asserts independence of residues.

## A lower bound for the Fourier mass of an exceptional subgroup

For any finite-rank subgroup $H\subset J$ of rank $r$, choose a set $I$ of $r$ rational split primes such that projection $H\to\mathbf Z^I$ is injective. This follows by choosing independent columns of a matrix for a rational basis of $H$. Hence for any fixed $0<\sigma<1$,
$$
 \sum_{g\in H} H(g)^{-\sigma}
 \le\prod_{\ell\in I}\left(1+\frac{2}{\ell^{\sigma/2}-1}\right)
 \le \exp(C_\sigma(1+r)^{1-\sigma/2}).                                  \tag{5}
$$
The same bound up to $H(a)^\sigma$ holds on $aH$. In (5) the $i$-th distinct rational prime is at least $i+1$. In particular the series $D_{a,H}=\sum_{g\in aH} b_D(g)$ is absolutely convergent.

There is an independent lower bound at the identity test. Let $S$ be a finite set of prime coordinates containing the support of $H$: such a set exists because its rational span has a finite basis in $J$. On the $S$-torus use the product of probability Poisson densities $P_{D,\ell}$ having negative first Fourier moment $\psi_D(\mathfrak l)/\ell$ at the chosen prime, and normalized Haar for the integrals. Their product has the Fourier coefficients $b_D(g)$ in the convention of (3). Orthogonality gives
$$
       D_{1,H}=\int_{\operatorname{ann}(H)}
                         \prod_{\ell\in S}P_{D,\ell}(z_\ell)\,dz
               \ \ge\ \prod_{\ell\in I}
                             \frac{1-\ell^{-1/2}}{1+\ell^{-1/2}}
               \ \ge\ \exp(-C\sqrt{1+r}).                                \tag{6}
$$
This permits nonprimitive subgroups and disconnected annihilators. To check the first lower bound, the projection of $\operatorname{ann}(H)$ to the coordinates in $S\setminus I$ is surjective: its annihilator consists of the elements of $H$ supported there, hence is zero. Haar therefore projects to full product Haar and the factors off $I$ integrate to one. On each pivot the displayed ratio is the pointwise minimum. The identity of the integral with the sum holds because each of the finitely many Poisson Fourier series is absolutely convergent; reversing Fourier signs at the identity does not affect the sum.

In (4), estimate (5) with $\sigma=3/4$ is $\exp(O((\log p)^{15/16}))=p^{o(1)}$. It bounds the model tail beyond $X$ on either coset by $X^{-1/4}p^{o(1)}$. On the part $H(g)\le X$ it bounds the sum of the absolute weights by $p^{o(1)}$. There the uniform radial replacement costs at most $O(p^{(6-k)/3+o(1)})$. On the actual coset use the $p+1$ lattices of index $p^j$ from (3). Their primitive directions of height $\le T$ number $O((p+1)(1+T^2/p^j))$. Indeed each is either confined to a line, with at most two primitive points on it, or the successive minima bound gives the area term. Integration against $T^{-1}\exp(-c_DT^2/p^k)$ shows that the contribution beyond $X$ is $O_D(p/X+p^{1+k/2-j})$, hence negligible for both $j$. Together these bounds yield, uniformly in (1) for each fixed $a$,
$$
              M_j(a)=S_p(0)D_{a,H_{p,j}(a)}
                              +O_{D,a}(p^{-3/4+o(1)}).                  \tag{7}
$$
Use (6) for $M_k(1)$ and (5) for $M_{k-1}(1)$. The second coefficient in (3) costs $p^{-1+o(1)}$, whereas the first term has size at least a constant times $\exp(-C(\log p)^{3/4})$. It follows that the counting mean has the stated strictly positive lower bound. Every primitive character is in a single Galois orbit and vanishing is invariant on that orbit: the exact CM torsion transformation of the sixth power preserves vanishing and transports $\chi$ to $\chi^v$ for each unit $v\bmod p^n$. Nonnegativity gives the claim about each individual value. This argument uses a lower bound on the actual folded sum, not merely a nonzero vector in the space of auxiliary characters.

## Weak limits and separation at sublinear depth

Consider any sequence $p\to\infty$ and odd $n\ge p^\epsilon$. By diagonal extraction on the countable group $J$, pass to a subsequence on which every indicator $1_{K_{p,k}}(g)$ has a limit. The limit set $H_\infty$ is a subgroup: membership is eventually constant on any fixed finite list. Its rank is $<d_\epsilon$. Otherwise a fixed set of independent members would all lie, for large $p$, among the small directions used in (4). Its rational span consequently has finite prime support $S_0$. For each test $a$, indicators of $aH_{p,k}(a)$ at fixed elements eventually coincide with those of $aK_{p,k}$. Formula (5) and the bounded rank give uniform summable tails, explicitly $O_{a,\epsilon}(T^{-1/4})$ beyond $H(g)>T$. Passing first at fixed $T$ and then letting $T$ grow in (7) gives
$$
 \lim\mathbb E_{\nu_D}\chi(a)^{-1}
              =\frac{\sum_{g\in aH_\infty}b_D(g)}
                      {\sum_{g\in H_\infty}b_D(g)}.                      \tag{8}
$$
The lower-level contribution divided by $p-1$ tends to zero. The numerator for $a=1$ in (3) has a positive uniform lower bound and a bounded upper bound by (5) and (6), uniformly over all the extracted subgroups. When $a$ has support disjoint from $S_0$, $b_D(ah)=b_D(a)b_D(h)$ for every $h\in H_\infty$, so (8) is the original product Poisson moment $b_D(a)$ with no exceptional factor. Thus every fixed finite list of split primes outside $S_0$ has its independent limiting Poisson coordinates on this subsequence.

For $A,C$ the local Poisson parameters differ by a primitive cubic root at rational primes splitting in $K$ with nontrivial cubic Kummer symbol for $3$. The corresponding elements in the Galois closure have positive Chebotarev density. The same claim uses $5$ for $A,R$, since $5625/225=5^2$, and $15$ for $C,R$. Each element $3,5,15$ represents a noncube in $K$. Removing the finite $S_0$ preserves divergence of the reciprocal sum on each set. At such a prime the difference of the first moments has squared magnitude $3/\ell$, giving $1-\int\sqrt{P_{D,\ell}P_{D',\ell}}\ge 3/(8\ell)$ by Cauchy–Schwarz. For any finite list, coarse-graining the original measures by rectangles in their Artin phases bounds their overlap from above by the overlap of the limiting product distributions. Increasing the list makes this upper bound tend to zero. Every initial sequence has a subsequence with this property, including any sequence on which the overlap might have been bounded away from zero. This proves (2) uniformly.

Finally $|\Theta_p(\chi)|^2 L_C(\chi)=D_0 L_A(\chi)$ with fixed $D_0>0$ on the actual primitive orbit. In the range $n\ge p^\epsilon$ its second $\nu_C$-moment is bounded above and bounded away from zero, and its first absolute moment is that second moment's square root times (2). Markov's inequality gives both stated probability limits. There is no assertion that the two counting means have the same limit in this range: the finite exceptional subgroup in (8) may contribute different positive constants for different curves.

The logarithmic lower threshold in (1) concerns the conductor of a character in the study-prime tower. In particular it retains the dependence of the depth on $p$. The trivial-character derivative that controls the usual primary is a separate specialization. A rational-base Wieferich estimate at $2$ does not control the subgroups $K_{p,j}$ used here: every positive rational number prime to $p$ has identically trivial anticyclotomic direction.


## Quantitative separation already at logarithmic depth

In the whole range (1), including depths less than every fixed power of $p$, the overlap in (2) for each pair is in fact
$$
                       O\big((\log\log p)^{-1/2}\big).                    \tag{9}
$$
For this range, the quotient divided by its actual root mean square under $\nu_C$ tends to zero in $\nu_C$-probability and to infinity in $\nu_A$-probability. The earlier bounded-rank proof gives the additional absolute upper and lower bounds for that scale in the range $n\ge p^\epsilon$.

In (7) use a single subgroup $H_j$ for all tests: generate it by the kernel elements of height at most $p^4$, and keep $X=p^3$. It has the same rank bound (4), with the same constant $80$. Choose a basis of its rational span from its defining small generators. Each basis member is supported at $O(\log p)$ primes, so the union $S_p^*$ of the supports for both $j=k,k-1$ has size $O((\log p)^{5/2})$. This set captures the support of every element of both subgroups, since rational linear combination does not introduce nonzero coordinates outside the union.

Put $y=p^{1/20}$. For every test $a$ supported off $S_p^*$ and of height at most $y$, both model coset sums are exactly $b_D(a)D_{1,H_j}$. The actual and model cosets agree below $X$ since $H(a)X\le p^4$. In (5) the only additional cost for a moving $a$ is $H(a)^{3/4}\le p^{3/80}$. The lattice count of the actual tail is uniform in $a$, since each coset still consists of $p+1$ translates in the projective line, each representing a lattice of index $p^j$. Thus (7) has uniform additive error $O(p^{-3/4+3/80+o(1)})$. Taking the ratio of (3) and its empty test, whose denominator is at least $p^{-o(1)}$ by (6), gives uniformly
$$
             \mathbb E_{\nu_D}\chi(a)^{-1}
                        =b_D(a)+O(p^{-2/3+o(1)}).                        \tag{10}
$$
The use of the same two subgroups for every test ensures that the lower-level main mass also cancels in this normalized formula.

For any two of the three curves take the primes $\ell\le y$ off $S_p^*$ with the nontrivial cubic phase for that pair. Their reciprocal sum is $\gg\log\log p$. Indeed the Chebotarev set here is fixed, so partial summation from its positive prime density gives a positive constant times $\log\log y$ to first order. Removing $O((\log p)^{5/2})$ arbitrary rational primes costs $O(\log\log\log p)$ by the prime number theorem and Mertens' bound, applied to the smallest that many rational primes.

Choose one orientation $\mathfrak l$ at each such $\ell$, write $d_\ell=b_D(\mathfrak l)-b_{D'}(\mathfrak l)$, and consider the real statistic
$$
    W(\chi)=\sum_{\ell}
       \operatorname{Re}\big(\overline{d_\ell}\chi(\mathfrak l)^{-1}\big),
                \qquad M=\sum_{\ell}|d_\ell|^2\gg\log\log p .
$$
The means of $W$ under the two measures differ by $M+o(1)$. Each variance is $O(M+1)$. To see this, compare the first two moments with independent Poisson variables of parameters $b_D(\mathfrak l)$ or $b_{D'}(\mathfrak l)$. All the single frequencies, squares and pairwise products with either Fourier sign in $W^2$ have test height $\le y$, so (10) applies to each. Their accumulated second-moment error is $O(p^{-2/3+o(1)}(\sum_\ell|d_\ell|)^2)=o(1)$, since $\sum_{\ell\le y}|d_\ell|\ll\sqrt y$. The error in the square of the mean has the same bound by the trivial bound on either mean. Independence bounds the model variance by $M$. The asserted mean difference uses $|d_\ell|^2=3/\ell$.

Partition at the midpoint of the two actual means. By Chebyshev each measure assigns $O(1/M)$ to its wrong side. Applying Cauchy–Schwarz to the two sides bounds the original overlap by $O(M^{-1/2})$, giving (9). The probability statement follows from the exact identity that $|\Theta_p|^2/\mathbb E_{\nu_C}|\Theta_p|^2$ is the likelihood ratio $\nu_A/\nu_C$. This argument controls that normalized quantity without assuming equality or convergence of the two unnormalized means.
