# R2847 — Every exact native shell has divergent positive and negative prime-angle readings at the harmonic weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-every-exact-native-shell-has-divergent-positive-and-negative-prime-angle-readings-at-the-harmonic-weight.md)。以下保留全部证明正文。

# Every exact native shell has divergent positive and negative prime-angle readings at the harmonic weight

Let $q$, $k\ge1$, the odd local quotient $A$, the free angular count lattice $L_A$, and the genuine products $Q_n,G_n$ be as in [the full rational rank theorem](../notes/2026-12-12-full-rational-rank-of-the-native-prime-angle-counts-on-every-odd-local-quotient.md). For a nonzero real odd function $\phi$ on $A$ put
$$
       g_m=\langle\phi,D_A(G_{q^km})\rangle,\qquad (m,q)=1 .
$$
Then
$$
             \sum_{(m,q)=1}\frac{\max(g_m,0)}{m}
             =\sum_{(m,q)=1}\frac{\max(-g_m,0)}{m}
             =+\infty.                                                     \tag{1}
$$
Both conclusions hold on the single exact shell $v_q(n)=k$. In particular every tail $m>M$ on this shell has full rational rank in $L_A$. Its angle vectors generate the same set by nonnegative integer combinations as by arbitrary integer combinations. If the centered lift of a nontrivial local order-$t$ logarithm is used and the original local logarithm kills this shell, the nonzero readings in (1) on both sides are integer multiples of $t$.

## Detection on one exact shell

Write $U_p\sum a_nX^n=\sum a_{pn}X^n$, $V_p f(z)=f(pz)$, and put $P_p=1-V_pU_p$. For $e\ge0$ let
$$
   W_{p,e}=U_p^e-2\,\mathbf1_{e\ge1}U_p^{e-1}
                     +\mathbf1_{e\ge2}U_p^{e-2},
$$
where terms with negative exponents are omitted. For $F=\sum_n\langle\phi,D_A(Q_n)\rangle X^n$, vanishing of all $g_m$ gives
$$
                               P_qW_{q,k}F=0 .                               \tag{2}
$$
In fact $2(\mu*\mu)$ in the exponent defining $G_n$ gives $2W_{q,k}$ on the $q$-part, and the cofactor convolution by $\mu*\mu$ is invertible on integers prime to $q$.

We spell out why the cusp separation in the linked full rank theorem applies to (2). Every constituent of $P_qW_{q,k}$ is a finite sum of upper triangular rational substitutions with dilations and translations having only $q$ in their denominators. On a two-variable tensor evaluated at $(z,l^jz)$, the translates of the second-slot cusp forms depend only on $l^j$ modulo a fixed power of $q$. The old generator type enters as $y^j$. After inversion at zero, the first-slot coefficients against $e^{-\alpha nY}$ therefore have exactly the form (4) of the linked theorem. The Mellin jump lemma there separates the $j=1$ terms by ray classes up to conjugation. Both the angle and the tensor are odd under conjugation. Prescribing the old generator and the rational norm modulo the enlarged $q$-power still lets the angle range over all of $A$. Consequently for nonzero $\phi$ the kernels of the first-slot expansion vanish for every pair of old generator and norm classes, hence for every $j$ as well. Successive removal of the first-slot coefficients gives
$$
                P_qW_{q,k}\Theta_{y^j}(z,l^jz)=0
                   \qquad\text{for every exterior }l,j.
$$
At this point one needs no injectivity of $P_qW_{q,k}$ on spherical forms; such injectivity can already fail for $k=1$. Summing the identities over $j$ at one fixed exterior $l$ shows that the valuation $v_\beta$ itself kills every $G_{q^km}$ with $(m,q)=1$, using the forward cofactor convolution. This contradicts the [exact-layer construction](../notes/2026-12-12-eliminating-exterior-prime-directions-by-genuine-multiples-up-to-a-set-smaller-than-every-logarithmic-density-bound.md): choose a sufficiently large active prime of an active old type, then take $n$ at its first possible term plus an old norm offset, chosen with $v_q(n)=k$. Its valuation on $G_n$ is the specified nonzero integer $4E_{c_y,y^{d_y}}(a_y)$. At least one active type exists by the nonzero exterior valuations of original products. Thus at least one $g_m$ is nonzero on the exact shell.

## Double vanishing at one on every prime-valuation cylinder

