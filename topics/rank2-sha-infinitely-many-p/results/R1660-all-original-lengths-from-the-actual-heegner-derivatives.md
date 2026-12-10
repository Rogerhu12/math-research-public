# R1660 — All original lengths from actual Heegner derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-all-original-primary-lengths-from-the-actual-heegner-derivatives-in-arbitrary-residual-dimension.md)。以下保留全部证明正文。

# All original primary lengths from the actual Heegner derivatives in arbitrary residual dimension

**Proved under terminal nonvanishing; the lower bounds need no such hypothesis.** Work with the fixed curve $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and the genuine nonsplit Cartan Heegner derivatives of [the cubic exponent theorem](../notes/2026-12-10-the-full-exponent-of-the-original-primary-group-from-the-rational-scalar-when-a-cubic-heegner-class-is-primitive.md). Take a large retained study prime of [the flag](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md). Write $d=\dim S$ for $S=\operatorname{Sel}_p(E/\mathbf Q)$, $n=d-2=2k>0$ and write the original usual primary as
$$
 \Sha(E/\mathbf Q)[p^\infty]\simeq\bigoplus_{i=1}^{k}G(a_i)^2,\qquad
 a_1\ge\cdots\ge a_k\ge1,\quad
 G(a)=\mathbf Z/p^a,\quad G(\infty)=\mathbf Q_p/\mathbf Z_p.
$$
This notation is possible by parity and the alternating pairing on the finite quotient. At precision $p^b$ take distinct auxiliary primes inert in both quadratic fields with $p^b\mid\ell+1$ and primitive reduction of the old negative point $T_-$. Call a tuple of these primes deep to $b$. Denote by $\kappa_{J,b}$ the ordinary product of the first cyclic derivatives for the set $J$, as a class in $H^1(F,E[p^b])$, **with transverse conditions at $J$**. Let $s_m$ be the supremum of the integers $b\ge1$ such that all these classes for $|J|=m$ deep to $b$ vanish, with zero allowed by convention. The proof below shows vanishing at every positive level up to the stated threshold; it does not infer this from a nesting of the prime sets.

Assume there is a tuple of $2k+1=d-1$ auxiliary primes at depth one with nonzero $\kappa_{J,1}$. Then
$$
 \boxed{\qquad s_{2t-1}=s_{2t}=\sum_{i=t}^k a_i
                          \quad(1\le t\le k),\qquad s_{2k+1}=0 .\qquad} \tag{1}
$$
Thus $v_p(\gamma_p)=s_1$ for the actual one-prime scalar of the cubic exponent theorem, so the usual primary is finite exactly when $\gamma_p\ne0$, in which case its order is $p^{2v_p(\gamma_p)}$. The infinite initial segment of the sums counts the number of divisible pairs. The finite tail recovers all finite lengths by successive differences. Without the terminal hypothesis the two left-hand quantities at each $t$ are still **at least** the indicated sum.

A sufficient condition for the hypothesis is $b_{d-1}=n$ on any of the actual flags, in particular $b_1=n$. Indeed modulo $p$ the degree-$r$ cyclic divided derivative of the trace to a slope with nonzero coefficients $c_i$, $r=d-1<p$, restricts upstairs to
$$
               \Big(\prod_i c_i\Big)\prod_i D_1^{(i)}U .
$$
Expand $\binom{\sum c_i j_i}{r}$ as a polynomial in the individual exponents. Terms missing a variable are killed by the corresponding coordinate norm. Only the squarefree monomial remains, with the displayed coefficient. The trace includes all fibers and the prime-to-$p$ traces, so this is the complete first-derivative product at those primes. If $b_r=r-1$, the cyclic derivative is nonzero by the [cyclic order calculation](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). It stays nonzero upstairs by Kummer injectivity in the absence of residual torsion. This proves the hypothesis.

## Dividing a truncated system

We use the [finite-level rank argument](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md), [simultaneous evaluations at prescribed depth](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md) and their application to this parametrization in the cubic exponent theorem. For precision $b$, fix any lower bound $B\ge b$ on the depth of primes used, including fresh probes. The classes have positive sign at odd cardinalities and negative at even cardinalities: the initial sign is negative and inversion negates each first derivative modulo the norm and $p^b$. The norm terms vanish by the zero Hecke coefficients, and translating the markings does not change a first derivative product modulo $p^b$ for the same reason. At a new prime, the finite value at the lower vertex corresponds by an invertible linear map to the transverse value at the upper vertex, reversing the sign. We only use linearity, preservation of order and compatibility with reduction.

These rules persist through any truncation in cardinality and the following division. If the classes through size $l$ all have zero reduction to level $c<b$, then they are uniquely the images of classes with coefficients in $E[p^{b-c}]$ under the inclusion into $E[p^b]$. This follows from the coefficient exact sequence and $E(F)[p]=0$. The finite local condition descends by the ordinary Weil–Châtelet Kummer quotient. At an auxiliary prime the local coefficients are constant at all these levels. The transverse condition is the kernel after restriction to the full local ring class extension, where coefficient inclusion on $H^1$ is injective as well. The comparison maps at the two levels agree on inclusion, equivalently divide the relation on the two free cyclic lines by $p^c$. Thus the divided classes still form a system through size $l$ at precision $b-c$, even though they need not be the original classes of that precision.

