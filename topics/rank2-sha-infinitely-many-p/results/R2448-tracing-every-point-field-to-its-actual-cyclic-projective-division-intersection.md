# R2448 — Tracing every point field to its actual cyclic projective division intersection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-tracing-every-point-field-to-its-actual-cyclic-projective-division-intersection.md)。以下保留全部证明正文。

# Tracing every point field to its actual cyclic projective division intersection

For $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$, fix a sufficiently large study prime $p$ of either type and $m\ge1$. Set $F=K(E[p^m])$ and $T_m=F^{(\mathbf Z/p^m)^\times}$, where rational scalars act on both coordinates. The CM division group over $K$ is abelian, and the projective group $\operatorname{Gal}(T_m/K)$ is cyclic of order $p^{m-1}(p-\chi_K(p))$. For any finite $L/K$ in the given algebraic closure put
$$
 I=L\cap F,\qquad S=L\cap T_m,\qquad
 J_m(L)=LF\big([p^m]^{-1}E(L)\big).
$$
The field $L$ and its normal closure can have arbitrary degrees. Let $X_m(L)$ denote the subgroup of $H^1(\mathbf Q,E)[p^m]$ whose original torsion-coefficient lifts vanish on $G_{J_m(L)}$. All rational point Kummer maps vanish there, so this is a well-defined subgroup of the Weil–Châtelet group. One can also work over $K$ instead, keeping the full CM-linear group.

**Theorem.** There are inclusions
$$
                  [L:S]X_m(L)\ \subset\ X_m(S)\ \subset\ X_m(L).
$$
Thus if $[L:S]$ is prime to $p$, the two groups agree exactly. This compares full point groups using the actual cyclic subfield $S$ with no normality assumption on $L$. If $p\nmid[L:K]$, then $X_m(L)$ is zero unless $T_1\subset L$, and in that case it is precisely $X_1(T_1)$. For large inert $p$ it always vanishes; for large split $p$ the only possibility is the one fixed residual group of dimension at most one from [R2436](../notes/2026-12-12-one-projective-cm-field-at-the-first-layer-controls-the-ambiguity-from-all-prime-to-p-point-fields.md). This holds for fields whose own degree is prime to $p$, even when their normal closures have order divisible by $p$.

### Trace of the actual point arguments

Write $R=\mathbf Z/p^m$, $V=E[p^m]$, and $U=E(L)/p^mE(L)$. On $G_{LF}$ the image of evaluating the point Kummer maps is an $R$-submodule of $\operatorname{Hom}_R(U,V)$. For a lift $y$ of an element of $X_m(L)$, its evaluation on $G_{LF}$ factors through this submodule. The target $V$ is free over the self-injective ring $R$. Extend the resulting linear map to the whole ambient module. By finite $R$-duality with free coefficients, such a map is a finite sum of evaluations at actual point classes followed by fixed matrices $A_j\in\operatorname{End}_R(V)$. Thus for some $P_j\in E(L)$,
$$
                y|_{G_{LF}}=\sum_j A_j\,\kappa_{LF,m}(P_j).
$$
There is no equivariance condition on the chosen matrices and no need for the normal closure of $L$.

Transfer this identity to $G_F$. The coefficient $V$ is trivial there, so every constant $A_j$ commutes with transfer. Put $e=[L:I]=[LF:F]$. The result is
$$
              e\,y|_{G_F}=\sum_j A_j\,\kappa_{F,m}
                                      (\operatorname{Tr}_{L/I}P_j).
$$
Indeed $F/I$ is Galois and $F\cap L=I$, so $F$ and $L$ are linearly disjoint over $I$. To see the degree formula directly, the image of $\operatorname{Gal}(FL/L)$ on $F$ has fixed field $F\cap L$. The $F$-embeddings of $FL$ therefore restrict bijectively to the $I$-embeddings of $L$. The actual point trace in the transfer is precisely the displayed $I$-point, even for nonnormal $L/I$.

