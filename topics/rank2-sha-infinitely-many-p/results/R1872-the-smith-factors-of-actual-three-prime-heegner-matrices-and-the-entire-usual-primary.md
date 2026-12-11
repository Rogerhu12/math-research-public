# R1872 — The Smith factors of actual three-prime Heegner matrices and the entire usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-smith-factors-of-actual-three-prime-heegner-matrices-and-the-entire-usual-primary.md)。以下保留全部证明正文。

# The Smith factors of actual three-prime Heegner matrices and the entire usual primary

Take $E=389\mathrm a1$, $y^2+y=x^3+x^2-2x$, $K=\mathbf Q(\sqrt{-7})$, and the full ring class points of [the integral alternating scalar theorem](../notes/2026-12-07-one-integral-alternating-scalar-for-all-original-first-heegner-derivatives.md). Write $P_1,P_2$ for the two rational generators and $P_-$ for the fixed negative generator up to fixed index. Fix a sufficiently large ordinary study prime $p$. Put
$$
       T=\Sha(E/\mathbf Q)[p^\infty],\qquad
       \delta=\operatorname{corank}_{\mathbf Z_p} T .
$$
At depth $b\ge1$ put $m=p^b$, $R=\mathbf Z/m$. Use primes $r\nmid7\cdot389p$ inert in $K$ with
$$
                     m\mid r+1,\qquad m\mid a_r(E).                    \tag{1}
