# R1876 — A single moving conductor and the exact jump in divisibility of actual Heegner points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-moving-conductor-and-the-exact-jump-in-divisibility-of-actual-heegner-points.md)。以下保留全部证明正文。

# A single moving conductor and the exact jump in divisibility of actual Heegner points

Use $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, sufficiently large ordinary $p$, $b\ge1$, $m=p^b$ and $R=\mathbf Z/m$. Fix a pair $J=\{i,j\}$ satisfying the two tests on $P_1,P_2,P_-$ from [the three-prime theorem](../notes/2026-12-11-the-smith-factors-of-actual-three-prime-heegner-matrices-and-the-entire-usual-primary.md). Use further good primes $v$ inert in $K$ with $m\mid a_v$ and $m\mid v+1$, avoiding $J$ and $7\cdot389p$. Write
$$
        Z_v=D_iD_jD_vY[ijv]\ \in E(K[ijv]).
$$
For $0\le s\le b$ let $P_s$ be the relative natural density of
$$
                        Z_v\in p^s E(K[ijv]) .                        \tag{1}
$$
In particular $P_0=1$. At every $s$ keep **exactly the same prime conditions at depth $b$**. The full ring class field appears in (1), without a quotient by a sum of old point groups.

Put $T=\Sha(E/\mathbf Q)[p^\infty]$, $h=v_p(\mu_p)$ for the alternating scalar of [the original first-derivative calculation](../notes/2026-12-07-one-integral-alternating-scalar-for-all-original-first-heegner-derivatives.md), taking $h=\infty$ for zero. We prove that the densities exist and
$$
                  \boxed{\qquad pP_b=P_{b-1}
                                      \iff h<b .\qquad}                \tag{2}
$$
Thus $T$ is finite if and only if equality holds at **some** depth. It then holds at all depths $b>h$, for every admissible pair. The jump on the other side is explicit. If $h\ge b$, let $Y$ be the $R$-span in $H^1(K,E[m])^+$ of the actual descended Kummer classes of all the $Z_v$. Then
$$
                   pP_b-P_{b-1}=\frac{p-1}{|Y|}.                       \tag{3}
$$
In particular if $T$ is infinite this is at least $(p-1)p^{-2b}$ at every depth. For $b=1$ it suffices to have $P_1<p^{-1}+(p-1)p^{-3}$ to prove finiteness, allowing nonzero finite $T$.

There is no precision loss in (2). In the entire range $b>h$, write $T^*=\operatorname{Hom}(T,R)$. For a uniform $L\in T^*$ put $r(L)=h-\log_p|\operatorname{im}L|$. Then
$$
              \boxed{\displaystyle p^s P_s
                       =\mathbf E_L\,p^{\min(s,r(L))}\qquad(0\le s\le b).} \tag{4}
$$
Only one prime moves in this density. The auxiliary finite probes used in the proof are not inputs to (1).

## 1. An exact relation without cancellation of a nonunit

Use the finite and transverse coordinates of the three-prime theorem, choosing each pair dual for the local Tate pairing. Put $X=S_J^+$ and write $S_J^-=Rz$ for a generator in the negative sign. These assertions about $S_J^-$ require only the unit test on $P_-$, so they hold in both cases. The same rational two-row argument identifies $X$ with $T[p^b]$ also in the infinite case. The original alternating scalar formula at $i$ and finite-to-singular comparison at $j$ give
$$
                         k_J=\mu z,\qquad
                         v_p(\mu)=\min(b,h)
$$
in truncated valuation. Indeed transverse localization at $j$ identifies this negative group with $R$, and the determinant of the rational rows and the negative reading at $i$ are units.

Let $x_v=k_{J+v}$ be the Kummer class from (1). Write $f_v,t_v$ for its positive finite and transverse coordinates, and $f_v^-$ for the negative finite coordinate. There are units $u_v,u'_v$ such that for $d_v=u_v f_v^-(z)$,
$$
       t_v(x_v)=\mu u'_v d_v,\qquad
       d_w f_w(x_v)=-d_v f_v(x_w)\quad(v\ne w).                       \tag{5}
$$
For the first use the edge comparison from $J$. For the second pair $k_{J+v+w}$ with $z$ by reciprocity. Both are transverse at $J$, and all terms but $v,w$ vanish. At each remaining prime the negative singular reading is the local comparison unit times the positive finite reading on the support with that prime removed. Take these units for $u_v$. They depend on the local generators and bases but not on the other primes, as is seen by the Frobenius formula in Section 1 of the three-prime theorem. This proves (5) even for $\mu=0$.