At precision $c\le a_t$ there is a free positive ordinary Selmer subgroup of rank $2t+2$ over $\mathbf Z/p^c$ (include the two points). For any system of the indicated kind through size $2t+1$ this kills all its classes through size $2t$. In fact a nonzero negative class at even size $m\le2t$ has a nonzero order-$p$ multiple. Choose a primitive element of the free positive subgroup vanishing at those $m$ primes: $m$ linear rows impose at most $m$ diagonal constraints by Smith form. A new prime can simultaneously detect the order-$p$ class and the primitive vector modulo $p$, also retaining a primitive value of $T_-$ and depth $B$. The next positive class pairs nontrivially with this vector there and trivially everywhere else, contradicting reciprocity. A nonzero positive class at odd size at most $2t-1$ produces a nonzero negative class one step higher by a detecting prime. These fresh choices only require avoiding a bounded number of hyperplanes in the residual translation spaces; they apply to transverse global classes as well as ordinary ones.

Start at precision $b$ through size $2k+1$. For $t=k,k-1,\dots,1$ use precision $c=\min(a_t,\text{remaining precision})$ on the current system. The reduction vanishes through size $2t$. If any precision remains, divide by this block as above and retain the system through size $2t$; this includes size $2(t-1)+1$ needed at the next step. Thus at every $b\le\sum_{i=t}^k a_i$ the original classes through size $2t$ vanish, without a primitive hypothesis. This proves the lower bounds.

## Moving the terminal class

Suppose $J$ is a nonzero residual tuple of size $d-1$. Its class $X$ is ordinary and strict at $J$, since all lower classes vanish modulo $p$ and the transverse and finite conditions intersect trivially. In fact the switched positive group at $J$ has dimension one and the negative group is zero. A nonzero negative class there would be detected together with $X$ at a fresh prime; pairing with the actual next negative derivative contradicts reciprocity, since both classes are transverse at $J$. Similarly, if there were two positive dimensions, take a fresh prime detecting $X$. The next negative derivative is nonzero, and at least one nonzero old switched positive class vanishes at that fresh prime. Apply the preceding argument with signs reversed at this enlarged tuple. Hence the $d-1$ rows on $S$ are independent: their joint kernel is contained in this one positive dimension.

For $v\in J$ let $J_0=J\setminus\{v\}$. The switched negative group at $J_0$ is a line with nonzero finite value at $v$: relaxing $v$ gives a maximal isotropic line, which cannot be transverse since the switched negative group at $J$ is zero. Write $u$ for a generator. For a new prime $h$ impose a positive row nonzero on $X$ and a nonzero finite value of $u$, together with the old negative point condition. The negative derivative at $J\cup\{h\}$ pairs nontrivially with $u$ at $h$ by local comparison. It pairs trivially outside $h,v$, including at $J_0$ by transversality. Thus its singular value at $v$ is nonzero and consequently the actual residual class at $J_0\cup\{h\}$ is nonzero. No assumption that $u$ is ordinary is used: its evaluations can be prescribed jointly with the positive row and $T_-$ by the same translation argument.

Order a residual basis of $S$ with the points first followed by the paired factors in decreasing order, using a splitting of the primary Selmer group into the divisible point group and the displayed factors. We can replace **all** the primes one by one by primes as deep as desired, with final rows
$$
                      (1,\lambda,\ldots,\lambda^{d-1})
$$
in that basis, using distinct $\lambda\in\mathbf F_p$ and allowing row rescaling. At each step the functional on the current nonzero $X$ excludes at most $d-1$ values and avoiding the already used parameters excludes at most $d-2$. By the no-loss bound $2d-3<p$. The prescriptions are therefore simultaneous at each step. In the final tuple, any $j$ rows are independent on the first $j$ coordinates. This proves $s_{2k+1}=0$, since a nonzero residual reduction at a deep tuple implies a nonzero class there at its full depth.

## Recovering the upper bounds without estimating an index

Fix $t$ with $a_t<\infty$ and $b>\sum_{i=t}^k a_i$. Use the preceding deep tuple at depth $b$. Suppose first that every class of size $2t$ vanished at this depth. Alternatively if all classes of size $2t-1$ vanished, those of size $2t$ would be ordinary and strict at their supports by local comparison. They would therefore be zero as well: the ordinary negative group is generated by $T_-$, which is primitive at these primes.

At current precision $c=b$, every class on a subset of size $2t+1$ is now ordinary and strict. It is killed by $p^{a_t}$. Indeed after multiplying by $p^{a_t}$ it belongs to the sum of the points and the first $t-1$ pairs. No nonzero element of that sum at precision $c$ can be strict on these $2t+1$ rows. Otherwise an order-$p$ multiple would give a nonzero vector on the first $2t$ coordinates killed by the same rows, contrary to their independence. This uses injectivity of the coefficient inclusions locally at the auxiliary primes and the identification of the original Selmer groups with the corresponding nested torsion groups. Consequently at precision $c-a_t$ all these classes vanish, by compatibility of the Kolyvagin derivatives. The next even size vanishes as well, using the negative point argument if this size occurs.

Repeat on subsets of this same tuple with $t+1,\dots,k$, always at the precision left after the preceding subtraction. All prior rows remain available and all remaining precisions are positive. At the last step this forces the terminal class to vanish modulo $p$, contrary to construction. This proves the upper bounds and (1). The ideal of the one-prime values is still generated by $\gamma_p$ on the selected primes: the probes attaining a primitive rational row and primitive negative point value are among them, by the all-powers calculation.

Thus even for more than one pair the one-prime scalar cannot vanish in the finite case when a terminal class is primitive. This argument does **not** rule out an infinite pair: then the corresponding initial sums are infinite and are consistent with terminal nonvanishing.
