# R2288 — A degree-five divisor from the quartic unit and ordinary class number growth on a smooth conic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-degree-five-divisor-from-the-quartic-unit-and-ordinary-class-number-growth-on-a-smooth-conic.md)。以下保留全部证明正文。

# A degree-five divisor from the quartic unit and ordinary class number growth on a smooth conic

Take the three-dimensional strict subspace $D$, its dual $V$, the joint unramified field $Y/F$, and the complete ordinary class group $P=\mathrm{Cl}(Y)[p^\infty]$ of [R2279](../notes/2026-12-12-ordinary-class-number-growth-in-all-but-two-top-cyclic-directions-and-a-line-of-true-unit-norms-at-equality.md). Assume the square compact pairing on $D$ has rank two and the genuine cubic norm conic $C:h=0$ of [R2284](../notes/2026-12-12-the-cubic-norm-conic-bounds-every-aligned-ordinary-class-layer-and-controls-a-fixed-power-of-the-square-quotient.md) is smooth. Let $a\in C(k)$ be the marked radical point, $k=\mathbf F_p$, $I$ the augmentation ideal of $\mathbf Z_p[V]$. All sufficiently large study primes of R2256 may be used for the ordinary unit statements. After discarding a set of relative density zero in this fixed positive-density set, the quartic unit below can be taken to be a primitive **elliptic** unit.

There is a section, well defined up to the choice of a primitive quartic unit and a common scaling,
$$
                      s_4\in H^0(C,\mathcal O_C(3)(-[a])).
$$
Its image is the entire new relation in the degree-two layer of square generators of the ordinary class group. In particular
$$
                  \dim_k e_4(I^2P/I^3P)=6-\mathbf1_{s_4\ne0}.       \tag{1}
$$
If $s_4\ne0$, its geometric zero divisor has degree **five**. In every degree $n\ge2p+1$ the whole aligned ordinary layer $e_{n+2}(I^nP/I^{n+1}P)$ has dimension at most the number of its rational zeros, hence at most five. For every integral quotient $M$ with pure square top as in R2284, $p^4M$ is a subquotient of the ordinary class groups of the at most five cyclic fields $M_x$ indexed by these zeros, with at most one cyclic $\mathbf Z_p[\zeta_p]$-contribution from each.

There is an unconditional class-number bound under the smooth-conic hypothesis, without first deciding $s_4$. For every line $\ell\subset V$,
$$
                 \frac{h_p(Y)}{h_p(Y^\ell)}\ge p^4,                \tag{2}
$$
with a bound of $p^5$ except in at most ten directions. Here $h_p$ is the order of the ordinary $p$-class group. If $s_4=0$, every direction has the $p^5$ bound. If (2) is an equality for even one line, then $s_4\ne0$, the primitive quartic unit normalized in weight four modulo $p^3$ is a genuine norm of an **ordinary unit from the whole degree-$p^2$ field $Y^\ell$**, and its full joint unit norm obstruction has order precisely $p$. In particular the five-field upper bound then follows from a single actual top cyclic class-number ratio.

## The second-degree relation from ordinary ideals

Write $W=e_2(P_V)$ and let $S=\operatorname{Sym}_k V$. In bases $u,v,w$ of $V$ with $u,v\in\ker a$, the two first-degree relations on the generators of $W$ are the columns of
$$
              L_1=\begin{pmatrix}-v&A\\u&B\end{pmatrix},
                    \qquad h=uA+vB.
$$
By R2279 they give all relations in degree one. Let $T_1=e_3(IP/I^2P)$ and $T_2=e_4(I^2P/I^3P)$, with the tame idempotents of R2256. Define $M_0=\operatorname{coker}(L_1:S(-1)^2\to S^2)$. Then $T_1=(M_0)_1$.

The group homology sequences show that the kernel of $(M_0)_2\to T_2$ is a quotient of the ordinary quartic joint unit norm group. Indeed for $IP\to P\to P_V$ there is an exact sequence
$$
 e_4H_2(V,P_V)\longrightarrow e_4H_1(V,IP)
        \longrightarrow e_4H_1(V,P)\longrightarrow0 .
$$
The last zero uses $e_3P_V=0$, by the cubic base class vanishing and the square-weight commutator kernel of R2263. The universal coefficient sequence for the trivial $V$-module $P_V$ identifies $e_4H_2(V,P_V)$ with $\bigwedge^2 V\otimes W$: the remaining Tor contribution in this weight involves $e_3P_V$ and is zero. Next use $I^2P\to IP\to IP/I^2P$. The image of $e_4H_1(V,IP)$ in $V\otimes T_1$ is the kernel of multiplication onto $T_2$. The image of $\bigwedge^2V\otimes W$ there consists of the antisymmetry relations. For a lift $c$ of $\bar c\in W$ and directions $t,t'$ the alternating two-cycle maps to the one-chain with terms $t\otimes (t'-1)c-t'\otimes(t-1)c$, up to common sign. This follows directly by applying the bar boundary to the two possible orders of the group elements. Therefore
$$
   (V\otimes T_1)/\mathrm{im}(\bigwedge^2V\otimes W)=(M_0)_2.