Now the image of the rational-scalar subgroup $\operatorname{Gal}(F/T_m)$ on $I$ is $\operatorname{Gal}(I/S)$, since $I/K$ is abelian and its fixed field under that subgroup is $S$. Pick one scalar for each member of $\operatorname{Gal}(I/S)$ and conjugate the last identity on $G_F$ by a lift to $G_K$. The original $y$ is invariant under this action on restricted cohomology, and rational scalars commute with every $A_j$ as an $R$-linear matrix. Summing the identities gives
$$
                [L:S]\,y|_{G_F}
                    =\sum_j A_j\,\kappa_{F,m}(\operatorname{Tr}_{L/S}P_j).
$$
All the point arguments now belong to $E(S)$. The right hand side vanishes on $G_{J_m(S)}$. This proves the first inclusion, and the second follows from $J_m(S)\subset J_m(L)$. Invertibility of $[L:S]$ on $p^m$-torsion gives the equality in the statement.

If $[L:K]$ is prime to $p$, then $S\subset T_1$. Every subfield of $T_m/K$ is stable over $\mathbf Q$: the group over $K$ is cyclic and rational conjugation preserves its subgroups. Hence R2436 applies over the genuinely prime-to-$p$ Galois field $S$ and gives the last assertions. Positive-density local detection of a surviving $L$-class occurs at degree-one places of $L$, as in [R2440](../notes/2026-12-12-one-ordinary-coordinate-detects-the-full-original-period-after-prime-to-p-base-change-and-the-degree-loss-at-arbitrary-places.md). Over nonnormal $L$ it concerns the specified places.

### A consequence in the inert tower

At inert $p$ write $n=v_p([L:K])$. If $T_1\not\subset L$, [R2440](../notes/2026-12-12-one-ordinary-coordinate-detects-the-full-original-period-after-prime-to-p-base-change-and-the-degree-loss-at-arbitrary-places.md) already implies $p^n X_m(L)=0$ by the semilinear trace argument (the proof there works for full Weil–Châtelet lifts). If $T_1\subset L$, the field $S$ equals precisely $T_t$ for some $1\le t\le m$, since the projective group is cyclic and the full tame part occurs. Let $U_{t-1}$ be its pure wild subfield over $K$ of degree $p^{t-1}$.

For $x\in X_m(T_t)$, the semilinear calculation in R2440 over $F$ gives $p^t y|_{G_F}$ as an actual $T_t$-point Kummer evaluation. When $t=m$ this follows directly from the coefficient exponent. Since $\operatorname{Gal}(F/T_t)$ contains the central rational scalar $-1$, restriction from $H^1(T_t,V)$ to $G_F$ is injective. Thus $p^t x$ vanishes over $T_t$. It already vanishes over $U_{t-1}$, by transfer through the relative tame degree $p+1$. Consequently $p^tX_m(T_t)$ restricted to $K$ lies in the actual base capitulation kernel $B_{t-1}$ of the supersingular anticyclotomic tower. The pure $p$-power part of the projective CM tower is the anticyclotomic $\mathbf Z_p$-extension: the scalar quotient is inverted by conjugation, its wild part has group $\mathbf Z_p$ by full CM inertia, and $K$ has its unique anticyclotomic $\mathbf Z_p$-extension (equivalently use the ring class tower at $p$, whose old CM and unit factors have order prime to $p$).

The [supersingular capitulation identity](../notes/2026-12-11-the-original-tate-shafarevich-classes-that-capitulate-in-the-supersingular-anticyclotomic-tower.md) gives $\ell_{\mathcal O}B_j\le j/2+O_p(1)$: the exact length plus a nonnegative trace deficit is the sum of the primitive point multiplicities, eventually alternating between zero and one. This earlier bound is for the actual restriction kernel on the Weil–Châtelet group, so it applies to the classes here. Original rational classes inject into $H^1(K,E)$ at odd $p$. For an element of order $p^a$ in $X_m(L)$ the two transfers and this length bound imply
$$
                a\le n-(t-1)+t+(t-1)/2+O_p(1)
                  \le \tfrac32 n+O_p(1).
$$
In particular at fixed large inert $p$, fields hiding original classes with $a\to\infty$ must have $v_p([L:K])\ge 2a/3-O_p(1)$. The constant comes from the initial multiplicities in the indicated fixed tower. It has no asserted uniformity across $p$. The result puts the remaining extra loss entirely in one explicit family of point fields and does not determine the original usual corank.
