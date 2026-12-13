# R3292 — A two-dimensional rational point sieve gives logarithmically many ordinary primes with primitive original localization in any fixed split ray

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-two-dimensional-rational-point-sieve-gives-logarithmically-many-ordinary-primes-with-primitive-original-localization-in-any-fixed-split-ray.md)。以下保留全部证明正文。

# A two-dimensional rational point sieve gives logarithmically many ordinary primes with primitive original localization in any fixed split ray

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $P,Q\in A(\mathbf Q)$ be independent modulo torsion. Fix a finite abelian extension $H/K$ and a finite list of rational primes to omit. For all sufficiently large $X$,
$$
 \#\{p\le X:\ p\text{ splits completely in the normal closure of }H/\mathbf Q,\
  p\text{ good ordinary},\ \lambda_p(\mathbf ZP+\mathbf ZQ)=\mathbf F_p\}
                    \ \gg_{P,Q,H}\ \log X,                               \tag{1}
$$
outside the omitted primes, where
$$
 \lambda_p(R)=p^{-1}\log_A([\#A(\mathbf F_p)]R)\pmod p .
$$
The input on squarefree denominators is only the rational-integer radical theorem verified in the [one-point ray sieve](../notes/2026-12-13-primitive-rational-localization-on-infinitely-many-ordinary-primes-splitting-in-any-fixed-cm-ray-class-field.md). In particular the original rational localization index $e_p$ vanishes on the set in (1). The gain from $\sqrt{\log X}$ to $\log X$ is for the specified rational lattice.

## The two-dimensional denominator sum

Use the same fixed asymmetric CM ideal $\mathfrak d=(\delta)$, integer $D=N\mathfrak d$, and finite set of places as in the one-point sieve for $H$. For $\mathbf m=(m_1,m_2)\in\mathbf Z^2$ set $R_{\mathbf m}=[m_1]P+[m_2]Q$. The Néron–Tate form is positive definite on the real span of this lattice. In fixed Euclidean coordinates that gives
$$
 c\|\mathbf m\|^2\ \le\ \widehat h(R_{\mathbf m})\ \le\ C\|\mathbf m\|^2.
$$
Consider the compact closure of this lattice in the product of the archimedean and excluded local groups. Around the image of $P$ choose an open neighborhood on which the finitely many local height contributions from $[\alpha_{\mathfrak a}]R$, $\mathfrak a\mid\mathfrak d$, are bounded. No $[\alpha_{\mathfrak a}]P$ is the origin. Finitely many translates by lattice vectors cover the compact closure. Thus every sufficiently large square of lattice indices of side $T$ contains $\gg T^2$ returns, uniformly in its position. Explicitly, translate the finitely many covering indices away from a fixed-width boundary, and count the resulting preimages with multiplicity bounded by the number of translates. Use such returns in the square $T/2\le m_1,m_2\le T$.

For every return there, the ideal Möbius sum for $R_{\mathbf m}$ is $2\varphi_K(\mathfrak d)\widehat h(R_{\mathbf m})+O(1)$. The rational radical estimate applied to $[D]R_{\mathbf m}$ removes at most
$$
       \frac{24\epsilon D^2}{1+\epsilon}\widehat h(R_{\mathbf m})+O_{A,\epsilon}(1)
$$
for all repeated factors, with the same $\epsilon$ for all $\mathbf m$. Choose it so the coefficient is less than $\varphi_K(\mathfrak d)$. As in the one-point argument all retained primes split in the prescribed extension and have exponent exactly one in the denominator of $[D]R_{\mathbf m}$. Each then has $\lambda_p(R_{\mathbf m})\ne0$. Their total $\log p$ for one return is $\gg T^2$, and the sum over all returns is $\gg T^4$. Each $p$ is at most $\exp(C_1 T^2)$ by the upper height bound.

## How often one prime can appear

For a retained prime $p$ form the reduction lattice
$$
        \Lambda_p=\{\,\mathbf v\in\mathbf Z^2:
                         [D]R_{\mathbf v}=0\text{ in }A(\mathbf F_p)\,\}.
$$
Every nonzero member satisfies $\log p\le C_2\|\mathbf v\|^2$. Indeed $[D]R_{\mathbf v}$ is a nontorsion rational point whose denominator is divisible by $p$, and its logarithmic denominator is bounded by its canonical height plus an absolute curve constant. The independence assumption excludes a zero vector in the Mordell–Weil group coming from a nonzero integral vector.

Distinct members of $\Lambda_p$ are therefore separated by at least $c\sqrt{\log p}$. By disjoint disks the number in a square of side $T$ is
$$
                     \ll (1+T/\sqrt{\log p})^2 .
$$
For all primes that occur we have $\log p\le C_1T^2$, so that after weighting by $\log p$ the contribution of a single prime to all the returns is $\ll T^2$. Only one of the two $K$-primes can have annihilator $\mathfrak d$ for the same rational point, and a factor two would make no difference. Comparing with $\gg T^4$ gives $\gg T^2$ distinct primes. Set $T$ to a sufficiently small fixed multiple of $\sqrt{\log X}$ to obtain (1).

## What two rational directions give

For any fixed collection of at least two pairwise nonparallel primitive vectors $\mathbf v_i\in\mathbf Z^2$, every prime in (1) outside the fixed prime divisors of their determinants satisfies $\lambda_p(R_{\mathbf v_i})\ne0$ for all but at most one index. This uses that their reductions are pairwise nonparallel, and the kernel of the nonzero functional on $\mathbf F_p^2$ is one line. Consequently one **fixed** choice of an index to omit works on an infinite subsequence, with positive upper limit for its counting function divided by $\log X$. Taking $(1,0),(0,1),(1,1)$ gives one of three fixed lattice bases with both generators locally primitive on such a subsequence. The assertion for the union in (1) has a lower bound for every sufficiently large $X$.

Over $\mathbf Z_p$ the normalized map to the formal line is surjective once its reduction is nonzero. Thus at every prime counted by (1) the localization image at depth $p^b$ has order $p^b$ for every $b$. Its kernel on this rational two-generator lattice also has order $p^b$ modulo $p^b$. Pairwise primitivity does not give a second independent local image. The additional strictly locally trivial Selmer classes and the specified nonidentity Frobenius conditions of the quadratic counting theorem remain unbounded by this argument.