$$
Thus $K[r']$ splits locally at $r$ for any conductor $r'$ made of other such primes. For a fixed pair $J=\{i,j\}$ require the following two tests on **fixed points**, using the finite local Kummer values over $K$.

* The positive rows at $i,j$ on $P_1,P_2$ form an invertible matrix over $R$.
* The negative value at $i$ on $P_-$ is a unit.

There are such pairs at every depth by simultaneous Kummer translations. No condition on any unknown Selmer class is required to choose $J$. Take two lists of further primes $v_1,\ldots,v_n$ and $w_1,\ldots,w_n$, with all primes in the construction distinct and satisfying (1). Choose a generator $\sigma_r$ of each local relative ring class group and put $D_r=\sum_{a=0}^{r}a\sigma_r^a$.

Form the $n$ by $n$ matrix
$$
             B_{kl}=\operatorname{Kum}_{w_k}^+
                 \left(D_iD_jD_{v_l}\,Y[ijv_l]\right)\ \in R.         \tag{2}
$$
This is an ordinary finite-field measurement. Reduce the point at any prime above $w_k$ into $E(\mathbf F_{w_k^2})$, take its image modulo $m$ times that group, and read the positive line in a fixed basis for the row. It is immaterial which prime is chosen by the invariance in the proof. Neither a rational representative of a cohomology class nor a division by a conjectural order is needed for the entries.

**Theorem.** For each such $p$ the following are equivalent.

1. The whole usual $T$ is finite.
2. At some depth and some admissible pair $J$, some matrix (2) of size three has nonzero determinant in $R$.
3. For every $n$, at every sufficiently large depth depending on $p,n$, for **every** admissible pair $J$ one can choose the two lists so that $\det B\ne0$.

If $T$ is infinite, all these matrices factor through $R^2$, at every depth, even without the two fixed-point tests. If $\delta\ge4$ every entry is zero.

There is more information when $T$ is finite. Write
$$
        T\simeq\bigoplus_{a=1}^g\mathbf Z/p^{e_a},
              \quad e_1\ge\cdots\ge e_g>0,\qquad h=v_p(\mu_p),
$$
where $\mu_p$ is the scalar of the cited theorem, so $h<\infty$ and $p^h T=0$. For $n\ge g$, $n\ge1$, and $b>h$, one can arrange the exact Smith exponents of (2) to be
$$
              h-e_1,\ldots,h-e_g,\ \underbrace{h,\ldots,h}_{n-g}.      \tag{3}
$$
In particular for $b>nh$ the determinant so obtained has valuation $nh-\operatorname{length}T$. For $n<g$ one can take a minor with the first $n$ exponents of (3). The result uses all finite factors of $T$, including both copies in each alternating pair.

## 1. Local readings at precision $m$

For a squarefree support $I$ let $k_I$ denote the descended Kummer class of the full derivative and $S_I^\epsilon$ the ordinary Selmer group in reflection sign $\epsilon$ with the transverse condition at $I$. We recall the exact facts used, since (1) is imposed at an arbitrary finite precision rather than an exact valuation.

The class number is one. The product derivative is invariant modulo $m$ by $(\sigma_r-1)D_r=r+1-N_r$ and $N_rY=a_rY_{\rm old}$. The residual image over $K$ is full for the large primes under consideration, so no $p$-torsion occurs in an abelian ring class extension. Kummer descent is unique. Inversion and the Fricke sign give $k_I\in S_I^{(-1)^{1+|I|}}$. At primes outside the support the conditions follow from unramifiedness and good reduction, including the unramified norm surjectivity argument at $p$. At $389$ use the split-place local vanishing for large $p$ as in the [fixed field comparison](../notes/2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). At $r\in I$, reduction of the entire derivative is zero modulo $m$ since inertia fixes the reduction and $m\mid\sum_{a=0}^{r}a$. This gives transversality. The transverse line in each sign is the kernel of local restriction to the totally ramified ring class extension. Each signed plane is the sum of free finite and transverse lines, isotropic and perfectly paired over $R$.

Write $f_r,t_r$ for coordinates in the finite and transverse lines, using the appropriate sign. The edge identity is
$$
                  t_r(k_{I+r})=\text{unit}\cdot f_r(k_I).             \tag{4}
$$
For a direct verification put $g=\operatorname{Frob}_r$ on reduction and $A$ equal to the reduction of the old derivative. The finite cocycle at Frobenius over $K$ is $(g^2-1)(A/m)=(a_r g-(r+1))(A/m)$. The new inertia cocycle on the chosen generator is $(a_r-(r+1)g)(A/m)$, by the displayed derivative identity before descent and reduction of the new point to $gA$. In detail the correction subtracted from the inertia difference of a division point is $(r+1)/m$ times the new pre-derivative point minus $a_r/m$ times the old derivative. The inertia difference reduces to zero. The two displayed evaluations are carried into one another by $g$, since $a_r(g^2-1)(A/m)=0$. This also proves (4) when both congruences hold more deeply. These local calculations use the usual compatible choice of old points. A translate gives the same derivatives modulo $m$. The local readings in (2) are now precisely $f_{w_k}(k_{J+v_l})$.

## 2. Simultaneous rows and the infinite case

We use the following row prescription on any finite signed $R$-submodules of global cohomology, even with singular support. Any one $R$-linear functional on each sign may be prescribed simultaneously as finite localization at a fresh prime (1), up to choices of local bases. To see this, restrict to $K(E[m])$. The restriction on global cohomology is injective by the central scalar $-1$. The joint image of the translations on the given module $A$ fills $\operatorname{Hom}_R(A,E[m])$. Indeed it is stable under the full matrix algebra, so it consists of two copies of a submodule of $A^*$. A proper submodule has a nonzero annihilator in $A$ by duality over $R$, contradicting injection. The full image over $K$ holds for large $p$ by the open image theorem for this fixed non-CM curve and disjointness of the quadratic field. Varying a lift of complex conjugation by these translations varies the evaluations on its square by twice the projections to the two corresponding eigenlines. Chebotarev gives the claim. The same proof with joint choices at finitely many new primes is applied successively.

Suppose $\delta\ge2$. This includes every infinite case by parity. The $m$-torsion of the divisible part of the positive usual Selmer group is a free $R$-module of rank $2+\delta$, inside the ordinary $m$-Selmer group by absence of residual invariants. In its kernel at $J$ fix a free direct summand $U$ of rank $\delta$. This is possible by Smith reduction of the two rows even if they are not surjective. After imposing any one additional $v$, the kernel inside $U$ still contains a primitive $u$.

For any even support with a primitive strict positive ordinary class, the negative derivative is zero. Otherwise choose a fresh prime at which the negative derivative has nonzero finite reading and the strict class has unit finite reading. Equation (4) and reciprocity give a contradiction by pairing the new positive derivative with that strict class. For the odd support $J+v$, the positive derivative belongs to $Ru$. Otherwise one can prescribe zero on $u$ and a nonzero value on the derivative at a new prime by duality on the quotient by $Ru$. The resulting even derivative has nonzero singular reading, contradicting the even assertion. Thus all columns belong to $U$ when $\delta=2$. If $\delta\ge4$ two independent basis vectors of a free summand can be used as $u$, giving zero. The fixed factorization of (2) follows at full precision.

## 3. The paired localization maps when the primary is finite

Now assume $T$ finite and $b>h$. We use the precise inputs of [the integral alternating scalar theorem](../notes/2026-12-07-one-integral-alternating-scalar-for-all-original-first-heegner-derivatives.md). They give $\mu_p\ne0$, $p^h T=0$, and $k_{\{i\}}$ is $\mu_p$ times the alternating combination of $P_1,P_2$ from the finite row at $i$, multiplied by a unit when $P_-$ has unit value there. In particular $f_j(k_{\{i\}})$ has valuation exactly $h$ by the two fixed-point tests. Here and below valuation in $R$ is truncated at $b$.

The ordinary negative group is free of rank one on $P_-$ for all large $p$ by the fixed rank-one twist comparison. Switching its condition at $i$ gives zero. Indeed the unit finite value rules out any new singularity by reciprocity, and the remaining kernel is zero. Switching also at $j$ gives a free line $S_J^-$ mapped isomorphically by $t_j$ onto $R$. To see surjectivity first relax at $j$ and apply Poitou–Tate with zero dual group. The resulting local image is a graph over the transverse line, isotropic by reciprocity, so the graph map is zero since $2$ is a unit. By (4) we have
$$
                       k_J=p^h\,z,\qquad Rz=S_J^- .                   \tag{5}
$$

In the positive sign the two independent rational rows force every class relaxed at $J$ to be finite there by reciprocity with $P_1,P_2$. Hence $X=S_J^+$ is the kernel of those rows on the ordinary positive group. Since the rational points map isomorphically modulo $m$ onto the two finite coordinates, Kummer and restriction-corestriction identify
$$
                                X\simeq T.                            \tag{6}
$$
Choose the $n\ge g$ distinct primes in $D=\{v_1,\ldots,v_n\}$ so that their finite rows on $X$ generate $X^*$, and simultaneously $f_v(z)$ is a unit at each. This is possible by Section 2. Let $H$ be the positive Selmer group with transverse conditions at $J$ and relaxed conditions at $D$. Poitou–Tate gives
$$
       0\longrightarrow X\longrightarrow H
          \xrightarrow{\,t_D\,} R^n\longrightarrow X^*
          \longrightarrow0 .                                      \tag{7}
$$
The last arrow is surjective by the chosen rows, or equivalently the strict group at $D$ is zero.

In fact $H$ is free of rank $n$. Its length is $nb$ by (7). Its $p$-torsion identifies with the same relaxed group at residual level. For clarity, global injection and the $p$-torsion identification follow from $E(K)[p]=0$. The inverse image of the ordinary Kummer condition is ordinary by the injection on the corresponding Weil–Châtelet torsion, and at the transverse primes the local representation is trivial over the base and the splitting extension so the inverse image of the restriction kernel is the residual kernel. At residual level the strict group is still zero by injection into the strict group at level $m$. Sequence (7) there gives dimension $n$. These two numerical facts imply freeness.

The cokernel in (7) shows that the Smith exponents of $t_D$ are $e_1,\ldots,e_g$ and $n-g$ zeros, in decreasing order. In any basis of $H$ let $A$ be the matrix with columns $k_{J+v_l}$. Each is finite at every other prime of $D$. By (4) and (5),
$$
                         t_D A=p^h U,\qquad U\text{ diagonal invertible}.
$$
Choose invertible $P,Q$ with $Pt_D Q=\operatorname{diag}(p^{e_l})$, extending the list with zeros. Row $l$ of $Q^{-1} A$ is $p^{h-e_l}$ times row $l$ of $PU$ up to an error divisible by $p^{b-e_l}$. After taking out the indicated row factors the error is divisible by $p^{b-h}$, leaving an invertible matrix. This proves (3) for $A$ with no division by a zero divisor asserted to be unique.

Finally choose $w_k$ by Section 2 to read a basis of the dual of $H$. This realizes the same Smith factors in the actual matrix (2). For the smaller sizes take the first rows of the diagonal-times-invertible presentation just obtained, choosing the corresponding probe functionals. Pick columns giving an invertible minor in those rows of the remaining invertible matrix modulo $p$. This proves the smaller-size assertion even when the sum of exponents reaches $b$. Taking $b>nh$ proves the implication to assertion 3 and completes the theorem.

The nonzero determinant needed at infinitely many *different* study primes remains to be shown. In particular an arbitrarily large rank before the full ring class derivatives are taken would not suffice here.
