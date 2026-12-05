# R45 supplement: joint algebraic independence at every prime center, finite depth, and coprime integral scale

**已证明的中间结论。** This extends [the distinct-center result](R45-supplement-algebraic-independence-at-distinct-fixed-dilation-primes.md) for the actual functions of [R45](R45-original-annular-measures-and-integral-entire-dilation-primitives.md). The fixed rows, section degrees, and real-period normalization are those of [R43](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md). No study-prime nonvanishing is inferred.

Let $p_d(w)=P_d(\omega w)$, $u(w)=U(\omega w)$, and put
$$
 Y_{b,r,d,a}(w)=\sum_{k\ge r}\binom{k-1}{r-1}p_d(aw/b^k).
$$
Allow **every** prime $b>357$, every $r\ge1$, both $d\in\{137,219\}$, and every positive integer $a$ with $(a,b)=1$. The entire collection, meaning each finite subset of these labeled functions, is algebraically independent over the common field
$$
 K=\mathbf C\big(w,\log w,\{s(\omega n w),c(\omega n w),u(nw):n\in\mathbf Z_{\ge1}\}\big).
$$
The coefficient field contains the original elliptic/theta field and all positive integral scalings of it. No exclusion between $a$ and prime centers other than its own $b$ is required. Positive coprime scales are distinct as labeled; the dilation equation explains why the excluded multiples of the same center require care.

At an ordinary prime of native integrality the original good formal elliptic model sends the parameter of an integral germ to $[a]$ of that parameter. Hence all these scaled columns are native integral at the same eligible $p$ and $b$, including $p\mid a$. The analytic independence itself assumes no integrality at a prime. At $r=2$ the annular theorem uses the actual usual-primary hypothesis of the corresponding curve. Depths beyond the paid order do not become integral from the independence theorem.

## The difference lemma and the one-center computation

For every $b$, the enlarged field, and the field obtained by adjoining any of the $Y$'s where stable, sit in rational expressions in $\log w$ over meromorphic germs in $w$ at zero. Their constants for $\sigma_b f(w)=f(bw)$ are $\mathbf C$: Laurent expansion in $\mathbf C(\log w)((w))$ sends an invariant to coefficients satisfying $b^n a_n(t+\log b)=a_n(t)$; a rational function with such a transformation has scalar one by the behavior at infinity and is then constant. Hence only $n=0$ occurs. The expansion is faithful by the transcendence of $\log w$ over the single-valued meromorphic germs, by continuation about zero. $K$ is stable under every $\sigma_b$.

If $\sigma X_i-X_i\in K'$ for an injective endomorphism of a field $K'$, and the ambient constants are $\mathbf C$, algebraic dependence over $K'$ implies $\sum c_iX_i\in K'$ for some nonzero constant vector. Indeed choose a monic relation with smallest leading monomial for graded lexicographic order. Applying $\sigma$ to the coefficients and translating each variable by $\sigma X_i-X_i$ produces another monic relation with the same leading monomial. Subtraction and minimality prove equality of the two polynomials. Apply a mixed partial derivative of order one less than the degree having a nonzero linear part. The derivative has the same transformation identity, the linear coefficients are $\sigma$-fixed, and its evaluation is a constant. This proves the lemma without inverse powers of $\sigma$.

Fix $b$ and any $a,d$. Write $\ell_b=\log w/\log b$. For a fixed depth cutoff $R$, put $Y_{d,a}(T)=\sum_{r=1}^R Y_{b,r,d,a} T^{r-1}$ modulo $T^R$. Then
$$
 \sigma_b Y_{d,a}(T)=(1+T)Y_{d,a}(T)+p_d(aw),\quad
 (\sigma_b-1)\{(1+T)^{-\ell_b}Y_{d,a}(T)\}=(1+T)^{-\ell_b-1}p_d(aw).
$$
Thus its $r$-th transformed coefficient $X_{r,d,a}=\sum_{j=1}^r\binom{-\ell_b}{r-j}Y_{b,j,d,a}$ is an additive primitive with increment in $K$, and the change is triangular and invertible.

Consider any nonzero finite constant linear combination $S$ of these $X$'s for this $b$. Choose the participating $(d_*,a_*)$ of largest $d a^2$. It is unique since $219/137$ is not a rational square. Choose $1\le t<b$ so $p_{d_*}(a_* t/b)\ne0$; multiplication by $a_*$ permutes the nonzero residues modulo $b$ and the section has only $d_*$ torus zeros counted with multiplicity. Take positive integers $4\mid N,\ N/b^L\equiv t\bmod b$, with $L$ fixed large. Every shell through $L$ vanishes at $w=N$ since the argument is a period. The first remaining shell has, before the binomial coefficient, value
$$
 C_{d,a,b,t}\exp\big(\pi d a^2N^2/(2b^{2L+2})\big),