$$
This is precisely imposing commutativity in degree two after multiplying all the degree-one relations. We get a surjection from $e_4H_1(V,P)$ onto the kernel in question.

As in the full norm sequence (3) of [R2274](../notes/2026-12-12-a-smooth-cubic-norm-conic-forces-a-bogomolov-multiplier-in-the-ordinary-hilbert-class-field.md), $e_4H_1(V,P)=e_4(U_F/N_{Y/F}U_Y)$: the two neighboring terms have scalar weights two and three only. This finite group is cyclic because the ordinary quartic unit line of $F$ has rank one and no $p$-torsion. Normalize a primitive representative $\varepsilon_4$ by the integral group-ring lift of $e_4\bmod p^3$ so its joint norm obstruction is purely quartic. Its image in $(M_0)_2$ is the relation $s_4$. This construction uses the full ordinary groups; it also applies when the quartic norm quotient is nonzero but its image in the indicated layer is zero.

For the geometric identification, sending the two named generators to $u,v$ identifies $(M_0)_n$ with the degree-$(n+1)$ part of the point ideal $(u,v)$ in $S/(h)$. Indeed a relation $uQ+vR=hT$ in $S$ reduces, by subtracting $(A,B)T$, to an ordinary syzygy of $u,v$, generated by $(-v,u)$. On the smooth conic, degree-three forms through $a$ modulo $hS_1$ give all of $H^0(C,\mathcal O_C(3)(-[a]))$. For example restriction of cubic forms to a plane conic is surjective by the hypersurface exact sequence, and vanishing at $a$ imposes precisely this point condition. This space has dimension six. The conic is a rational curve over $k$ since it has the point $a$, and the indicated line bundle has degree $6-1=5$. This proves (1) and the divisor statement. Its value at $a$ is the value in the fiber of the point ideal on the smooth conic; mere vanishing of a representative plane cubic at $a$ does not decide that value.

## The whole high layers and the integral quotient

