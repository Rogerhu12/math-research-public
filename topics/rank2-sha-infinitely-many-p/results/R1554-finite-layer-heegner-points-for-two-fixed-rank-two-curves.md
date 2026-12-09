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