$$
where $C$ is fixed along the progression, nonzero for $(d_*,a_*)$. This follows from the Gaussian quasi-period on the real lattice: the translation by the integer $a(N/b^L-t)/b$ has a fixed sign since its residue modulo 4 is fixed. The tail beyond that shell is $O_{L,d,a,b,R}((1+N)^{4+R} e^{\pi d a^2 N^2/(2b^{2L+4})})$, by the global real bound $|p_d(x)|\le C|x|^4e^{\pi d x^2/2}$. For the additive primitive the first-shell coefficient is $C_{d,a,b,t}\binom{L-\ell_b(N)}{r-1}$. Distinct depths have linearly independent leading polynomials in the same $\ell_b(N)$. Therefore the actual logarithmic growth of $S$ on this progression is
$$
 \lim\frac{2\log|S(N)|}{\pi N^2}=\frac{d_*a_*^2}{b^{2L+2}}\in(0,1)
$$
after taking $L$ large. No simultaneous avoidance of zeros of the smaller-rate rows is needed.

Every fixed member of $K$ finite and nonzero at all sufficiently large $N$ on this progression has integer rate. To handle old poles and indeterminacies, expand its separately collected numerator and denominator at $w=N+v$. For each of their finitely many $n$, the elliptic factors at $n(N+v)$ are independent of $N$ since $4\mid N$; the theta factor there is $e^{\pi n^2N^2/2+\pi n^2 Nv}u(nv)$. Grouping powers of the $u$'s by integer $e=\sum h_n n^2$ gives groups with common exponential $e^{\pi eN^2/2+\pi e Nv}$. Before this factor each Taylor coefficient at $v=0$ is rational in $N,\log N$, from the fixed coefficients of the elliptic germs and the expansions of $N+v,\log(N+v)$. Discard groups identically zero as germs over $\mathbf C(N,\log N)$; if all vanish the given numerator vanishes identically by its germ at any sufficiently large such $N$. Take the least $v$-order among the remaining groups and within it the largest $e$. A nonzero rational expression in $N,\log N$ is $N^\alpha(\log N)^\beta$ times a nonzero asymptotic constant, so this group dominates the actual leading Taylor coefficient. The residual factor $e^{\pi e Nv}$ preserves the order and has constant one. For a finite nonzero quotient, the numerator and denominator orders agree, hence its rate is the difference of two integers. This contradicts the displayed rate of $S$ and proves that no such nonzero $S$ belongs to $K$. The additive difference lemma gives joint independence at a single center, with every coprime scale.

## Adding distinct centers

Induct over any finite set of centers. At the induction hypothesis adjoin **all** positive coprime scales and all depths for each earlier center $c$, not just those in an initial finite selection. The resulting field $K'$ is purely transcendental over $K$ in the full earlier array $Y_{c,r,d,a}$. For a new center $b\ne c$, $\sigma_b Y_{c,r,d,a}=Y_{c,r,d,ba}$ and $(ba,c)=1$, so $K'$ is stable under the endomorphism.

If $F\in K'$ satisfies $\sigma_b F-F\in K$, then $F\in K$. Otherwise its minimal finite variable support is nonempty. Select a variable in it with maximum $v_b(a)$. The injective coefficient map on $K$ and injective relabeling $a\mapsto ba$ preserve genuine dependence on each of the relabeled variables (equivalently apply the formal partial derivative in the rational function field). Thus $\sigma_b F$ genuinely depends on the relabeled variable at a strictly greater $b$-adic index. Algebraic independence of the entire earlier array excludes that dependence from $F$ and from elements of $K$, a contradiction.

Take any potential algebraic relation at the new center over $K'$, first filling all lower depths for each participating scale so the triangular changes apply. The additive difference lemma over $K'$ would yield a nonzero constant combination $S$ of the transformed new primitives in $K'$. Its increment belongs to $K$, hence the descent just proved puts $S$ in $K$. The one-center growth computation excludes this. This proves the induction. No growth statement about a rational expression in primitives at another center is used.

In particular the new dimension arises on the same original p-local eligibility classes. It does not determine a low study-prime digit or remove its dilation denominator.