Write the relation $s_4$ in $(M_0)_2$ as a column $q=(Q,R')$ of quadratic forms on the two generators. Along $C$ the first matrix $L_1$ has constant rank one: its first column vanishes only at $a$, and its second does not vanish at $a$ by smoothness there. Its fiber cokernel is a line. In that line $q(x)$ is the value of $s_4$, up to scale from the homogeneous trivialization. This also follows by sheafifying the point-ideal isomorphism above. The weight-aligned sequence is a quotient over $S$ by both $L_1$ and $q$. As in R2284, the projective Frobenius binomials annihilate this whole sequence, and homogeneous evaluation modulo them is an isomorphism onto all rational point values in every degree at least $2p-1$. For $n\ge2p+1$ this applies simultaneously to degrees $n,n-1,n-2$. The cokernel of the presentation with two linear columns and one quadratic column in that degree has exactly one dimension at the rational zeros of $s_4$ and zero elsewhere. This gives the upper bound on the full aligned group.

For the integral statement let $M$ have pure square top. The two weight-two generators of R2284 generate $M$ over $\mathbf Z_p[V]$. Lift the entries of $q$ to $I^2$. Their action on these generators has sum in $I^3M$ by the just-proved relation. Correct the entries within $I^3$ to obtain an exact relation and project the two coefficients to tame weight two. The first-order matrix has the exact integral lift of R2284. At a projective character $\zeta_p^x$ the two linear columns are $\lambda$ times integral columns reducing to $L_1(x)$, and the new column is $\lambda^2$ times an integral column reducing to $q(x)$. Here $\lambda=e_1(\zeta_p-1)$ is the tame eigenuniformizer; dividing weight-two entries by $\lambda^2$ gives Galois-fixed integral coefficients. These divisibilities and reductions follow by evaluation of products of differences in $I^2/I^3$.

Away from $C$, $\lambda$ kills the entire branch module by R2284. At a point on $C$ with $s_4(x)\ne0$, one of the reduced linear columns together with $q(x)$ forms a basis of $k^2$. Multiplying that integral linear column by $\lambda$ gives a matrix equal to $\lambda^2$ times an invertible matrix. Thus $\lambda^2$ kills the whole branch. In both cases $p$ kills it. At the remaining points on $C$ one reduced linear column is nonzero, leaving at most a single cyclic contribution after multiplication by $p$. Using $p^3e_{[x]}=pN_{\ker x}-N_V$ and the subsequent multiplication by $p$ exactly as in R2284 proves the asserted integral subquotient bound, including descent through the ordinary norm kernels.

## The ten directions and the true quartic norm

For $\ell=kt$ let $t$ also denote the corresponding linear form on $D$. Its multiplication on $(M_0)_0=W$ is injective in degree one because the point ideal lies in the domain $S/(h)$. This gives two independent images of $(t-1)P$ in $IP/I^2P$. Multiplication by $t$ on $T_1=(M_0)_1$, of dimension four, is also injective into $(M_0)_2$. On passage to $T_2$ it loses at most one dimension. It loses none unless $s_4\ne0$ and
$$
                   s_4\in t (M_0)_1 .
$$
These second contributions arise in $(t-1)IP\subset I^2P$ and hence can be multiplied in cardinality with the first contributions. We obtain $|(t-1)P|\ge p^5$ in every direction, and $p^6$ where there is no loss. By the ordinary cyclic class-number formula (9) of R2279 this proves (2).

For the count, $(M_0)_1$ identifies with $H^0(C,\mathcal O_C(2)(-[a]))$ by the same point-ideal calculation. The containment just displayed means that the degree-two intersection divisor $C\cdot(t=0)$ is a subdivisor of the degree-five zero divisor of $s_4$. Distinct lines give distinct intersection divisors, since linear sections on the conic have no kernel and proportional divisors give proportional sections. Even over the algebraic closure a degree-five effective divisor has at most $\binom52$ effective subdivisors of degree two: label its five points with repetition and choose two labels. This proves the claimed bound of ten.

At equality in (2), $|(t-1)P|=p^5$. Both indicated dimensions must be minimal, $s_4\ne0$, and $(t-1)P\cap I^3P=0$, since its images in the first two layers already have total order $p^5$. Choose $z\in I P$ lifting the cubic element of $T_1$ whose product by $t$ in $(M_0)_2$ is $s_4$. Then $(t-1)z$ is in $I^3P$ and consequently vanishes. The actual bar one-cycle in direction $t$ with coefficient $z$ defines a class in $H_1(V,IP)$. Its quartic component maps to $s_4$ by the construction above. Its image in $e_4H_1(V,P)$ is therefore a generator of the cyclic quartic norm quotient, as it has nonzero image in an elementary group. Under passage to $Y^\ell$ this bar cycle goes to zero, since its group direction becomes the identity. On coefficient classes this map uses the ordinary ideal norm and on base unit quotients it is the natural surjection, as proved for arbitrary intermediate elementary quotients in R2279. Thus the quartic unit quotient for $Y^\ell/F$ vanishes. There is a genuine unit $b\in U_{Y^\ell}$ with $N_{Y^\ell/F}b=\varepsilon_4$. Viewing $b$ in $Y$ gives norm $\varepsilon_4^p$ there. The joint obstruction is nonzero by $s_4\ne0$ and is generated by $\varepsilon_4$, so its order is exactly $p$.

## Primitive elliptic units in the quartic slot

At all the finitely many old places, a fixed good-reduction power of Frobenius in the CM representation has absolute value greater than one, so its fourth power is nontrivial residually outside finitely many study primes. The connected study place has full tame inertia. At the other study place the residual unit root is $a_p(E)\bmod p$. For study primes $p\le X$ of R2256, $|a_p|\le2\sqrt X$ and $a_p\equiv2\bmod4$, so $a_p\ne\pm1$. For each such integer $b$ there are $O(\log X)$ prime divisors of the nonzero integer $b^4-1$. Consequently at most $O(\sqrt X\log X)$ study primes have $a_p^4=1\bmod p$. They have relative density zero in the fixed positive-density splitting set. The same elementary count applies to any fixed finite list of positive exponents with $b^j-1\ne0$.

For the remaining sufficiently large primes the vanishing argument of R2256 applies with $(k,j)=(4,0)$ in Han's split-prime main theorem. The fixed critical algebraic value is nonzero by absolute convergence at $s=4$ and all fixed factorial and algebraic factors exclude only finitely many primes. The residual fourth character is nontrivial at all study and old decomposition groups by the preceding paragraph. Thus a fourth-character ordinary class group character downstairs would give a strict class in the vanishing critical Bloch–Kato group, by prime-to-$p$ descent and the local permutation argument of R2256. It follows that $e_4\mathrm{Cl}(F)[p^\infty]=0$, and Rubin's characterwise elliptic-unit index theorem makes the chosen quartic ordinary unit generator an actual projected elliptic unit. [B. Han, *On Bloch–Kato conjecture of Tamagawa numbers for Hecke characters of imaginary quadratic number field*, §§2.2, 6.1](https://arxiv.org/pdf/math/9707236). [K. Rubin, *Global units and ideal class groups*, Theorem 3.3](https://doi.org/10.1007/BF01388983).

Primitivity of this quartic unit across the indicated primes does not determine its second-degree relation $s_4$. The results above make an exact top class-number equality sufficient for its nonvanishing and leave open the occurrence of such a bound, or a different nonvanishing input, at infinitely many study primes.
