# R1554 — Actual finite-layer Heegner points and the usual primary groups of two fixed curves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md)。以下保留全部证明正文。

# A finite-layer Heegner point test for the usual primary group of each of two fixed rank-two curves

Take either $E:y^2=x^3+225$ or $E:y^2+y=x^3+x^2-2x$ (Cremona 389a1). For each curve there are thirteen imaginary quadratic fields $F_i$ fixed independently of $p$, and a positive-density Chebotarev set of ordinary primes common to both constructions, on which the following holds outside finitely many primes. Write $F_{i,n}$ for the degree-$p^n$ layer of the anticyclotomic $\mathbf Z_p$-extension of $F_i$, and let $Z_{i,n}\in E(F_{i,n})\otimes\mathbf Z_p$ be the explicit trace of the ordinary stabilized modular Heegner point defined below. Choose a topological generator $\gamma_i$ of each tower and put $D_{i,n}=\sum_{a=0}^{p^n-1} a\gamma_i^a$ at level $n$. Then
$$
 \#\Sha(E/\mathbf Q)[p^\infty]<\infty
 \quad\Longleftrightarrow\quad
 \exists i,\ n\ge1:\quad D_{i,n}Z_{i,n}\notin
                 p^n(E(F_{i,n})\otimes\mathbf Z_p).                    \tag{1}
$$
When the left side holds one $i$ works for every sufficiently large $n$. The test allows arbitrary finite valuation; it need not succeed at the first layer. Its nonvanishing for infinitely many different $p$ remains to be proved.

## Curves, twists and primes