Choose finitely many probes $w\in D$ with $f_w|_X$ generating $X^*$ and $d_w$ units, by simultaneous signed row prescription. If $X=0$ the empty list suffices. Exclude these primes from the variable $v$. The map
$$
        x\longmapsto (t_v(x),(f_w(x))_{w\in D})
$$
is injective on the positive group with the conditions for $S_J^+$ relaxed at $v$. Indeed its first kernel is $X$ and the remaining coordinates separate $X$. Let $Y_D$ be the span of $x_w$ for $w\in D$. If $\mu=0$ all $x_v$ are already in $X$ and $Y_D=Y$. To verify the equality without discarding exceptional primes, suppose a linear combination of the row functionals $d_w f_w$ on $X$ is zero. Then the same linear combination of $x_w$ has zero finite reading at every prime $v\notin D\cup J$ with $d_v$ a unit by (5). These readings separate $X$ by simultaneous prescription. We thus have a linear map $X^*\to X$ taking $d_w f_w$ to $x_w$. It is skew by (5) on the generators, including the diagonal by transversality. For every other $v$, applying the given separating rows to $x_v$ and using (5) shows that $x_v$ is the image of $f_v|_X$ under this map multiplied by $d_v$. This proves the claim for all $v$, including $d_v=0$.

## 2. A finite Chebotarev calculation for divisibility in varying fields

The actual condition (1) is equivalent to $p^{b-s}x_v=0$. Indeed restriction of the Kummer class is injective since $E(K[ijv])[p]=0$. In the point group modulo $p^b$ the same absence of $p$-torsion gives exactly the stated equivalence.

Put $c(v)=v_p(d_v)$ with valuation truncated at $b$. Let $r(v)$ be the minimum of $b,h$ and the valuations of the entries $f_v(x_w)$ for $w\in D$. By injectivity of the displayed probe map and (5), the condition (1) becomes simply
$$
                          c(v)+r(v)\ge s .                            \tag{6}
$$
The distribution of $c(v)$ is the truncated valuation of a uniform scalar in $R$. Independently, the row $f_v$ on $Y_D$ is distributed as a uniform member of $Y_D^*$ for all basis-independent questions. This is the simultaneous signed translation and Chebotarev calculation of [the reciprocal matrix law](../notes/2026-12-11-the-exact-law-of-the-reciprocal-heegner-matrix-and-four-primes-suffice.md), now with just one variable prime and the fixed modules $Rz,Y_D$. Thus natural densities exist, even though the fields of definition in (1) vary. Conditional on $r=r(v)$ the probability in (6) is $p^{-\max(0,s-r)}$. Hence
$$
              p^sP_s=\mathbf E p^{\min(s,r)},\qquad
              pP_b-P_{b-1}=(p-1)\Pr(r=b).                             \tag{7}
$$
If $h<b$ the last probability is zero. Otherwise it is exactly the probability of the zero functional on $Y_D=Y$, namely $1/|Y|$. This proves (2) and (3). If $T$ is infinite the two-generator factorization in the three-prime theorem gives $|Y|\le p^{2b}$, as asserted.

Finally suppose $h<b$. By the cited original scalar theorem $T$ is finite and killed by $p^h$. The probe set may be taken to have size $n\ge1$ at least the number of cyclic factors of $T$. Write $e_1,\ldots,e_n$ for the exponents padded by zeros. Since the chosen probes generate $X^*$ on the positive side and have unit negative readings, the Smith computation of Section 3 of the three-prime theorem gives
$$
                      Y_D\simeq\bigoplus_{i=1}^n p^{h-e_i} R.
$$
Consequently $r$ has the distribution of the minimum of $h$ and $h-e_i+v_p(t_i)$ for independent uniform $t_i\in R$. This is exactly $r(L)$ of (4). The computation uses $b>h$ only and proves (4).

At a fixed pair $J$ the equality in (2) is a single comparison of two divisibility frequencies. Equivalently at the top step among those points divisible by $p^{b-1}$ the conditional probability of one further division must be exactly $1/p$. This is a test for the entire usual group after allowing the depth to vary. Infinitely many different study primes satisfying that test have yet to be obtained.