For this part any bounded assignment of real weights to the exterior prime directions is allowed. Write $\chi(x)=\sum_l z_l v_\beta(x)$ and $F=\sum_n\chi(Q_n)X^n$. Besides $q$ fix an arbitrary finite set of rational primes; let $S$ be their union with $\{q\}$ and prescribe exponents $e_p\ge0$ with $e_q=k$. Put $D=\prod_{p\in S}p^{e_p}$ and
$$
        B(z)=\left(\prod_{p\in S}P_pW_{p,e_p}\right)F(z),
         \qquad \zeta^{(S)}(s)=\zeta(s)\prod_{p\in S}(1-p^{-s}).
$$
Operators at different primes commute. At a positive integer $u$ prime to $S$, the coefficient of $B$ is the finite difference in the prescribed prime variables. All other coefficients vanish. The prime-to-$S$ convolution then gives, for $\Re s$ sufficiently large,
$$
       \sum_{(u,\prod_{p\in S}p)=1}\frac{\chi(G_{Du})}{u^s}
          =\frac{2}{\zeta^{(S)}(s)^2}\,
                         \frac{(2\pi)^s}{\Gamma(s)}
                           \int_0^\infty B(iy)y^s\,\frac{dy}{y}.             \tag{3}
$$
All initial coefficients grow at most polynomially. For instance use the finite tensor expansion, count the norms in the two slots trivially, and sum over the finitely many prime powers below a given index.

The integral in (3) is entire in $s$. At infinity this follows from the Fourier expansion with zero constant term. At zero write the constituting substitutions as $F(r+icy)$, with fixed rational $r$ and $c>0$. In a term $f(r+icy)g(l^j(r+icy))$, the first-slot cusp form at the fixed cusp $r$ is bounded by $O(y^{-1}e^{-c'/y})$ with $c'>0$. Summing the second-slot factors over $m=l^j$ costs a polynomial in $1/y$, uniformly in the horizontal phases: for $my\le1$ use the invariant weight-one cusp bound $O((my)^{-1/2})$, and for $my>1$ the exponential decay of the Fourier series. The finite type set and bounded $z_l$ suffice. Thus $B$ is exponentially small up to a power at zero also. No modular transformation formula for the full infinite sum is assumed.

In particular the left side of (3) continues holomorphically along the real interval $(1,\infty)$ and across $1$, and has a zero of order at least two there. This holds for each choice of $S$ and each exact pattern of exponents, regardless of splitting at the additional primes.

## Harmonic variation and the positive cone

First take $S=\{q\}$. If the negative part of $g_m$ has finite sum with weight $1/m$, its Dirichlet series is holomorphic for $\Re s>1$ and continuous on the real line down to $1$. Adding this series to the signed series of (3) produces a continuation of the Dirichlet series of the positive part. A Dirichlet series with nonnegative real coefficients and finite abscissa of convergence is singular at the real abscissa (Landau's theorem). Since (3) is holomorphic for $\Re s>1$, the abscissa for the positive part is at most one. As $s\downarrow1$, the zero in (3) bounds its sum, so monotone convergence gives finite positive $1/m$ mass as well. The same argument interchanges signs. Thus finiteness of either side gives a finite signed measure on the integers prime to $q$, with masses $g_m/m$.

For every cylinder specifying finitely many exact valuations $v_p(m)$, the measure of that cylinder is zero. Indeed absolute convergence permits taking $s\downarrow1$ in the corresponding instance of (3), multiplying by the fixed reciprocal of the part of $m$ supported on the specified primes. Each singleton $\{m\}$ is the decreasing intersection of its cylinders over an increasing exhaustive sequence of primes. Continuity of a finite signed measure on this sequence gives $g_m=0$ for every $m$. The exact-shell detection excludes this for every nonzero odd $\phi$. This proves (1). More generally, the same proof confined to any cylinder shows that either the readings are identically zero on that cylinder, or both signs have infinite harmonic mass there, since all of its subcylinders satisfy (3).

Finally remove any finite initial segment of cofactors. Every nonzero real linear functional on $L_A\otimes\mathbf R$ has both signs on the remaining vectors, by (1). Thus their positive hull is the full real vector space: otherwise its closure has a supporting linear functional, since a convex set dense in a finite-dimensional vector space contains the whole space when it is a cone dense in that space (one may also choose a simplex of nearby points around any given vector). For any remaining row $v$, express $-v$ as a nonnegative rational combination of finitely many remaining rows, using rationality of the finite linear system. Clearing denominators expresses $-d v$ as a nonnegative integer combination for some $d\ge1$. Adding $(d-1)v$ gives $-v$ itself. This proves the monoid assertion and full rational rank in each tail. These conclusions concern the integer prime-angle counts. Their image under the local class map can still have index divisible by the study prime.