The rank of the first curve and independent points $P=(-6,3),Q=(6,21)$ are established in the project. For the second curve use any independent rational pair $P,Q$. Its algebraic rank is two, its conductor is 389, its reduction at 389 is multiplicative, and its global sign is positive. In particular its $j$-invariant is nonintegral at 389, so it has no CM. See [Cremona's tables, row 389 A1](https://wstein.org/edu/Fall2003/252/references/cremona-algs/Cremona-Algorithms_for_modular_elliptic_curves.pdf#page=153).

For each curve apply the Bump–Friedberg–Hoffstein simple-zero twist theorem with prescribed splitting at 2 and at every prime dividing the conductor. Avoid earlier fields by imposing splitting at their ramified primes. This gives thirteen distinct negative fundamental discriminants, odd and different from $-3,-4$ (one can prescribe splitting at 3), and fields $F_i$ with a rank-one twist of finite Sha by Gross–Zagier and Kolyvagin. Choose anti-invariant nontorsion $S_i\in E(F_i)$. The rational base curve has positive sign in both cases. [Bump–Friedberg–Hoffstein, introductory theorem (i)](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf#page=3).

With the ordinary anticyclotomic heights and these choices, the matrix
$$
        v_i=(h_i(P,S_i),h_i(Q,S_i))\qquad(1\le i\le13)                \tag{2}
$$
has rank two. Here is the applicability of [the thirteen-twist proof](../notes/2026-12-09-thirteen-fixed-rank-one-twists-detect-the-strict-mordell-weil-line-by-anticyclotomic-heights.md) to the second curve. The common group is the fiber product over $E$ of the two algebraic $\mathbf G_m$-extensions associated to $P,Q$. A proper connected subgroup cannot surject onto $E$, since an annihilating torus character followed by isogeny pullback would make an integral combination of $P,Q$ torsion. The thirteen anti-invariant points belong to distinct characters, hence are independent. The compact algebraic lifts in the cited proof are obtained by clearing two ideal classes, then subtracting conjugates. Waldschmidt's dimension bound on their logarithms is $39/19>2$, so the span fills this three-dimensional Lie algebra. At a prime split in all $F_i$ the two coordinates on its torus restrict from the two ordinary local height functionals. At the two marked places of each $F_i$ both the character and the point change sign, so the two heights are one common nonzero row scalar times those functionals on the $i$th logarithm. This gives (2) and uses no endomorphism beyond integer multiplication. Rescaling $S_i$ by the positive multiples in this construction preserves the result. Thus at least one $v_i$ is not proportional to $(\log_E P,\log_E Q)$.

Take the primes split completely in the compositum of the $F_i$ for the two curves, the CM field $\mathbf Q(\sqrt{-3})$, and the full 12-torsion fields of both curves. The finite Galois extension gives positive natural density. Remove finitely many primes including those dividing the auxiliary class numbers, the bad primes and any fixed modular parametrization factors. The congruence $a_p\equiv2\bmod12$ and the Hasse bound ensure ordinarity and $a_p\not\equiv\pm1\bmod p$ for all sufficiently large $p$. For 389a1, the residual images are surjective for all sufficiently large $p$ by Serre's open image theorem. For the CM curve the two $p$-torsion lines over the CM field are distinguished by ordinary inertia at a split prime (characters $1$ and the mod-$p$ cyclotomic character); conjugation interchanges them. This gives absolutely irreducible $E[p]$ over $\mathbf Q$. At the split places over $p$, $E(\mathbf Q_p)[p]=0$ by nonanomalous reduction and injectivity of the formal logarithm on the kernel of reduction. Consequently $E(F_i)[p]=0$, and $E(F_{i,n})[p]=0$ as a nonzero invariant space over the top field would have a nonzero fixed vector under the finite $p$-group over $F_i$.

## The actual ordinary class

Fix one $F=F_i$ and drop $i$ from the notation. Let $H_j$ be the ring class field of $F$ of conductor $p^j$. Since $p$ splits, $p\nmid h_F$, and $\mathcal O_F^\times=\{\pm1\}$, the $p$-primary quotient of $\operatorname{Gal}(H_{n+1}/F)$ is cyclic of order $p^n$. Its fixed prime-to-$p$ part gives $F_n$. For a fixed modular parametrization from $X_0(N)$ sending the infinite cusp to the identity, select a compatible path of CM points and let $P_j\in E(H_j)$ be its image. With $\alpha$ the ordinary root of $X^2-a_pX+p$, take
$$
 Z_n=\operatorname{Tr}_{H_{n+1}/F_n}
       \left(\alpha^{-n-1}(P_{n+1}-\alpha^{-1} P_n)\right).           \tag{3}
$$
The degree-$p$ trace from $H_{j+1}$ to $H_j$ sends $P_{j+1}$ to $a_p P_j-P_{j-1}$ for $j\ge1$. Using $p/\alpha=a_p-\alpha$ yields norm compatibility in (3). These points define an integral compact ordinary Iwasawa Selmer class $\kappa$. They give the Heegner line in the main conjecture, with the explicit comparison of constructions and its unit in [Castella–Grossi–Lee–Skinner, Remark 4.1.3, (4.3)–(4.4)](https://web.math.ucsb.edu/~castella/Eisenstein.pdf#page=28).

Let $\Lambda=\mathbf Z_p[[\gamma]]$, $t=\gamma-1$, $\mathcal S$ be the compact ordinary Selmer module, and $X$ the Pontryagin dual of the ordinary discrete Selmer group at infinity. The published [Burungale–Castella–Skinner, IMRN 2025, Theorem 1.2.2(a) and Remark 1.2.3](https://web.math.ucsb.edu/~castella/BCS-print.pdf#page=3) gives rank one for $\mathcal S,X$ and
$$
    \operatorname{char}(X_{\rm tors})
       =\operatorname{char}(\mathcal S/\Lambda\kappa)^2
                  \quad\text{in }\Lambda[1/p].                       \tag{4}
$$
All hypotheses, including the odd discriminant, splitting of $Np$, good ordinarity and rational residual irreducibility, were checked above. This is the rational equality in part (a), which includes the residually dihedral case. For 389a1 alone one may also apply [Sweeting, Theorem E, Corollary 7.3.2](https://bpb-us-e1.wpmucdn.com/sites.mit.edu/dist/7/2334/files/2026/06/kolyvagin-conj.pdf#page=4): its weight-two form is non-CM, the coefficient field is rational, $N^-=1$, $p\nmid2N\operatorname{disc}F$, $p>5$ splits, the residual representation is absolutely irreducible and its image contains a nonidentity scalar. The inert-$p$ requirement of Condition $\diamondsuit$ is vacuous. Equation (4) concerns the ordinary Selmer group over the auxiliary field and its anticyclotomic extension.

## The exact order for a field with a nonzero height row

Localize at the height-one prime $(t)$ and write
$$
 X_{(t)}\simeq \Lambda_{(t)}\oplus
          \bigoplus_{j\ge1}(\Lambda_{(t)}/t^j)^{e_j},\qquad
 k_i=\operatorname{length}_{\Lambda_{(t)}}(\mathcal S_{(t)}/\Lambda_{(t)}\kappa).
$$
The module $\mathcal S_{(t)}$ is free of rank one: it is contained in global Iwasawa cohomology, which has no $t$-torsion by $H^0(F,T_pE)=0$. Write $s=\dim_{\mathbf Q_p} V_p\Sha(E/\mathbf Q)$. Restriction followed by rational quadratic-character decomposition gives dimensions $2+s$ and $1$ in the two eigenspaces of the rational usual Selmer group over $F$. For the negative part we use the finite Sha of the rank-one twist.

Apply [Howard, Theorem 4.2, Corollary 4.3 and Remark 1.12](https://arxiv.org/pdf/1202.6343#page=16). The places of bad reduction split in $F$ and hence are finitely decomposed in its anticyclotomic tower, as Howard observes following Corollary 4.3. Both $p$-adic places ramify. The first height is the ordinary anticyclotomic height on Mordell–Weil points, up to a nonzero change of coordinate as in the thirteen-twist comparison. Each derived height $h^{(j)}$ has radical the next filtration step and quotient dimension $e_j$. Conjugation acts on its value by $(-1)^j$, since the target is $(t^j/t^{j+1})\otimes\mathbf Q_p$. For even $j$ the induced pairing is alternating.

If $v_i\ne0$, the first pairing on the full Selmer group consequently has rank exactly two: its diagonal sign blocks vanish and the negative space is one-dimensional. Its radical lies entirely in the positive space and has dimension $1+s$. All odd heights of index $j\ge3$ on the subsequent filtration vanish by conjugation. Thus $e_1=2$, $\sum_{d\ge1}e_{2d}=s$, and every $e_{2d}$ is even. Equation (4) now gives
$$
     k_i=1+\sum_{d\ge1}d\,e_{2d}\ \ge 1+s,\qquad
                       k_i=1\ \Longleftrightarrow\ s=0.               \tag{5}
$$
In particular $s$ is even. For **every** one of the thirteen fields, including ones with zero row, control gives $\sum_{j\ge1} e_j=2+s$, and (4) gives $2k_i=\sum_{j\ge1}j e_j$. Hence $k_i\ge1$ always and $k_i\ge2$ for every $i$ if $s>0$. These conclusions use first-height rank on the full group without assuming finite Sha over the base.

## Integral descent and finite order in the Mordell–Weil quotient

In global Iwasawa cohomology $\mathcal H=H^1_{\rm Iw}(F,T_pE)$ unramified outside the fixed finite set of bad primes and $p$, specialization gives an injection $\mathcal H/t\mathcal H\hookrightarrow H^1(F,T_pE)$. The latter is $p$-torsion free since $E(F)[p]=0$. Since $k_i\ge1$, the specialization of $\kappa$ vanishes rationally and hence integrally. There is a unique integral $W\in\mathcal H$ with $\kappa=tW$.

At $(t)$ the inclusion $\mathcal S\subset\mathcal H$ is $t$-saturated. Indeed, above $p$ the ordinary condition is the kernel of restriction to the unramified quotient $T^-$ in full local Iwasawa cohomology (rationally the unramified classes of $T^-$ at the base vanish). The target has no $t$-torsion since $H^0(F_v,T^-)=0$: its unit Frobenius eigenvalue $\alpha$ is different from one. Equivalently, if the condition is imposed on inertia, the possible unramified target near $(t)$ vanishes because the tower is totally ramified and $\alpha-1$ is a unit. For $v\nmid p$ in the allowed ramification set, $H^0(F_v,V_pE)=H^2(F_v,V_pE)=0$ by finiteness of local torsion and duality, and the local Euler characteristic gives $H^1(F_v,V_pE)=0$. Specialization followed by Nakayama at $(t)$ therefore kills the entire local degree-one Iwasawa group there. Outside this set the global group already imposes unramifiedness. It follows that $W_0=0$ exactly when $k_i\ge2$, since global specialization is injective modulo $t$ also after localization. If $W_0\ne0$, its rational class belongs to the line of universal Selmer norms: after multiplying $W$ by an element of $\Lambda$ with nonzero augmentation it lies in $\mathcal S$. In the finite-Sha case, for a nonzero row this line is precisely the radical of the first height, spanned by $h_i(Q,S_i)P-h_i(P,S_i)Q$ in $E(\mathbf Q)\otimes\mathbf Q_p$. For a row satisfying the stronger nonproportionality following (2) it has nonzero elliptic logarithm.

Write $N_n=\sum_{a=0}^{p^n-1}\gamma^a$. The identity $tD_n=p^n-N_n$ and norm compatibility of $W$ imply, with the Galois action matching multiplication by $\gamma$ on the inverse limit,
$$
        -D_n\,\kappa_n\equiv\operatorname{res}_{F_n/F} W_0
                    \pmod {p^n H^1(F_n,T_pE)}.                       \tag{6}
$$
The other convention for the Iwasawa action uses the inverse generator throughout and gives the same orders. The restriction on $H^1(F,E[p^n])$ is injective because $E(F_n)[p]=0$. Finite-level Kummer injects $E(F_n)/p^n E(F_n)$ into $H^1(F_n,E[p^n])$. Consequently, if $W_0=0$, all the tested points are divisible at their indicated levels. If $W_0\ne0$ let $d_i$ be its $p$-divisibility in the finitely generated torsion-free $H^1(G_{F,\Sigma},T_pE)$. Reduction into $H^1(F,E[p^n])$ has kernel exactly $p^n$ in this group (use the coefficient exact sequence and inflation). It follows from (6) that the class of $D_n Z_n$ in the actual Mordell–Weil quotient has order
$$
                          p^{\max(0,n-d_i)}.                           \tag{7}
$$
Equations (2), (5), (6) and (7) prove (1), since a cofinitely generated primary group with zero Tate module is finite. This construction replaces a scalar test by divisibility of actual points over finitely many specified towers for either fixed curve. The Chebotarev condition ensures the hypotheses of the test; it supplies no lower bound on the set of study primes for which one of the points in (1) survives.


## 补证：Integer differences of actual unstabilized points and rational Mordell-Weil traces

完整补证原稿见 [来源笔记](../notes/2026-12-09-integral-differences-of-unstabilized-heegner-points-and-traces-in-the-original-rational-mordell-weil-group.md)。以下保留全部证明正文。

# Integral differences of unstabilized Heegner points and traces in the original rational Mordell–Weil group

Use the curves, the thirteen fixed fields for each curve, the common positive-density set of good ordinary primes, and the notation of [the finite-layer Heegner point theorem](../notes/2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). In that theorem the ordinary root occurs in the point being tested. Here both the points being tested and their first primitives are genuine algebraic points. Their trace residues can be read in $E(\mathbf Q)/p^n$, a group of rank two over $\mathbf Z/p^n$ for these primes.

Fix one of the thirteen fields $F$, write $\Gamma_n=\langle\gamma\rangle=\operatorname{Gal}(F_n/F)$, $t=\gamma-1$, $N_n=\sum_{a=0}^{p^n-1}\gamma^a$, and let $M_n=E(F_n)/E(F_n)_{\rm tors}$. With the same path of modular CM points in ring class fields as before, set
$$
               Y_n=\operatorname{Tr}_{H_{n+1}/F_n}P_{n+1}\in E(F_n).
$$
For every $n\ge1$ there exists $Q_n\in E(F_n)$ such that $Y_n=tQ_n$ in $M_n$. Given any such choice, the image of the actual rational-field trace $\operatorname{Tr}_{F_n/F}Q_n$ modulo $p^n E(F)$ lies in the copy of $E(\mathbf Q)/p^n$. Its exact order is
$$
                 p^{\max(0,n-d_F)}                                      \tag{1}
$$
when the base derivative $W_0$ of the cited theorem is nonzero and has $p$-divisibility $d_F$. It is zero at every level when $W_0=0$. Thus usual primary finiteness is equivalent to one nonzero trace residue among the thirteen towers and their finite levels, for either fixed rank-two curve.

## Exact divisibility in the cohomology lattice

Write $\kappa$ for the integral system of stabilized Heegner points in Iwasawa cohomology, and $k=k_F$ for its augmentation valuation in the rational localized ordinary Selmer module. We will use
$$
              \kappa=t^k U\quad\text{in }H^1_{\rm Iw}(F,T_pE)
                                                                        \tag{2}
$$
with $U$ integral. Indeed the global cohomology is $t$-torsion free, and its specialization modulo $t$ injects into $H^1(F,T_pE)$, which is $p$-torsion free. Vanishing in the specialization localized at $(t)$ therefore implies integral vanishing. Repetition proves (2) without multiplying the original points or $\kappa$ by a denominator. The local saturation at $(t)$ proved in the finite-layer theorem ensures that this is the same $k$ in the ambient global module. In particular $W=\kappa/t$ is unambiguously integral. The finite-level components here use corestriction.

For every finite number field $L$, the inverse limit of the Kummer exact sequences gives
$$
 0\longrightarrow E(L)\otimes\mathbf Z_p\longrightarrow H^1(L,T_pE)
   \longrightarrow T_p H^1(L,E)\longrightarrow0 .
$$
The right hand side is torsion free. In fact an element killed by $p$ has each component equal to $p$ times a component already killed by $p$. At level $F_n$ the image $\overline U_n$ of (2) in this right hand side satisfies $t^k\overline U_n=0$, as $\kappa_n$ comes from a point. The finite group algebra of $\Gamma_n$ in characteristic zero is semisimple and $\gamma$ has finite order. Its generalized $1$-eigenspace equals its ordinary $1$-eigenspace on every cyclic subrepresentation. Thus $t\overline U_n=0$ integrally. We have proved that $tU$ is a norm-compatible system of genuine $p$-adically completed Mordell–Weil points. In particular, if $k\ge2$, $\kappa$ belongs to $t^{k-1}$ times the inverse limit of those point groups.

If $k=1$ the previous theorem forces $s=\dim V_p\Sha(E/\mathbf Q)=0$, since $2k\ge2+s$. Also the negative twist has finite Sha, hence $V_p\Sha(E/F)=0$. The base $W_0$ belongs rationally to the usual Selmer group by local saturation and specialization, so its image in $T_p H^1(F,E)$ vanishes. At every $n$, $t\overline W_n=0$ as above, whence
$$
 p^n\overline W_n=N_n\overline W_n
                  =\operatorname{res}_{F_n/F}\overline W_0=0.
$$
Thus $W_n$ itself is geometric at each level. This argument uses no assertion about $\Sha(E/F_n)$ being finite. We conclude in both cases that $\kappa$ is an integral first difference of a system of completed Mordell–Weil points.

## Returning to the ordinary integer lattice

The stabilized formula in the finite-layer theorem is
$$
       \alpha^{n+1} Z_n=Y_n-\alpha^{-1}Y_{n-1}\quad(n\ge1),          \tag{3}
$$
where the second point is restricted from $F_{n-1}$. Indeed the common prime-to-$p$ part of each of the ring class groups maps isomorphically to that at the preceding level. At the bottom the trace of the conductor-one Heegner point is torsion: by the explicit specialization (4.3) of Castella–Grossi–Lee–Skinner, its Kummer class times $(1-\alpha^{-1})^2$ is a nonzero scalar multiple of $\kappa_0=0$. The conductor-$p$ trace $Y_0$ is then torsion by the same norm relation (equivalently by (3) at the bottom with the full class-group trace of the conductor-one point). All the $Y_n$ have torsion trace to $F$ by (3) and norm compatibility.

We have proved $Z_n\in t(M_n\otimes\mathbf Z_p)$, so induction in (3) gives the same inclusion for $Y_n$. For each prime $l\ne p$, the norm-zero submodule of $M_n\otimes\mathbf Z_l$ is a direct summand, and $t$ is invertible there. For instance $tD_n=p^n-N_n$ and $p^n$ is a unit. Thus $Y_n\in t(M_n\otimes\mathbf Z_l)$ for every $l$. The finitely generated abelian quotient $M_n/tM_n$ detects zero in its completions at all primes. This proves $Y_n\in tM_n$ in the original integer lattice. In precisely the same way, whenever $k\ge2$, we have the stronger integral assertion
$$
                            Y_n\in t^{k-1}M_n.                         \tag{4}
$$
This uses (2) and the geometric system $tU$ before applying (3).

Choose any actual $Q_n$ representing a first primitive in this lattice. The ambiguity of $Q_n$ in $M_n$ is an invariant. Invariants of $M_n$ agree with the image of $E(F)$ modulo torsion after tensoring with $\mathbf Z_p$: the $H^1$ of the finite prime-to-$p$ torsion subgroup under the $p$-group $\Gamma_n$ vanishes, and $E(F_n)[p]=0$. Consequently the trace of the ambiguity belongs to $p^n E(F)$ modulo prime-to-$p$ torsion, and its image modulo $p^n$ is zero. We have, in the indicated finite Kummer quotient,
$$
        D_nY_n=(p^n-N_n)Q_n\equiv-\operatorname{Tr}_{F_n/F}Q_n.
$$

For a restricted point $A$ from level $n-1$, grouping the $p$ lifts of each exponent gives $D_n A\equiv pD_{n-1}A\bmod p^n$. The extra coefficient is $p^n(p-1)/2$ since $p$ is odd. Put $D_0=0$. The identity $-D_n Z_n=\operatorname{res} W_0\bmod p^n$ proved in the finite-layer theorem and (3) therefore give the exact scalar in the base $H^1(F,E[p^n])$:
$$
 \kappa_{\rm Kum}(\operatorname{Tr}_{F_n/F}Q_n)
      =c_n W_0 \pmod {p^n},\qquad
 c_n=\alpha^{n+1}\sum_{j=0}^{n-1}(p/\alpha^2)^j\in\mathbf Z_p^\times. \tag{5}
$$
Indeed $c_1=\alpha^2$ and $c_n=\alpha^{n+1}+p\alpha^{-1}c_{n-1}$. Restriction on the base cohomology with coefficients in $E[p^n]$ is injective. This proves independence of choices and (1).

If $W_0\ne0$ then $k=1$, $s=0$, and the control formula gives $\sum e_j=\sum j e_j=2$, hence $e_1=2$. Thus the first height pairs the negative twist with a nonzero row on rational points. Its radical, containing $W_0$, lies in the positive eigenspace. This proves that (5) belongs to the positive part even integrally, since $E(F)[p]=0$. The positive part of $E(F)/p^n$ is the actual copy from $E(\mathbf Q)/p^n$ by restriction and trace, since $p$ is odd. This establishes the rank-two target asserted above.

## Bounds permitting a variable auxiliary field

Let $F$ now be any imaginary quadratic field of odd discriminant other than $-3$, with all primes dividing $Np$ split and $p\nmid h_F$. Retain the original fixed curve and study prime. Let $u=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E^F/\mathbf Q)$, where $E^F$ denotes the quadratic twist. On this tower ordinary control and Burungale–Castella–Skinner give $2k=\sum j e_j\ge 1+s+u$. This bound does not require finiteness of the twist's primary group. For $1\le j<p$ put $B_{n,j}=\sum_{a=0}^{p^n-1}\binom aj\gamma^a$ and $B_{n,0}=N_n$. Modulo $p^n$ the binomial finite-difference identity is $t B_{n,j}=-\gamma B_{n,j-1}$; the boundary coefficient $\binom{p^n}{j}$ is a multiple of $p^n$. Hence $t^{j+1}B_{n,j}=0$ modulo $p^n$. If an ordinary point $B_{n,j} Z_n$ survives modulo $p^n$, (2) implies
$$
                            s\le 2j-1-u.                              \tag{6}
$$
In particular, a first-derivative witness from **any** such field forces finiteness since $s$ is even by the thirteen-field theorem. For any of the original fields whose height row is nonzero, the stronger bound $k\ge 1+s$ instead gives $s\le j-1$, so a second-derivative witness there also suffices. These flexible one-sided tests allow the auxiliary field to depend on $p$. The converse in (1) of the finite-layer theorem still uses a fixed finite collection. No assertion here supplies witnesses at infinitely many primes.


## 补证：Common supersingular reductions and the full span of fixed Heegner windows

完整补证原稿见 [来源笔记](../notes/2026-12-09-simultaneous-supersingular-reduction-of-the-thirteen-heegner-traces-and-their-finite-translates.md)。以下保留全部证明正文。

# One supersingular reduction for all thirteen derived Heegner traces and the span of their finite translates

Fix either $E:y^2=x^3+225$ or $E:y^2+y=x^3+x^2-2x$, with conductor $N$, and an independent rational pair $P,Q$. Use the thirteen fixed imaginary quadratic fields $F_i$, the ordinary study primes $p$, and the points $Y_{i,m}\in E(F_{i,m})$ of [the finite-layer theorem](../notes/2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). Here $F_{i,m}$ is the degree-$p^m$ anticyclotomic layer. The point $Y_{i,m}$ is the full trace of the original conductor-$p^{m+1}$ Heegner point to this layer, using a fixed modular parametrization $\phi:X_0(N)\to E$ sending the cusp at infinity to the origin. The fields are chosen successively with their ramified primes split in every subsequently chosen field. Their odd discriminants are pairwise coprime and prime to $N$. Study primes split in these fields. We allow exclusion of finitely many further study primes, independent of the depths below.

For every $b\ge1$ there is a positive-density set of rational primes $\ell$ inert in all thirteen fields with
$$
 E(\mathbf Q)/p^b \ \xrightarrow{\ \mathrm{red}_\ell\ }\ 
 E(\mathbf F_\ell)/p^b \ \xrightarrow{\ \sim\ }\
 E(\mathbf F_{\ell^2})/p^b \ \simeq\ (\mathbf Z/p^b)^2.             \tag{1}
$$
Both arrows in (1) are isomorphisms. Fix any one of these primes and places above it in the ring class towers. With $D_{i,b}=\sum_{a=0}^{p^b-1}a\gamma_i^a$, the exact test for finite usual $p$-primary group on the two curves becomes
$$
 \exists\, i,b:\quad
  \sum_{a=0}^{p^b-1} a\,\mathrm{red}_\ell(\gamma_i^aY_{i,b})
                    \ne0\quad\text{in } E(\mathbf F_{\ell^2})/p^b.    \tag{2}
$$
At a given $b$, **every** prime supplied by (1) gives the same decision for every $i$, and each summand has the original modular CM marking.

There is also a surjectivity theorem with a different depth quantifier. For each $F_i$ one can choose a single topological generator $\gamma_i$, independently of $\ell$ and $b$. Fix any finite nonempty set $\mathcal S$ of primes from (1), any finite nonempty set of distinct integers $a$ and any lower bound $m_0$. As $m>m_0$ and the Galois conjugate $Y$ of $Y_{i,m}$ vary, the differences of the resulting arrays
$$
             \big(\mathrm{red}_\ell(\gamma_i^aY)\big)_
                         {(\ell,a)\in\mathcal S\times\mathcal A}
$$
span the **whole** product of the groups $E(\mathbf F_{\ell^2})/p^b$. In particular, for any fixed Laurent polynomial $B(X)$ with a coefficient prime to $p$, the values of $B(\gamma_i)Y$ have differences generating the full group at (1), including both independent rational point directions. This applies to $B=D_{i,h}$ for any fixed $h$. The full trace over the intervening $p$-layers needed for (2) is given at the end.

## The common primes

For $p$ large the actions on $E[p^\infty]$ contain every scalar in $\mathbf Z_p^\times$. For the non-CM curve this follows from the open image theorem. For the CM curve the action over its CM field is open in the adelic Cartan, and complex conjugation exchanges the two factors of the split Cartan at the study prime. In both cases $E[p]$ is absolutely irreducible over $G_{\mathbf Q}$, with endomorphism field $\mathbf F_p$, and the central element $-I$ acts on $E[p]$ by minus one. Omit the primes dividing the saturation index of $P,Q$ or the order of the rational torsion.

Let $K_b=\mathbf Q(E[p^{b+1}])$. In the field obtained by adjoining $p^b$-division points of $P,Q$ to $K_b$, the translation subgroup over $K_b$ is all of $E[p^b]^2$. Indeed its image modulo $p$ is a $G_{\mathbf Q}$-submodule of $E[p]^2$. If proper, semisimplicity of this direct sum and the scalar endomorphism field give a nonzero scalar combination of the two Kummer classes vanishing over $K_b$. Restriction on $H^1(\mathbf Q,E[p])$ to $K_b$ is injective by inflation–restriction and the central $-I$ in $\mathrm{Gal}(K_b/\mathbf Q)$. The asserted relation contradicts Kummer injectivity for $P,Q$ modulo $p$. Nakayama on the finite translation lattice now gives the assertion modulo $p^b$.

The whole joint Kummer field is unramified outside $Np$ at finite primes. Over a local ring of good reduction away from $p$, the inverse image of a section under $[p^b]$ is finite étale. Every nontrivial quadratic subfield of the compositum of the $F_i$ is ramified at a private prime of some $F_i$, away from $Np$. Consequently this compositum and the joint Kummer field are disjoint. Lift $(1+p^b)I$ on $E[p^{b+1}]$ and prescribe its displacements on chosen $p^b$-division points of $P,Q$ to form a basis of $E[p^b]$. It acts trivially on $E[p^b]$ itself. Independently prescribe nontrivial Frobenius on all the $F_i$. Chebotarev supplies the asserted positive density, after excluding finitely many primes of bad reduction for the fixed maps and curves.

For such $\ell$, the Frobenius minus identity on $T_pE$ is $p^b$ times an invertible matrix. The square of Frobenius minus identity has the same property since $p>2$. Thus $E(\mathbf F_{\ell^2})[p^\infty]=E(\mathbf F_\ell)[p^\infty]=E[p^b]$. The two Frobenius displacements compute the finite-field Kummer images of the reductions of $P,Q$, proving (1). For any fixed $F_i$ the inert ideal $(\ell)$ is generated by a rational integer prime to every $p$-power conductor, so its Artin symbol over $F_i$ is trivial in all ring class layers. The Heegner points reduce to supersingular points over $\mathbf F_{\ell^2}$. The raw trace test (2) now follows from [the integral difference theorem](../notes/2026-12-09-integral-differences-of-unstabilized-heegner-points-and-traces-in-the-original-rational-mordell-weil-group.md), in particular its inclusion of $D_{i,b}Y_{i,b}\bmod p^b$ in the rational group.

## The full tame trace and independent finite translates

Fix one of the fields and call it $F$. Put $G=\mathrm{Gal}(F[p^\infty]/F)$, where the union is over the ring class fields of conductor $p^j$. Let $\Delta=G_{\mathrm{tors}}$. Excluding the fixed divisors of $h_F$, the tower of quotient $G/\Delta\simeq\mathbf Z_p$ has the indexing used above. At each level $p^{m+1}$ the reduction of $\Delta$ acts as the full kernel of descent to $F_m$. Put $M=\operatorname{rad}(|d_F|)$. Let $\Delta_1$ be generated by the Frobenius elements of the ramified primes of $F$ away from $p$. This is the geometric part of $\Delta$ in Cornut's construction. It is essential to take its trace before using simultaneous reduction.

Let $\beta_d:X_0(NM)\to X_0(N)$ be the degeneracy maps for $d\mid M$. The fixed morphism $\phi'=\sum_{d\mid M}\phi\circ\beta_d$ computes the **unweighted full** $\Delta_1$-sum on the corresponding CM lifts. It is nonconstant. Indeed Cornut's Lemma 4.3 gives a finite kernel for the sum of pullbacks of these degeneracy maps on the product of Jacobians, and the diagonal of $\phi^*$ is nonzero. Choose representatives $\mathcal R$ of $\Delta/\Delta_1$. Summing the conjugates of $\phi'(H'(A))$ over $\mathcal R$ is exactly the $\Delta$-trace of $\phi(H(A))$. Here $A$ ranges through cyclic $p$-power subgroups of a fixed complex elliptic curve with CM by $\mathcal O_F$ and the same chosen $N$-orientation. At fixed ring conductor the resulting Heegner pairs of this orientation are ring class conjugates. For high conductors these sums are therefore conjugates of the actual $Y_m$. These identifications and the integral (unnormalized) degeneracy sum follow from [Cornut, §§4.1–4.2, Lemmas 4.2, 4.3 and 4.5](https://webusers.imj-prg.fr/~christophe.cornut/papers/mcinv.pdf).

Let $H$ be the Artin image in $G$ of ideles with trivial $p$-component. The principal-unit factors away from $p$, indeed all maximal compact units there, act trivially in this ring class tower. It follows that $H$ is countable, the image of the group of prime-to-$p$ fractional ideals. Cornut's Lemma 4.5 gives $H\cap\Delta=\Delta_1$. Choose a lift $\gamma$ of a topological generator in $G/\Delta$ such that $\gamma^e\notin H\Delta$ for every nonzero integer $e$. The excluded set is countable since multiplication by a nonzero integer is injective on $\mathbf Z_p$ and $\Delta$ is finite. Thus the finite set of all $\gamma^a\rho$, with $a\in\mathcal A$ and $\rho\in\mathcal R$, consists of representatives of distinct cosets modulo $H$. Cornut's Theorem 3.1 gives simultaneous surjectivity to *all* tuples of supersingular points of $X_0(NM)$ at these entries and the chosen finite set of inert primes. One can insist that the ring conductor exceeds any fixed bound. Indeed there are only finitely many oriented points at bounded conductor. Add one further inert prime to Cornut's product, chosen so large that its supersingular locus has more elements than this finite set of points, and impose a value there outside their reductions. This adjustment leaves all the other entries unrestricted.

For each $\ell$ the differences of $\phi'$ on supersingular points of $X_0(NM)(\mathbf F_{\ell^2})$ span $E(\mathbf F_{\ell^2})/p$. This is Cornut's Proposition 4.4, with coefficient prime equal to $p$, trivial tame character and $p\nmid\varphi(NM)\#\pi_0(\ker(\phi_*))$. The latter excludes only fixed primes. Its geometric input is [Ihara's main theorem, in particular MT2](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_07.pdf#page=178). Taking two of the simultaneous tuples that differ just at $(\ell,a,\rho=1)$ shows that the span of the actual traced arrays contains every such difference on this single coordinate. Taking all coordinates gives surjectivity modulo $p$, and Nakayama gives the stated span modulo $p^b$. Evaluation by any coefficient vector with a unit entry surjects onto the single-coordinate group at every $\ell$.

## The additional trace in the finite-Sha test

At $m\ge h\ge1$ one has in the group ring modulo $p^h$
$$
 D_m\equiv D_h\sum_{c=0}^{p^{m-h}-1}\gamma^{cp^h}.
$$
The second factor is the actual trace from $F_m$ to $F_h$. Writing $A_0=1$, $A_1=a_p(E)$ and $A_{j+1}=a_p(E)A_j-pA_{j-1}$, the Heegner trace relation gives for $m>h$
$$
 \operatorname{Tr}_{F_m/F_h}Y_m
       = A_{m-h}Y_h-A_{m-h-1}Y_{h-1}.
$$
Here the chosen points form the compatible conductor sequence in the integral difference theorem. Thus a fixed polynomial $D_h$ applied at arbitrary higher conductors has full reduction span without giving that span after this additional trace. The latter is exactly the operation occurring in (2). An upper bound on its cancellation at varying study primes would advance the original finiteness problem.

## 补证：Saturation of one cyclic Heegner orbit and simultaneous prime exchange

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-saturation-of-the-cyclic-heegner-orbit-and-simultaneous-exchange-at-auxiliary-primes.md)。以下保留全部证明正文。

# The saturation of the cyclic Heegner orbit and simultaneous exchange at auxiliary primes

Fix one of $E:y^2=x^3+225$ and $E:y^2+y=x^3+x^2-2x$, of conductor $N$. These curves have rational and analytic rank two and root number $+1$. Fix one imaginary quadratic field $F$ from [the fixed-field construction](../notes/2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). It has odd discriminant prime to $N$, units $\{\pm1\}$, all primes dividing $N$ split, and the quadratic twist $E^F$ has analytic rank one. In particular $E(F)^-$ has rank one and its usual primary Selmer corank is one at every odd prime by Gross–Zagier and Kolyvagin. Both the curve and the field below stay fixed while the two kinds of primes vary.

For every rational prime $q$ inert in $F$ and prime to $N$ define one positive integer $L_q$ from actual points on $E$. We prove that, outside a fixed finite set of the ordinary primes $p$ split in $F$, the prime divisors of the $L_q$ are precisely the study primes with finite usual primary group. For the first curve one can restrict $q$ to primes also inert in its CM field. In addition, any finite collection of already occurring study primes recurs simultaneously with arbitrarily prescribed lower bounds for the exponents of these same integers, on a positive-density set of auxiliary primes.

## The integral orbit

Use the modular parametrization $X_0(N)\to E$ normalized at infinity, and the corresponding Heegner points $P[1]$ and $P[q]$ in the ring class fields $H=F[1]$ and $H_q=F[q]$. The extension $H_q/H$ is cyclic of order $m=q+1$; choose its generator $\sigma$. For $\delta\in\operatorname{Gal}(H/F)$ choose lifts $\widetilde\delta\in\operatorname{Gal}(H_q/F)$. In the free abelian group $M=E(H_q)/E(H_q)_{\rm tors}$ put
$$
 y=\sum_\delta\widetilde\delta P[q],\qquad
 D=\sum_{a=0}^{m-1}a\sigma^a,\qquad t=\sigma-1,\qquad
 d_q=\gcd(m,a_q(E)).
$$
Define $L_q$ as the order of $Dy$ in $M/d_qM$, with the zero class of order one. This definition includes $a_q=0$, when $d_q=m$.

The relation $tD=m-N_G$, $N_G=\sum_{a<m}\sigma^a$, and the norm relation $N_GP[q]=a_qP[1]$ show that changing the lifts leaves $Dy$ unchanged modulo $d_qM$. Changing the generator to $\sigma^u$ for $u$ invertible modulo $m$ multiplies $D\bmod m$ by $u^{-1}$. The order is independent of both choices. Since $L'(E/F,1)=0$, the trace of $P[1]$ to $F$ is torsion. In particular $N_Gy=0$ in $M$.

Set $B=\mathbf Z[\sigma]y$, $\overline B=(\mathbf Q B)\cap M$ and $C_q=\overline B/B$. Write $f_q$ for the minimal monic annihilator of $y$ under $\sigma$, with $f_q=1$ for $y=0$. It is a product of distinct $\Phi_d$ for $d\mid m$, $d>1$. Since $f_q$ is monic, polynomial division identifies $B$ integrally with $\mathbf Z[X]/(f_q)$. Thus $B/tB$ is cyclic of order $f_q(1)$ with generator the image of $y$. Acting by $t$ on the saturation sequence gives
$$
 0\longrightarrow C_q[t]\longrightarrow B/tB
   \longrightarrow \overline B/t\overline B
   \longrightarrow C_q/tC_q\longrightarrow0.
$$
Here $t$ is injective on $\overline B$, by the norm-zero condition. More precisely, for an integer $k$, $kDy=mz$, $z\in M$, implies $N_Gz=0$ and $tz=ky$. On the rational norm-zero part $t$ is invertible, and its inverse preserves $\mathbf QB$, so $z\in\overline B$. Conversely $tz=ky$ for $z\in\overline B$ gives $mz=kDy$ by applying $D$. Consequently
$$
 b_q:=\frac{f_q(1)}{\#C_q[t]}=\operatorname{ord}_{M/mM}(Dy),
 \qquad
 L_q=\frac{b_q}{\gcd(b_q,m/d_q)}.                                      \tag{1}
$$
For the second equality, reduce a vector of a free abelian group from modulus $m$ to its divisor $d_q$, or take its primitive coordinates. The numerator $f_q(1)$ counts one factor $r$ for each active order $r^j$, with $r$ prime, $j\ge1$. The factor $C_q[t]$ measures the precise loss from saturation inside the Mordell–Weil group. The possibly choice-dependent $f_q,b_q$ in (1) give the same $L_q$.

## Comparison with the original Kolyvagin class

Take $p>3$ of good ordinary reduction split in $F$. Exclude finitely many primes dividing the fixed discriminants, isogeny and Tamagawa factors, the index of a chosen nontorsion $S\in E(F)^-$ in its free rank-one lattice, and the exceptional primes in the adelic images of these fixed curves. In the CM case the image over the CM field is open in the full adelic Cartan, and complex conjugation exchanges its two characters; in the other case use Serre's open image theorem. After these exclusions $E[p]$ is irreducible over $G_{\mathbf Q}$ and $G_F$. Indeed, a ramified prime of $F$ away from $Np$ gives disjointness of $F$ and the torsion field. The same argument applies to any finite set of retained study primes and their simultaneous torsion field. The commutator in the residual image has no nonzero fixed vector: it contains $\mathrm{SL}_2(\mathbf F_p)$ in the non-CM case, and in the CM case it contains the norm-one Cartan (in particular $-1$). Hence $E(H_q)[p]=0$ for all $q$, as $H_q/F$ is abelian.

Let $e=v_p(d_q)>0$. The construction of the original class $\kappa_{q,e}\in H^1(F,E[p^e])$ restricts to the Kummer image of $Dy$ over $H_q$. This is the raw derivative of [Burungale–Castella–Grossi–Skinner, (1.3)–(1.4) and immediately following](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf). The restriction is injective since $E(H_q)[p]=0$, and the unrestricted point group modulo $p^e$ agrees with $M/p^eM$. Its order is therefore $p^{v_pL_q}$. The maximum allowed coefficient exponent in that construction is exactly $e$.

Theorem A and Corollary A of the same paper apply, including their $p>3$ irreducible case. The hypotheses on $F$, the ordinary and split hypotheses, and residual irreducibility have just been fixed; the torsion condition follows from $E(F)[p]=0$. The two usual coranks over $F$ are $2+s_p$ and $1$, where $s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. The minimal number of auxiliary prime factors at which a nonzero original class occurs is thus $1+s_p$. We have proved
$$
 \Sha(E/\mathbf Q)[p^\infty]\text{ finite}
       \quad\Longleftrightarrow\quad p\mid L_q\text{ for some }q.       \tag{2}
$$
Neither primitivity modulo $p$ nor triviality of the primary group is required. The term $q=p$ cannot occur because $p$ splits in $F$.

## Exchanging several study primes with their full depths

Let $\mathcal P$ be any finite set of eligible study primes for which (2) holds. For each $p\in\mathcal P$ take any witness $q_p$ and write
$$
 e_p=v_p d_{q_p},\qquad r_p=v_pL_{q_p}>0,\qquad h_p=e_p-r_p .
$$
For any prescribed $k_p\ge e_p$ there is a positive-density Chebotarev set of primes $\ell$, outside all the fixed and chosen primes, such that, simultaneously,
$$
 e_{\ell,p}:=v_p(d_\ell)\ge k_p,\qquad
 v_p(L_\ell)\ge e_{\ell,p}-h_p.                                       \tag{3}
$$
For $E:y^2=x^3+225$ these $\ell$ are inert in both quadratic fields, so $a_\ell=0$ and $d_\ell=\ell+1$.

To prove this, set $T_p'=E[p^{e_p}]$, let $B_0=F(E[\prod_{p\in\mathcal P}p^{k_p}])$, and fix complex conjugation $c$. On $G_{B_0}$ evaluate the two global classes $u_p=\kappa_{q_p,e_p}$ and $v_p'=\delta_{p^{e_p}}(S)$. Their restrictions are homomorphisms of exact orders $p^{r_p}$ and $p^{e_p}$. For the injectivity used here the finite torsion image over $F$ has a simultaneous central scalar $-I$ on all the selected torsion factors, by the adelic image assertions above. The first cohomology of that finite image with coefficients $T_p'$ vanishes by the central-element argument. The exact order of $u_p$ was just calculated, and $S$ is primitive at $p$.

Their combined evaluation image in $T_p'\oplus T_p'$ is
$$
                   p^{e_p-r_p}T_p'\ \oplus\ T_p'.                    \tag{4}
$$
Indeed $u_p,v_p'$ have opposite complex-conjugation signs $+,-$. For Heegner classes the sign at an index with $j$ prime factors is $\epsilon(E)(-1)^{j+1}$; see [Wei Zhang, (3.23)–(3.24) and the following paragraph](https://math.mit.edu/~wz2113/math/online/Kconj.pdf). The automorphism of $B_0$ trivial on the torsion field and nontrivial on $F$ separates the two summands of the joint image by the integral idempotents $(1\pm c')/2$. On evaluation it acts by the respective signs since its torsion action is the identity. Each individual image of exact order $p^a$ lies in $p^{e_p-a}T_p'$ and fills its residual quotient by irreducibility, then fills that whole module by Nakayama. The finite abelian joint image over all $p$ contains the direct product in (4), by primary decomposition.

Choose $g\in G_{B_0}$ whose first evaluation is a generator of the order $p^{r_p}$ submodule of the $c$-positive line and whose second is a generator of the full $c$-negative line, for every $p$. On a finite Galois extension splitting all these homomorphisms impose Frobenius $cg$ up to conjugacy. The resulting primes $\ell$ are inert in $F$. Their action on all $p^{k_p}$-torsion is conjugate to $c$, giving $e_{\ell,p}\ge k_p$. In the CM case conjugation is nontrivial on the CM field, which the division field at a sufficiently large chosen $p$ contains. Over $F$ the local Frobenius is $(cg)^2$. In evaluating the sign-$\epsilon$ homomorphism it gives $(1+\epsilon c)$ times its value on $g$. The two unramified localizations at $\ell$ consequently have exact orders $p^{r_p}$ and $p^{e_p}$.

Fix one selected $p$ and work at coefficient exponent $e_p$. The class $w=\kappa_{q_p\ell,e_p}$ has negative sign. Its singular evaluation at $\ell$ has the same order $p^{r_p}$ as the finite evaluation of $u_p$ there. This is the raw point finite–singular relation [Howard, Proposition 1.7.4](https://doi.org/10.1112/S0010437X04000569). The intervening automorphism, given using the two Frobenius lines of the reduced elliptic curve, preserves orders even if the local group orders exceed the coefficient exponent. The proof of this local statement uses the original norm and reduction formulas. Its use here requires no surjectivity of the residual representation. At either auxiliary prime the finite and transverse groups are exact duals, and each sign eigenspace on each side is free of rank one. Indeed the finite group is the two-dimensional torsion evaluated at the square of Frobenius, and singular evaluation at a norm-one tame generator changes the conjugation sign. The Weil–Tate invariant is conjugation invariant, so these two groups pair perfectly on matching signs. These statements also follow from Howard, Propositions 1.1.7 and 1.1.9.

Thus the local pairing of $w$ and $v_p'$ at $\ell$ has exact order $p^{r_p}$ because the negative finite localization of $S$ is primitive. Outside $q_p,\ell$ both satisfy the usual self-dual local conditions, including at $p$; fixed bad primes with Tamagawa divisibility have been excluded. Global reciprocity makes their pairing at $q_p$ the negative of the one at $\ell$. In particular the singular localization of $w$ at $q_p$ has order at least $p^{r_p}$. Apply the same original finite–singular relation there, now to $\kappa_{\ell,e_p}$: its finite localization at $q_p$ has order at least $p^{r_p}$. This gives the same lower bound for its global order.

The reduction of $\kappa_{\ell,e_{\ell,p}}$ to exponent $e_p$ is $\kappa_{\ell,e_p}$ by the definition with the same raw point. The natural inclusion from exponent $e_p$ to exponent $e_{\ell,p}$ is injective on $H^1(F,-)$ since $E(F)[p]=0$. Its composite with reduction multiplies the full class by $p^{e_{\ell,p}-e_p}$. The bound at exponent $e_p$ therefore proves (3).

It follows that any finite set of already occurring prime powers can divide a single $L_\ell$. For the CM curve (2) holds with the search restricted to primes inert in both fields. The cross-prime question remaining after (1)–(3) is whether infinitely many *distinct* eligible primes occur in these saturated cyclic-orbit indices. Increasing the power of one already occurring prime in (3) imposes no lower bound on the number of distinct primes.


## 补证：One alternating rational-point formula for every original one-prime class

完整补证原稿见 [来源笔记](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md)。以下保留全部证明正文。

# One alternating Mordell–Weil formula for all prime-conductor Heegner classes

Keep a fixed curve $E$ and a fixed imaginary quadratic field $F$ as in [the integral orbit theorem](../notes/2026-12-09-the-saturation-of-the-cyclic-heegner-orbit-and-simultaneous-exchange-at-auxiliary-primes.md). Choose a basis $P,Q$ of the free rational Mordell–Weil group, and a nontorsion point $S\in E(F)^-$ generating up to finite index. Exclude the study primes dividing this index. All other fixed exclusions and the ordinary split study range are as in that theorem. For $q$ inert in $F$ and good for $E$ write $d_q=\gcd(q+1,a_q(E))$, $e_q=v_p(d_q)$, and let $L_q$ be the positive integer defined there from the first derivative of the true Heegner point. The root number of $E/\mathbf Q$ is $+1$.

There is a single $\lambda_p\in\mathbf Z_p$ such that for every such $q$ and every $1\le m\le e_q$ the full original class in $H^1(F,E[p^m])$ is
$$
 \kappa_{q,m}
 =\delta_m\big(\lambda_p\{W_{q,m}(Q)P-W_{q,m}(P)Q\}\big).             \tag{1}
$$
Here $\delta_m$ is the Kummer map and $W_{q,m}$ is an explicitly normalized local functional defined below. In particular the equality concerns the entire class, including when the usual primary group is finite and nontrivial. The coefficients for different $q$ in (1) use the same ordered rational basis.

To state the unsigned integral consequence, let $U_q$ be the order of the image of $S$ and $V_q$ the exponent of the subgroup generated by the images of $P,Q$, both in $E(\mathbf F_{q^2})/d_q$. Define
$$
             J_q=\frac{U_q V_q}{\gcd(d_q,U_qV_q)} .
$$
Then for every eligible $p$
$$
 v_p L_q=\max(0,v_p J_q-h_p),\qquad h_p=v_p(\lambda_p).              \tag{2}
$$
If $\lambda_p=0$ the right side means zero. Otherwise
$$
 h_p=\min_{q:\ p\mid L_q}\{e_q-v_pL_q\}.
$$
This minimum is attained. In particular $h_p<\infty$ if and only if the usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite. With these definitions, (2) describes every auxiliary prime, including those at which one or both reduction rows are divisible by $p$. The offset $h_p$ is obtained from the original Heegner system.

## The normalized local functional

At the place over $q$, evaluate unramified cohomology at its arithmetic Frobenius and singular cohomology at a tame lift of the chosen generator $\sigma_q$ of $\operatorname{Gal}(F[q]/F[1])$. Both are isomorphisms to $E[p^m]$. The relevant residue field is $\mathbf F_{q^2}$, and the action of its Frobenius on $E[p^m]$ is trivial. Let $\Phi_{q,m}$ carry the first evaluation to the second by the actual automorphism of [Howard, Proposition 1.7.4](https://doi.org/10.1112/S0010437X04000569), reduced to coefficient exponent $m$. Its action on the two rational Frobenius eigenspaces is invertible. Conjugation inverts the tame norm-one generator. Thus $\Phi_{q,m}$ carries the finite plus line isomorphically onto the singular minus line. For an unramified plus class $x$ set
$$
 W_{q,m}(x)=\operatorname{inv}_m
  \big(\Phi_{q,m}(\operatorname{loc}_q x)\ \cup_{e_{p^m}}\
                              \operatorname{loc}_q \delta_m S\big),
 \qquad \operatorname{inv}(c)=\operatorname{inv}_m(c)/p^m .
$$
The first argument may be lifted from singular cohomology since the finite local subgroup is self-orthogonal. For a rational point the notation means its Kummer class. The resulting row on $E(\mathbf Q)/p^m$ is an element of its dual over $\mathbf Z/p^m$. The row is compatible with decreasing $m$: both evaluation maps and Howard's automorphism commute with coefficient reduction. Reducing both arguments of the Weil pairing from exponent $j$ to $m$ raises its value to $p^{j-m}$, which is precisely reduction on the normalized invariants $\operatorname{inv}_j$.

For distinct $q,\ell$ with $m\le \min(e_q,e_\ell)$ one has the skew relation
$$
 W_{q,m}(\kappa_{\ell,m})+W_{\ell,m}(\kappa_{q,m})=0.                \tag{3}
$$
In fact the cup product of the original $\kappa_{q\ell,m}$ with $\delta_m S$ is locally zero except at $q,\ell$ by the usual self-dual local conditions. At each of these places its invariant is the corresponding summand of (3) by the finite–singular formula for the unmodified derived points. The terms use the same two generators as the commuting group ring derivative operators. The invariant sum is zero by global reciprocity. Also $\operatorname{loc}_q\kappa_{q,m}=0$: it satisfies the transverse condition, and its singular evaluation is the finite evaluation of $\kappa_1=0$ followed by Howard's automorphism. Thus every one-prime class belongs to the usual Selmer group and vanishes at its own auxiliary place. The one-prime classes have conjugation sign $+$, and the two-prime classes sign $-$, by the usual conjugation formula recalled in the integral orbit theorem.

## Two deep tests and descent to rational points

Write $V_m=E(\mathbf Q)/p^m$. We need two elementary consequences of Chebotarev, in which the depth imposed on the torsion action can be arbitrarily larger than $m$.

* There exist distinct $\ell_1,\ell_2$ of arbitrarily prescribed lower bound for $e_{\ell_i}$ such that $W_{\ell_1,m},W_{\ell_2,m}$ are a basis of $V_m^*$.
* For any nonzero global plus class $x\in H^1(F,E[p^m])$ there are $\ell$ of arbitrarily prescribed lower bound for $e_\ell$, away from all its ramified primes, with $W_{\ell,m}(x)\ne0$.

For the second assertion, pass to $B=F(E[p^k])$ with $k\ge m$ arbitrarily large. The central $-I$ gives injectivity of restriction for the classes of $x$ and $S$. Evaluation over $B$ gives homomorphisms of the original orders, each with image the corresponding full multiple of $E[p^m]$ by irreducibility. Opposite signs separate the two coordinates under the element of $\operatorname{Gal}(B/\mathbf Q)$ trivial on the torsion and nontrivial on $F$. This element exists because $F$ has a ramified prime away from $Np$. Take Frobenius of the form $cg$, with $c$ complex conjugation, $g\in G_B$. Evaluation on $(cg)^2$ can realize the full order on the finite plus line for $x$ and a primitive value on the finite minus line for $S$. The finite–singular map and the perfect pairing on matched signs give the assertion. The Galois closures needed for this prescription are finite since the restricted classes have finite image and are eigenclasses.

For the first assertion it suffices to work on the three mod-$p$ evaluations of $P,Q,S$. The first two joint evaluations fill $E[p]^2$: a proper submodule surjecting onto each factor would be a graph of an endomorphism, and $\operatorname{End}_{G_F}E[p]=\mathbf F_p$ by the full linear or full Cartan-normalizer image. Such a relation would contradict the independence of $P,Q$ modulo $p$, by Kummer and the same restriction injection. The third coordinate separates by its opposite sign. Therefore one can realize two independent plus rows modulo $p$ for $P,Q$, with $S$ primitive. Passing through the local comparison and pairing multiplies each of the two rows by a unit. Nakayama gives the desired basis at exponent $m$.

If no $L_q$ is divisible by $p$, (1) holds with $\lambda_p=0$. Otherwise the orbit theorem, using [Burungale–Castella–Grossi–Skinner, Corollary A](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf), gives finiteness of the usual primary group over $\mathbf Q$. The minus primary group over $F$ is also finite since $E^F$ has analytic rank one. Write $p^b$ for an exponent of the primary group over $F$. For $e_\ell\ge m+b$, the reduction of $\kappa_{\ell,e_\ell}$ to exponent $m$ has zero image in $\Sha(E/F)[p^m]$: the map on the Sha quotient of the Kummer sequence is multiplication by $p^{e_\ell-m}$. Consequently $\kappa_{\ell,m}=\delta_m R_{\ell,m}$ for a unique class $R_{\ell,m}\in V_m$. Here plus invariants descend to $\mathbf Q$ by averaging over the quadratic group at the odd prime $p$. The points at successive permissible coefficient depths are compatible, by injectivity of Kummer.

Choose a pair of deep tests as above, put $w_i=W_{\ell_i,m}$, and define the map $A_m:V_m^*\to V_m$ by $A_mw_i=R_{\ell_i,m}$. For both tests, $w_i(A_m w_i)=0$ by the zero localization at their own primes. The off-diagonal entries are opposite by (3). Thus the associated form on $V_m^*$ is alternating. Every other $\ell$ of depth at least $m+b$ satisfies $R_{\ell,m}=A_m W_{\ell,m}$ by pairing with both basis tests in (3). This proves independence of their choice. The fixed ordered basis $P,Q$ writes $A_mw=\lambda_{p,m}(w(Q)P-w(P)Q)$. A pair of tests sufficiently deep for $m+1$ is also a basis at $m$ after reduction. All maps in the formula are compatible, so the scalars define $\lambda_p\in\mathbf Z_p$.

Now take any $q$, without a depth margin beyond $m$. Subtract $\delta_m A_m W_{q,m}$ from $\kappa_{q,m}$. The difference is a global plus class. Every deep test away from $q$ annihilates it under $W_{\ell,m}$ by (3), the description of $R_{\ell,m}$ and alternation. The second Chebotarev assertion forces the difference to vanish. This proves (1) at every depth. It also proves uniqueness of $\lambda_p$ in the branch with no witness, by the first Chebotarev assertion at arbitrarily high depths.

## Computing the order from ordinary reductions

At $m=e_q>0$ write $a=m-v_p(U_q)$ and $b'=m-v_p(V_q)$. The finite minus localization of $S$ is $p^a$ times a generator, with the same convention for the zero class. The image of $V_m$ in the finite plus line is precisely its $p^{b'}$ multiple. Indeed restriction from $\mathbf F_q$ to $\mathbf F_{q^2}$ identifies $p$-primary plus parts, and the Kummer map identifies these finite local conditions with reduction modulo $p^m$. Since $\Phi_{q,m}$ is an isomorphism of the two relevant lines and their pairing is perfect, the image ideal of $W_{q,m}$ is $(p^{a+b'})$ in $\mathbf Z/p^m$. Equation (1) therefore gives
$$
 \log_p\operatorname{ord}(\kappa_{q,m})
        =\max(0,m-a-b'-v_p\lambda_p).
$$
The orbit theorem identifies the left hand side with $v_p L_q$. This is (2). If $\lambda_p\ne0$, choose a test with $W_{q,m}$ primitive modulo $p$ and $e_q>v_p\lambda_p$. Its full row is primitive too and hence $e_q-v_pL_q=v_p\lambda_p$. All nonzero classes have defect at least this large. Conversely any nonzero class in (1) forces $\lambda_p\ne0$.

On the eligible prime coordinates, (2) can be written as $L_q=J_q/\gcd(J_q,\prod_p p^{h_p})$ using supernatural exponents. This formula determines the dependence on $q$ from three fixed points. A bound on the set of $p$ with $h_p=\infty$ still requires a separate arithmetic input.


## 补证：Joint auxiliary-prime densities for the three fixed points

完整补证原稿见 [来源笔记](../notes/2026-12-09-joint-prime-divisor-densities-for-the-three-fixed-points-in-the-heegner-orbit-formula.md)。以下保留全部证明正文。

# Joint prime-divisor densities for the three fixed points in the Heegner orbit formula

Use the curves, field $F$, three points $P,Q,S$, eligible study primes, and integers $J_q,L_q,h_p$ of [the alternating Mordell–Weil formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md). In the CM case put $K=\mathbf Q(\sqrt{-3})$. Count auxiliary rational primes $q$ in the set $\mathcal I$ inert in both $K,F$ for the CM curve; for the non-CM curve $389\mathrm a1$ use all $q$ inert in $F$. Remove the finitely many bad and ramified primes. All densities below are natural prime densities *relative to this set*. We allow exclusion of a fixed finite set of study primes as in the preceding theorem. In the CM case retain the ordinary study primes split in $K,F$.

For every $j\ge1$ the exact densities of $p^j\mid J_q$ are
$$
 D_p(j)=
 \begin{cases}
 \displaystyle\frac{p^{-j}}{1-p^{-3}}& \text{for }y^2=x^3+225,\\[6pt]
 \displaystyle\frac{(1+p^{-1})p^{-2j}}{(1-p^{-3})(1-p^{-4})}
       & \text{for }389\mathrm a1.
 \end{cases}                                                          \tag{1}
$$
For any finite set of distinct eligible primes and any prescribed exponents $j_p\ge1$ the joint density is the product $\prod_p D_p(j_p)$. For $L_q$ the same formula holds with $j_p+h_p$ in place of $j_p$, with $D_p(\infty)=0$.

In particular, for the CM curve, for every fixed integer $B$ and after excluding any fixed finite set of primes, the subset of $q\in\mathcal I$ for which $J_q$ has at least $B$ distinct eligible prime divisors has relative density one. The same assertion with $L_q$ follows if $\sum_p D_p(1+h_p)$ diverges; this divergence for the original classes has not been proved.

## The torsion and Kummer distributions

Fix finitely many study primes and coefficient exponents. For the CM curve the torsion image over $K$ is open in the adelic Cartan, for $389\mathrm a1$ it is open in $\mathrm{GL}_2(\widehat{\mathbf Z})$. Thus outside a fixed set of primes these finite factors are full and independent. A ramified prime of $F$ away from the fixed conductor and all the selected primes ensures disjointness of $F$ and the joint torsion field. In the CM case, after restricting to $q\in\mathcal I$, the remaining torsion coordinates are uniform in the simultaneous coset of complex conjugation. At a split study prime the local matrix is of the form $\operatorname{diag}(a,b)c$, where $c$ interchanges the two rank-one factors; choose conjugate bases so that its two off-diagonal entries are one.

Write $e=v_p(d_q)$. For the CM curve $a_q(E)=0$ on $\mathcal I$, $d_q=q+1$. The congruence $e\ge k$ is $ab=1\bmod p^k$ and has relative density $1/\varphi(p^k)$ for $k\ge1$. For the non-CM curve the corresponding matrix has trace $0$ and determinant $-1\bmod p^k$. As $p$ is odd, the two roots of its characteristic polynomial are distinct modulo $p$. The pertinent matrices form the single conjugacy class of $\operatorname{diag}(1,-1)$ over $\mathbf Z/p^k$ with centralizer of size $\varphi(p^k)^2$. Its relative density is $1/\varphi(p^k)^2$. These tests at the different study primes are independent.

Given the torsion action at level $k+1$ with $e=k\ge1$, evaluate the Kummer classes of the three fixed points at the prime of $F$ above $q$, with coefficients $T_k=E[p^k]$. The two positive coordinates are independent and uniform in a free line over $\mathbf Z/p^k$, and the third is independently uniform in the negative line. To check this, first pass to the compositum of $F$ and the selected torsion fields of one higher exponent. Restriction on each coefficient module is injective by the simultaneous central scalar $-I$. The mod-$p$ Kummer evaluations of $P,Q$ generate $E[p]^2$ there by irreducibility and $\operatorname{End}_{G_F}E[p]=\mathbf F_p$, since a missing factor would give a relation between the rational points modulo $p$. The sign on $S$ separates the third copy using the automorphism trivial on the torsion and nontrivial on $F$. Its restriction still has full order. Nakayama's lemma gives the full three copies at depth $k$, and primary decomposition gives their full product for the selected primes.

The Frobenius at the prime of $F$ is the square of a rational Frobenius lift $f$. On $T_k$ the prescribed matrix $A$ satisfies $A^2=1$ with two free eigenlines. Varying a lift by a translation changes a Kummer evaluation of sign $\epsilon$ by the image of $1+\epsilon A$ on that translation coordinate, up to an invertible change of variable. This is the whole indicated eigenline and all fibers have equal size. The initial value also lies in that line: conjugating $f^2$ by $f$ fixes it, and the coboundary ambiguity vanishes because $A^2=1$. These are computations in finite Galois extensions, so counting lifts gives the asserted natural densities by Chebotarev, including joint independence. The orders of the evaluations equal those of the ordinary reductions modulo $p^k$ via the unramified Kummer map.

Thus with $e=k$ the deficits $k-v_p U_q$ and $k-v_p V_q$ have the respective laws of $\min(A_0,k)$ and $\min(B_0,k)$ for two independent geometric variables with
$$
 \Pr(A_0\ge i)=p^{-i},\qquad \Pr(B_0\ge i)=p^{-2i}\quad(i\ge0).
$$
To have $v_p J_q\ge j$ is exactly to have $k\ge j+A_0+B_0$. This description is legitimate even at the truncated endpoints because $j\ge1$. Summing the exact torsion-depth masses gives
$$
 D_p(j)=\mathbf E\!\left[\varphi(p^{j+A_0+B_0})^{-d}\right],
 \quad d=1\text{ in the CM case},\quad d=2\text{ otherwise}.
$$
For $0<x<1$, $\mathbf E[x^{A_0+B_0}]=(1-p^{-1})(1-p^{-2})/((1-x/p)(1-x/p^2))$. Substitution of $x=p^{-d}$ gives (1). For finite selections of study primes first truncate all the $k$; the upper density of what is discarded is bounded by the sum of $1/\varphi(p^k)^d$ at the cutoffs. Letting the cutoffs tend to infinity proves the product formula. The corresponding statement for the actual derivatives follows from the integral equality $v_p L_q=\max(0,v_pJ_q-h_p)$.

Finally the CM ordinary study range contains the completely split primes of a fixed finite Galois extension outside a finite set; its reciprocal-prime sum diverges by Chebotarev and partial summation. For each finite selection the count of first-power divisors of $J_q$ has the distribution of a sum of independent Bernoulli variables, with expectation the sum of $D_p(1)$ and variance at most that expectation. For arbitrarily large expectations Chebyshev's inequality makes the upper density of fewer than $B$ such divisors arbitrarily small. The argument with $D_p(1+h_p)$ is identical under the displayed divergence condition. The unconditional density-one statement concerns the three actual reduction coordinates before the fixed Heegner factors are applied.


## 补证：The common usual Sha factor for all ordinary study primes of 389a1

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-common-shafarevich-tate-factor-in-the-heegner-orbit-orders-of-the-conductor-389-curve.md)。以下保留全部证明正文。

# The common Shafarevich–Tate factor in the Heegner orbit orders of the conductor-389 curve

Let $E/\mathbf Q$ be $y^2+y=x^3+x^2-2x$, the curve $389\mathrm a1$, and fix the modular parametrization normalized at infinity. It has conductor $389$, root number $+1$, and analytic and rational rank two. Let $F$ range over any fixed finite list of imaginary quadratic fields of odd discriminant prime to $389$, with units $\{\pm1\}$, for which $389$ splits and the quadratic twist $E^F$ has analytic rank one. Such fields were constructed in [the fixed-field Heegner comparison](../notes/2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). Choose a free rational basis $P,Q$ and a nontorsion point $S_F\in E(F)^-$ for each field. For an auxiliary prime $q$ inert in $F$ of good reduction, write
$$
 d_q=(q+1,a_q),\qquad
 L_{q,F}=\operatorname{ord}\big(D_q\sum_{\delta}\widetilde\delta P[q]\bmod d_q\big),\qquad
 J_{q,F}=\frac{U_{q,F}V_q}{(d_q,U_{q,F}V_q)}.
$$
The first order is in the free Mordell–Weil quotient over the ring class field $F[q]$. The orders $U_{q,F}$ and $V_q$ are respectively the order of $S_F$ and the exponent of $\langle P,Q\rangle$ after reduction into $E(\mathbf F_{q^2})/d_q$. All lift choices and the generators of the cyclic conductor kernels give the same orders, as shown in [the saturation theorem](../notes/2026-12-09-the-saturation-of-the-cyclic-heegner-orbit-and-simultaneous-exchange-at-auxiliary-primes.md).

For a study prime $p$ put
$$
 H_p=
 \begin{cases}
 \tfrac12 v_p\#\Sha(E/\mathbf Q)[p^\infty],&
           \Sha(E/\mathbf Q)[p^\infty]\text{ finite},\\
 \infty,&\text{otherwise}.
 \end{cases}
$$
Outside a fixed finite set, **every good ordinary $p$**, with either splitting behavior in each $F$, satisfies simultaneously for the whole list and every eligible $q$
$$
                   v_p L_{q,F}=\max(0,v_p J_{q,F}-H_p).                  \tag{1}
$$
The convention at $H_p=\infty$ gives zero. Thus all the actual lattices have the same loss at $p$. The offset in the unsigned orbit orders is independent even of the chosen negative rank-one twist. This gives a density-one range of study primes on the fixed non-CM curve. It gives a comparison with the usual primary order and leaves its finiteness as an arithmetic question.

## Ordinary primes on both sides of the auxiliary field

We apply Wei Zhang's [Theorems 1.1, 1.2 and Remark 18 of §10](https://math.mit.edu/~wz2113/math/online/Kconj.pdf). Here $N^+=389$, $N^-=1$, and the conductor is squarefree. For sufficiently large $p$ the residual representation is surjective by the open image theorem. At $389$ multiplicative reduction becomes split over an unramified extension of degree at most two. In its Tate parametrization the inertia extension on $E[p]$ is nontrivial provided $p$ does not divide the positive, fixed valuation of the Tate parameter. This supplies Zhang's ramification hypothesis at the unique prime exactly dividing $N^+$. Remove also $2,3,389$, primes in the fixed discriminants, and primes affecting the fixed parametrization or the indices of the chosen points. The twist primary groups can be excluded simultaneously at finitely many primes: Gross–Zagier and Kolyvagin give finiteness of the **whole** Shafarevich–Tate group of each analytic rank-one twist.

Zhang's ordinary theorem allows $p$ inert in $F$. It provides an original Kolyvagin class of index of some squarefree conductor which is already nonzero modulo $p$. For the integral Heegner system this gives $\mathcal M_\infty=0$, where $\mathcal M_r$ is the minimum divisibility among nonzero classes with exactly $r$ prime factors, or infinity if they all vanish. Indeed the individual index-zero class gives $\mathcal M_r=0$ at its number of factors, and the finite tail is nonincreasing. The primitive root number hypotheses and modular-parametrization choices in Zhang agree with the $X_0(389)$ Heegner construction up to fixed isogenies, translations by cusp torsion and fixed indices. All these changes have order prime to the retained $p$.

Let $s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. The plus and minus Selmer coranks over $F$ are $2+s_p$ and $1$. Zhang's Theorem 1.2 gives the minimal number of conductor prime factors supporting a nonzero original class as $\nu=1+s_p$. In particular the one-prime classes detect $s_p=0$. Their restriction, the original Kummer class of $D_q\sum\widetilde\delta P[q]$, is injective. Indeed $F$ and the sufficiently large torsion fields are disjoint, and their residual commutator fixes no nonzero $p$-torsion. The abelian field $F[q]/F$ therefore has no $p$-torsion. In the newly included case $q=p$ cannot have $e_q=v_p d_q>0$ since $d_q\mid q+1$.

The proof of [the alternating formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) now applies at every retained ordinary prime. To check the point where the original splitting range entered, one replaces the split-study-prime corank theorem there by Zhang's Theorem 1.2 above. The ordinary local condition at places over $p$ for the raw classes is the usual propagated Kummer condition away from the auxiliary conductors, as in Zhang's construction in §3. The pairings there with a rational point vanish by local duality. At $q\ne p$ the finite–singular comparison concerns only the unramified quadratic completion at $q$. The two independent deep tests use the torsion image, opposite conjugation signs and the fixed prime of $\operatorname{disc}F$ away from $389p$. These inputs apply unchanged. We obtain $v_pL_{q,F}=(v_pJ_{q,F}-h_{p,F})_+$ with $h_{p,F}=\infty$ exactly when $s_p>0$.

## Exact integral loss

Suppose $s_p=0$. Then $\nu=1=r^-$. For a nonzero one-prime class let $e=e_q$ and $r=v_p L_{q,F}$. Its divisibility in the full cohomology group $H^1(F,E[p^e])$ is exactly $e-r$. To see both directions, the alternating formula writes the class as the Kummer image of a vector in the free group $E(\mathbf Q)/p^e$. A vector of exact order $p^r$ in that free module is a $p^{e-r}$ multiple. No class of order $p^r$ can be a larger multiple in a group killed by $p^e$. Taking the minimum over nonzero one-prime classes thus gives $\mathcal M_1=h_{p,F}$. Attainment of the minimum follows from the two-sided Kummer prescription giving primitive reduction rows at arbitrarily large $e_q$.

Kolyvagin's integral structure theorem, in the explicit version in Zhang's Remark 18, has an equality when $\nu=r^{-\epsilon_\nu}$. In the present case $\epsilon_\nu=+$, so this equality applies. More explicitly, the paired elementary exponents in signs $+$ and $-$ are the successive differences $\mathcal M_{\nu+2i-1}-\mathcal M_{\nu+2i}$ and $\mathcal M_{\nu+2i-2}-\mathcal M_{\nu+2i-1}$, respectively, for $i\ge1$. There is no missing initial exponent on the smaller side since $\nu-r^-=0$. Their sum telescopes, and there is no divisible subgroup of $\Sha(E/F)[p^\infty]$. Therefore
$$
 \frac12v_p\#\Sha(E/F)[p^\infty]
       =\mathcal M_1-\mathcal M_\infty=h_{p,F}.
$$
For odd $p$, restriction and the two conjugation projectors identify this Shafarevich–Tate group with the product of the primary groups of $E$ and $E^F$ over $\mathbf Q$. The second group is zero at all retained primes. This proves (1). Finally the ordinary primes of this fixed non-CM curve have density one: at good $p>3$ supersingularity forces $a_p=0$, and the surjective images at arbitrarily large auxiliary primes give density zero to exact trace zero by Chebotarev.

In particular the finite-set joint prime-divisor densities of [the three-point calculation](../notes/2026-12-09-joint-prime-divisor-densities-for-the-three-fixed-points-in-the-heegner-orbit-formula.md) now involve the same $H_p$ for any of these fixed fields, at every sufficiently large ordinary $p$. Equality of the valuations does not prescribe the unit ratio of oriented systems in different fields.


## 补证：An integral ternary theta test with a varying imaginary quadratic field

完整补证原稿见 [来源笔记](../notes/2026-12-09-ternary-theta-series-for-the-first-heegner-derivative-as-the-imaginary-quadratic-field-varies.md)。以下保留全部证明正文。

# Ternary theta series for the first Heegner derivative as the imaginary quadratic field varies

Fix $E=389\mathrm a1$, $N=389$, and the modular parametrization $\phi:X_0(N)\to E$ taking $\infty$ to zero. The curve has rational rank two. Use any sufficiently large ordinary study prime $p$ as in [the conductor-389 comparison](../notes/2026-12-09-the-common-shafarevich-tate-factor-in-the-heegner-orbit-orders-of-the-conductor-389-curve.md). We give a finite test in the variable discriminant after specifying two auxiliary primes and a precision. The construction uses the reduction of this same parametrization at a prime of good reduction, and allows a nonzero finite usual primary group.

Let $R=\mathbf Z/p^a$, $a\ge1$. Take distinct odd primes $q,\ell$ away from $Np$, with $p^a$ dividing each of $q+1,a_q,\ell+1,a_\ell$. Use $\ell>3$. On the geometric supersingular vertices $s=(A,C_N)$ of $X_0(N)$ in characteristic $\ell$, define the scalar function
$$
 f(s)=b(\bar\phi(s)),\qquad b:E(\mathbf F_{\ell^2})/p^a\longrightarrow R
$$
for any homomorphism $b$. These vertices and their prime-to-$\ell$ isogeny targets are defined as moduli points over $\mathbf F_{\ell^2}$. This definition retains the complete original level. The group at the source of $b$ detects both coordinates, since arithmetic Frobenius squared acts trivially on $E[p^a]$ and finite-field Kummer evaluation is an isomorphism onto this torsion group. The choice of $b$ permits detection of any nonzero finite class.

Choose congruences on a positive integer $d$ with $d\equiv3\bmod4$, $(d,Np q\ell)=1$, such that $-d$ is a nonzero square at $N$ and a nonsquare at $q,\ell$. Fix the residue of $d$ at these three primes. Choose a square root $b_N$ of $-d$ in $\mathbf F_N$, a root $b_\ell$ in $\mathbf F_{\ell^2}$, and a generator of
$$
            \big(\mathbf F_q[z]/(z^2+d)\big)^\times/\mathbf F_q^\times.
$$
In the notation of the chosen residue class write the generator as the image of $u+v z$. Both choices of each orientation can be used. Fields, choices of generators and all valuations below are taken in the indicated original coefficients.

## An integral weight on embeddings

For each vertex put $R_s=\operatorname{End}(A,C_N)$ and let $L_s$ be the trace-zero sublattice of $\mathbf Z+2R_s$. Its quadratic form is the reduced norm. For $\beta\in L_s$ of norm $d$ apply the following conditions. The action of $\beta$ on $C_N$ is $b_N$, and its tangent action on $\operatorname{Lie}(A)$ is $b_\ell$. At $q$, the matrix of $\beta$ on $A[q]$ satisfies $\beta^2=-d$ and has irreducible characteristic polynomial. The projective action $\tau_\beta$ of $u+v\beta$ is therefore a $(q+1)$-cycle on the lines of $A[q]$. Choose any line $L$ there and put
$$
 W_s(\beta)=\sum_{i=0}^{q} i\,f\big((A/\tau_\beta^i L,\ C_N\bmod\tau_\beta^iL)\big)\in R.       \tag{1}
$$
Give $\beta$ weight zero when a condition fails. Changing $L$ by $\tau_\beta^jL$ shifts all coefficients by the same constant and by multiples of $q+1$. The total unweighted sum of the labels is $a_q f(s)=0$, by the Hecke relation for the normalized parametrization. Therefore (1) is independent of the initial line. It is invariant under simultaneous conjugation by $R_s^\times$. It depends only on a finite congruence class of $\beta$ in $L_s$: its action on $A[q]$, its action on $C_N$, its tangent reduction at $\ell$ and the residue masks on its norm are all such data. The tangent reduction factors through $R_s/\ell R_s$. There is no division by $q+1$, including in the passage between local frames. The only denominators in what follows are orders of geometric automorphism groups, which are units for $p>3$.

Form the scalar power series
$$
        \Theta(X)=\sum_s\frac{2}{|R_s^\times|}\sum_{\beta\in L_s}
                         W_s(\beta)X^{\operatorname{nrd}\beta}\in R[[X]].                    \tag{2}
$$
Here the mask rejects zero and includes the stated congruences and $p\nmid d$. This is the reduction of a modular form of weight $3/2$. For example take $M=4Np q\ell$ and express the inner sum as a finite linear combination of the theta series of $\nu+M L_s$, lifting each scalar to $\mathbf Z_{(p)}$. For odd rank the coset modularity and an explicit admissible level are [Kane–Kim, Proposition 2.3](https://doi.org/10.1007/s00029-025-01110-0). Intersect the finitely many groups and restrict to a common $\Gamma_1(L)$ on which the determinant characters are trivial, taking $L$ divisible by $4$. One may use $L$ divisible by every $4M^2\operatorname{level}(L_s)$ and the conductors of all the determinant characters. Multiplication by $\sum_{n\in\mathbf Z}X^{n^2}$ gives an integral-weight-two form on this group, and preserves the first nonzero Fourier coefficient over $R$. Consequently $\Theta$ is nonzero exactly when some coefficient through $\lfloor[\mathrm{SL}_2(\mathbf Z):\Gamma_1(L)]/6\rfloor$ is nonzero. This follows from [Sturm's congruence theorem](https://doi.org/10.1007/BFb0072985) for the weight-two product. Its prime-power version follows by successively dividing an all-coefficient congruence by $p$ and applying the prime version to the resulting form integral at the cusp. The index bound is used with cusp width one. No bound uniform in $\ell,q,p$ is asserted.

## Reading an actual Heegner point

First let $-d$ be fundamental and let $F=\mathbf Q(\sqrt{-d})$. An embedding of $\mathcal O_F$ in $R_s$ is specified by the image $\beta$ of $\sqrt{-d}$. The condition $\beta\in\mathbf Z+2R_s$ with odd norm says precisely $(1+\beta)/2\in R_s$. The $N$-condition chooses one of the two level ideals in $F$. The action on the Lie algebra chooses one of the two embeddings at the inert place $\ell$. With these two orientations, the optimal embeddings modulo $R_s^\times$ give exactly the part of one Heegner class group orbit reducing to $s$. This uses the oriented Deuring lifting correspondence, compatible with the Galois action and Hecke correspondences away from $\ell$; see [Cornut–Jetchev, §§3–4, especially §4.10](https://webusers.imj-prg.fr/~christophe.cornut/papers/liftings.pdf) and [Jetchev–Kane, §2](https://arxiv.org/pdf/0908.3905). Concretely the CM type of the lift is determined by the embedding on the tangent at the inert place and the ideal in the $N$-level is determined by its action on the cyclic subgroup. The remaining embeddings form the orbit of proper invertible ideals. The stabilizer in $R_s^\times$ is $\mathcal O_F^\times=\{\pm1\}$. The odd discriminant excludes $\mathbf Q(i)$, and $389$ is inert in $\mathbf Q(\sqrt{-3})$, excluded by the $N$-condition. This explains the exact factor $2/|R_s^\times|$ in (2).

Every $q$-line of a point in this orbit gives a descending isogeny to conductor $q$, since $q$ is inert. After choosing any one such line the action of the relative ring class group on the full set is the regular action of $(\mathcal O_F/q)^\times/\mathbf F_q^\times$. This can be seen by describing the index-$q$ lattices as the lines of the residue plane and acting by the local units. Reduction at $\ell\ne q$ identifies the plane and the action with those in (1). We take the Artin generator to give the displayed action; reversing Artin conventions changes its unit orientation. The arbitrary initial line at each individual CM point is allowed by the independence already proved. The prime $(\ell)$ splits completely in the ring class field over $F$ since it is generated by the rational integer $\ell$. The coefficient $[X^d]\Theta$ is therefore exactly $b$ of the reduction at this place of the original $D_q\sum_{\delta}\widetilde\delta P[q]$ modulo $p^a$, with these choices.

Next let $d=d_0c^2$ with $-d_0$ fundamental. Each embedding of the order of conductor $c$ has a unique intersection of its field with the Eichler order, of conductor $e\mid c$. Group the vectors by this $e$. In each group the vector is $(c/e)\beta'$ from an optimal embedding of the order of conductor $e$. All primes of the masks are prime to $c$. The rescaled orientations at $N,\ell$ and the $q$-generator are still legitimate and are fixed on this group. Thus each group contributes one oriented derivative of the complete conductor-$e$ orbit, with the $q$-lines giving conductor $eq$. These assertions include the case in which $p$ divides the maximal order's class number.

Write $H_t=F[t]$ and $G_t=\operatorname{Gal}(H_t/F)$. Since $q\nmid e$ and the global units are $\{\pm1\}$, the ring class exact sequence and CRT identify
$$
                   G_{eq}=G_e\times_{G_1}G_q .
$$
Indeed both unit kernels are products of the local unit quotients modulo rational units, and both natural maps on ideal classes are compatible. Coset representatives for the $q$-derivative may now be chosen by first taking lifts in $G_q$ of $G_1$, then summing over the full kernel in the $e$ coordinate. This shows that the derivative is obtained from $\operatorname{Tr}_{H_{eq}/H_q}P[eq]$ by the original operator at $q$ and the sum over $G_1$. This trace belongs to $\mathbf Z[G_q]P[q]$, for compatible points. For clarity, adjoining a first prime $r\nmid Nqe$ to a conductor gives the sum of all $r$-neighbours less its horizontal neighbours. The full sum acts by $a_r$. The horizontal neighbours give zero, one or two ideal translations when $r$ is inert, ramified or split. At a subsequent $r$-step there are no horizontal neighbours and one predecessor, giving $a_r$ times the current point minus the predecessor. These are the original norm relations on the curve. Successive traces back to $H_q$ therefore give integral linear combinations of translates of $P[q]$. Choices of compatible lifts amount to translations. Modulo $p^a$, the full derivative $D_q\sum\widetilde\delta P[q]$ is invariant under $G_q$: changing lifts gives multiples of $q+1$ and of $a_q$ from the unweighted norm, and changing a $G_1$ representative permutes that complete sum. Each group-ring polynomial therefore acts on the derivative by its integer augmentation. This proves that every imprimitive contribution is a multiple of a genuine fundamental-field derivative, with its own indicated orientations. In particular a nonzero coefficient of (2), at any allowed index, forces a nonzero original one-prime Kolyvagin class for the fundamental field $F$.

## The equivalence, and the remaining global test

For every sufficiently large ordinary $p$ for $E$, the following conditions are equivalent:

1. The usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite.
2. Some $a,q,\ell,b$ and residue and orientation choices as above give a nonzero form (2) modulo $p^a$.

For the implication from the form, the one-prime class implies that the order of the Heegner system over the resulting $F$ is at most one. Since $389$ splits in $F$ and $p$ avoids its discriminant, [Wei Zhang, Theorems 1.1–1.2](https://math.mit.edu/~wz2113/math/online/Kconj.pdf) apply as in the conductor-389 comparison. The maximum of the two usual Selmer coranks over $F$ is at most two. Its plus part already contains the rank-two rational group. This yields the desired finiteness **without a condition on the analytic rank of the twist by the field recovered from a coefficient**.

Conversely, choose one of the fixed rank-one twist fields in the conductor-389 comparison. Finiteness provides an $a$ and an inert $q$ for which the full original $\kappa_{q,a}$ is nonzero. The proof using the two deep tests in [the alternating formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) gives a distinct inert $\ell$ of depth at least $a$ with nonzero finite localization of this class. Equivalently the original derived point, after restriction to $H_q$ and reduction at $\ell$, has nonzero image in $E(\mathbf F_{\ell^2})/p^a$. Choose $b$ nonzero there, and choose the congruences and orientations given by the fixed field and point. Its fundamental discriminant coefficient in (2) is nonzero.

The local logarithmic weights need not vanish on the harmonic part of a neighbour sphere. In fact, over $\mathbf F_p$, let $u$ have values $0,1,\ldots,q$ around a nonsplit Cartan orbit on $\mathbf P^1(\mathbf F_q)$. Its $\mathrm{PGL}_2(\mathbf F_q)$-translates span the full augmentation subspace. Their sum of coordinates is zero, and a difference of two cyclic translates is the nonzero constant vector. After extending scalars, the affine additive subgroup has order prime to $p$. The restriction of $u$ to the affine line is nonconstant, so some nontrivial additive character component occurs. The affine multiplicative subgroup carries it through every nontrivial additive character. These give the $q-1$ dimensional subspace with coordinate zero at infinity and zero affine sum. The constant vector adds the remaining dimension. Thus a nonconstant vector of original neighbour labels pairs nontrivially with at least one of the oriented weights. This proves a local statement about all orientations, without requiring division by the order of the frame group.

For comparison with complex toric periods, when $p\nmid h(F)$ and $a=1$, use the order-$p$ character of $G_q$ that takes the chosen relative generator to $\zeta_p$ (and is trivial on its prime-to-$p$ part). Taking coset lifts in that prime-to-$p$ part, the difference of its toric sum and the trivial toric sum, divided by $\zeta_p-1$ and reduced modulo $\zeta_p-1$, gives exactly (1) summed over the old orbit. This follows by the binomial formula for $\zeta_p^i$. It holds for integral lifts of the labels with reduction to $\mathbf F_p$. The nontrivial character is anticyclotomic and distinct from its conjugate, so its automorphic induction is cuspidal: its complex Rankin value does not split into the two trivial-character factors. This explains why the untwisted Gross product cannot be used to evaluate the derivative. It gives no bound on the order of vanishing of that difference in the cyclotomic uniformizer. More generally (2) is an integral finite window in $d$ for each specified set of auxiliary data. Showing that such a window is nonzero for infinitely many different study primes remains necessary.
