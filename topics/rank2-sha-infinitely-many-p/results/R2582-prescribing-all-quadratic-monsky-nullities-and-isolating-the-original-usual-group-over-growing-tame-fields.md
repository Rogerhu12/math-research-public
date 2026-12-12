# R2582 — Prescribing all quadratic Monsky nullities and isolating the original usual group over growing tame fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-prescribing-all-quadratic-monsky-nullities-and-isolating-the-original-usual-group-over-growing-tame-fields.md)。以下保留全部证明正文。

# Prescribing all quadratic Monsky nullities and isolating the original usual group over growing tame fields

Let $E=E_{34}$ with $E_n:y^2=x^3-n^2x$, let $K=\mathbf Q(i)$, and write $\operatorname{Sel}_p$ for the ordinary finite Selmer group. The following construction uses quadratic reciprocity, the even Monsky matrix, and the published rank-zero CM converse at $2$. It specifies the outcomes for all products of a set of independent twists.

**Theorem 1.** There is a fixed totally real multiquadratic extension $H_\infty/\mathbf Q$ with Galois group $\prod_{j\ge1}C_2$, unramified at $2$ and $17$, with the following properties.

1. Every nontrivial continuous quadratic character $\chi$ of $H_\infty/\mathbf Q$ gives a twist $E^\chi$ of analytic rank zero with $\Sha(E^\chi/\mathbf Q)[2^\infty]=0$.
2. The entire point groups satisfy $E(H_\infty)=E(\mathbf Q)$ and $E(KH_\infty)=E(K)$.
3. For every odd $p$, restriction identifies the maximal divisible subgroup of the entire usual $\Sha(E/H_\infty)[p^\infty]$ with that of $\Sha(E/\mathbf Q)[p^\infty]$. More precisely the whole group over $H_\infty$ is the direct sum of the ordinary groups over $\mathbf Q$ on all its quadratic twists, and every summand outside the original character is finite.

The sequence can be chosen so that every finite prefix $H_t$ admits the following additional conclusion. For a relative density-one set of study primes $p$ there are primes $q\equiv1\bmod p$ with $p\nmid\#E(\mathbf F_q)$, and with $q$ ramified in the new quadratic genus field, such that, for the entire degree-$p^{v_p(q-1)}$ ring class extension $L/K$ of conductor $q$,
$$
 \operatorname{Sel}_{p^\infty}(E/H_tL(\sqrt q))
        =\operatorname{res}\operatorname{Sel}_{p^\infty}(E/L),\qquad
 \Sha(E/H_tL(\sqrt q))[p^\infty]
        =\operatorname{res}\Sha(E/L)[p^\infty].                              \tag{1}
$$
All nontrivial characters of $H_t(\sqrt q)/\mathbf Q$ vanish on this full primary Selmer descent, including the old characters of $H_t$. In fact $E(H_tL(\sqrt q))=E(L)$ as whole Mordell–Weil groups. The same holds for each subextension of $L/K$. One can take $t=t(p)\to\infty$ on a density-one set. The ordinary group on the right side of (1) contains the original rational classes; the theorem gives no corank bound for them. All the results here are unconditional.

## A finite construction for an arbitrary function

A more general prescription explains the choice of $H_\infty$. Given $t\ge1$ and any function $f:\mathbf F_2^t\to\mathbf F_2$ with $f(0)=0$, there are pairwise coprime positive odd squarefree $D_1,\ldots,D_t$, prime to $17$ and independent in $\mathbf Q^\times/\mathbf Q^{\times2}$, such that for every $x=(x_i)$ and $d_x=\prod D_i^{x_i}$,
$$
 \dim_{\mathbf F_2}\big(\operatorname{Sel}_2(E_{34d_x}/\mathbf Q)/
                 (E_{34d_x}(\mathbf Q)[2]\bmod 2E_{34d_x}(\mathbf Q))\big)
                        =2(1-f(x)).                                          \tag{2}
$$
The curves have full rational $2$-torsion and no rational $4$-torsion. The quotient is the pure $2$-Selmer group. Even when (2) prescribes dimension two, its split between rational points and $\Sha[2]$ is left open.

Use a finite graph with terminals $o=17$ and $z=2$ and with no edge $oz$. Assign a distinct odd prime $1\bmod4$ to each other vertex. An edge between odd primes prescribes their mutual Legendre symbol $-1$, and absence of an edge prescribes $+1$. An edge to $z$ prescribes the prime to be $5\bmod8$ and absence prescribes $1\bmod8$. All these assignments are possible successively by CRT and Dirichlet, including any prescribed additional exclusions of finitely many primes. Vertices associated with input bit $i$ give the distinct prime factors of $D_i$. For $x$, retain only the vertices of the selected bits, together with both terminals, retaining the induced edges.

If $A$ is the graph Laplacian on the odd vertices before adding the edges to $z$, over $\mathbf F_2$, and $D_2$ has a $1$ on precisely the neighbors of $z$, then $B=A+D_2$ is the minor of the full Laplacian obtained by deleting $z$. The even Monsky matrix for $34d_x$ is
$$
 \begin{pmatrix}D_2&B\\ B&0\end{pmatrix}.                                    \tag{3}
$$
Indeed all odd vertices are $1\bmod4$ so $D_{-1}=0$ and reciprocity makes $A$ symmetric. We will realize $\dim\ker B=1-f(x)$. If $B$ is invertible (3) is invertible. If $\ker B=\langle v\rangle$, then $v^{\mathsf t}D_2v=\mathbf1^{\mathsf t}D_2v=0$ because $\mathbf1^{\mathsf t}A=0$ and $Bv=0$. Thus $D_2v\in\operatorname{im}B$, and the two equations from (3) give nullity exactly two. This proves (2) from the stated Laplacian calculation. [Das–Saikia, §2, equations (2.1)–(2.3), giving Monsky's descent](https://www.jstage.jst.go.jp/article/kyushujm/78/1/78_119/_pdf/-char/en)

Here is a construction of the graph. Start with a finite ordered set of indices $j$, each carrying a bit label, two fixed values $s_j,e_j\in\{0,1\}$, and any chosen directed edges from smaller to larger indices. Use four distinct prime vertices $a_j,b_j,c_j,h_j$ at each index, all with the same bit label. Put edges $a_jb_j$, $c_jh_j$, and $zc_j$. Join $a_j$ to $o$ if $s_j=1$ and to $z$ if $s_j=0$. Put in $zb_j$ exactly when $e_j=1$. For each directed edge $i\to j$, add the two undirected edges $a_jb_i,a_jh_i$. There are no other edges. Retaining a set of bits retains precisely all their associated four-vertex sets.

Assign $0$ at $z$, and temporarily assign $u$ at $o$. There is a unique assignment on all retained internal vertices with vanishing Laplacian there. To see this using the vertex names also for their values, the row $c_j$ gives $h_j=0$. The row $a_j$, which has even degree, gives in increasing order
$$
 b_j=s_j u+\sum_{i\to j} b_i .
$$
Let $U$ be the corresponding lower unitriangular matrix on surviving indices, so $Ub=su$. The rows $b_j$ then determine the $a_i$ uniquely in reverse order:
$$
 (U^{\mathsf t}a)_j=(1+N_j+e_j)b_j,\qquad N_j=\#\{k:j\to k\}
$$
with $N_j$ taken in the retained graph. The rows $h_j$ finally determine $c_j$. In particular, when $u=0$ the only internal solution is zero.

For $u=1$ the row at $o$ evaluates to $\sum_j s_j(1+a_j)$. By $Ub=s$, the sum $\sum_j s_j$ equals $\sum_j(1+N_j)b_j$, whereas
$$
 \sum_j s_j a_j=b^{\mathsf t}U^{\mathsf t}a
       =\sum_j(1+N_j+e_j)b_j
$$
since $b_j^2=b_j$. Thus the row at $o$ evaluates precisely to $\sum_j e_j b_j$. It follows that $\dim\ker B$ is zero when this value is one and is one when it is zero.

Write $f$ in its algebraic normal form over $\mathbf F_2$, a sum of squarefree nonconstant monomials. For each monomial form a separate directed path whose bit labels are its variables in any fixed order; mark only its first vertex with $s=1$ and only its last with $e=1$. Use no edges between paths. A fully retained path then contributes one to $\sum e_j b_j$, while a path missing any vertex contributes zero. A monomial of degree one has both marks on its single vertex. For any bit not appearing at all, add an isolated index with $s=e=0$ to give that bit a nonempty prime support. This works also for $f=0$. The calculation proves the general prescription.

## A compatible countable sequence and an extra ramified quadratic character

For the function which equals $1$ at every nonzero input, there is a construction with just four primes for each new bit, compatible for all finite prefixes. Use one ordered index per bit, set $s_j=e_j=1$, and insert all directed edges $i\to j$ with $i<j$. After restriction to any nonempty set, the recursion gives $b_j=1$ only at its first index when $u=1$. Thus $\sum e_j b_j=1$. Later choices of primes can realize their prescribed edges to all earlier choices by CRT; no earlier prime or edge changes. Each resulting $D_j=a_j b_j c_j h_j$ is $1\bmod8$ because exactly two of its prime factors are $5\bmod8$. The disjoint prime supports ensure independence, and $H_\infty=\bigcup_t\mathbf Q(\sqrt{D_1},\ldots,\sqrt{D_t})$ has all the claimed elementary field properties.

For every nonzero $x$ formula (2) gives pure $2$-Selmer group zero, rank zero and zero entire $2$-primary $\Sha$. The rank-zero converse of Burungale and Tian for rational CM curves applies even at $2$ of bad reduction, hence the central value is nonzero. Analytic rank zero implies finiteness of the usual $\Sha$ by the rank-zero Gross–Zagier–Kolyvagin theorem for modular elliptic curves, with its standard nonvanishing twist argument. [Burungale–Tian, Annals 203 (2026), Theorem 1.1 and introduction](https://annals.math.princeton.edu/2026/203-1/p01)

Fix a finite prefix and choose an auxiliary prime satisfying
$$
 q\equiv5\bmod8,\qquad (q/17)=-1,\qquad (q/\ell)=1
                 \quad\text{for every prime }\ell\mid D_1\cdots D_t .          \tag{4}
$$
On adjoining $q$ to any selected vertex set, it has exactly the two neighbors $o,z$. Its row now forces $u=0$. All old internal rows therefore have their unique zero solution, even if all bits were absent. The row of $o$ then forces the value at $q$ to be zero. Thus every $E_{34d_xq}$ has pure $2$-Selmer group zero and nonzero central value, including $x=0$. All nontrivial twists of $E$ through $H_t(\sqrt q)$ now have nonzero central value.

## Exact point groups and the usual group at the infinite field

For a finite prefix $H$, the character decomposition gives equal rational Mordell–Weil ranks for $E/H$ and $E/\mathbf Q$. Over $KH$, the additional twists by $-1$ give the same rational models, so the rank over $KH$ equals the one over $K$. Any odd-primary torsion point over one of these fields is in the direct decomposition by quadratic characters over $\mathbf Q$, since the group order is prime to the torsion order. All the rational congruent-number twists have rational torsion $E[2]$, so all this odd torsion vanishes. For the familiar rational torsion assertion one can also reduce at good primes $3\bmod4$ with trace zero in appropriate residue classes to exclude odd torsion, and use the rational halving criterion on the three $2$-torsion points for squarefree $n=34d$.

For $F=\mathbf Q$ or $K$, every nontrivial quadratic intermediate field of $FH/F$ ramifies at a prime over the support of at least one of the selected $D_j$. Indeed their prime supports are disjoint and that support has odd valuation in the squareclass defining the intermediate field. The same applies after adjoining $\sqrt q$ if (4) holds. Hence these multiquadratic fields intersect every extension unramified outside $2,17$ trivially over $F$: any nontrivial intersection would contain a quadratic intermediate field. In particular there is no new $2^m$-torsion for any $m$, since the division fields of a good-reduction curve are unramified away from primes of bad reduction and the coefficient prime.

For $P\in E(FH)$, equal ranks show that $\sigma P-P$ is torsion for each $\sigma\in\operatorname{Gal}(FH/F)$. All torsion is fixed by the preceding arguments. The map $\sigma\mapsto\sigma P-P$ is then a homomorphism from an exponent-two group. It follows that $2P\in E(F)$. For any $R\in E(F)$ the splitting field of $[2]^{-1}R$ is unramified outside $2,17$. At all other finite primes $E$ has good reduction, $R$ extends over the integers by properness, and multiplication by two on the resulting abelian scheme is finite étale. Applying the same intersection argument puts $P$ in $E(F)$. Taking the union proves the exact point equalities. They hold for $H_t(\sqrt q)$ as well, since (4) gives the required rank and disjoint ramification supports.

For any odd prime $p$ and finite prefix $H$, the usual local and global restriction–corestriction maps, with the integral quadratic idempotents, give
$$
 \Sha(E/H)[p^\infty]=\bigoplus_{\chi\in\widehat{\operatorname{Gal}(H/\mathbf Q)}}
           \Sha(E^\chi/\mathbf Q)[p^\infty].                                 \tag{5}
$$
Under further restriction, each old component goes to the same old component, with no kernel. A compatible collection of square roots realizes the twist identifications; signs in these identifications do not affect the summands or restriction. Equation (5) passes to the direct sum over all finite characters at $H_\infty$. To see that this computes the ordinary everywhere locally trivial group over the infinite field, a continuous Weil–Châtelet class descends to a finite layer, and a $p$-power torsion relation on it is valid after passing to a sufficiently large finite layer. Every completion of $H_\infty$ comes from a finite local elementary abelian $2$-extension, since the squareclass group of any $\mathbf Q_\ell$ is finite. Local restrictions of $p$-primary classes to these fields are injective by corestriction. Thus local triviality at the infinite field already implies local triviality for the descended primary class at every place of its finite field of definition. Conversely locally trivial classes restrict to locally trivial classes. The direct sum of the nontrivial-character groups has no divisible subgroup since its projections are finite. This proves the asserted identification on maximal divisible subgroups for every odd $p$ on the same infinite field.

## The complete Selmer group and all the points in the tame tower

Fix $t$ and its four-prime blocks. Use the Bombieri–Vinogradov count in [R2578](R2578-a-simultaneous-zero-genus-component-over-growing-tame-fields-for-a-density-one-set-of-study-primes.md) with one reduced residue modulo $8\cdot17\prod D_i$ satisfying (4). For all but $O_{t,A}(P/\log^A P)$ study primes in $P<p\le2P$, it gives $\gg_t X/(p\log X)$ primes $q\in[X,2X]$ with $q\equiv1\bmod p$, where $X=P^{2+\eta}$ and $\eta>0$ is sufficiently small. We can discard, for each $p$, the $q$ at which any of the finitely many curves $E_{34d_x}$ has $p$ dividing its reduction order. Indeed the argument actually excludes the two Gaussian classes $\alpha\equiv\pm1\bmod p\mathbf Z[i]$ for the Frobenius of $E$, with the same bound $O(1+\sqrt X/p+X/p^2)$ per class. Each unramified quadratic twist has Frobenius $\pm\alpha$ at $q$. The discard is negligible compared with the count for each good $p$. Primes dividing $2\cdot17\prod D_i$ can be excluded throughout.

All old nontrivial twists have finite full $\Sha$ and rank zero. Hence for the fixed $t$, outside a finite set of $p$, their full usual $p$-primary Selmer groups over $K$ are zero, by the two sign components over $\mathbf Q$ (twisting by $-1$ gives the same model). For the $2^t$ twists involving $q$, use the square and subconvexity argument from R2578: Tunnell gives a fixed rational multiple of a nonzero integral square for $L(E_{34d_xq},1)/\Omega_{34d_xq}$, and Blomer–Harcos bounds that square by $O_t(q^{1-\delta})$ for some fixed $\delta>0$. Choose $(2+\eta)(1-\delta)<2$. Every such integer square root has absolute value strictly between $0$ and $p$ for sufficiently large $P$. Rubin's rank-zero CM formula for the $p$-part over $K$ therefore gives zero ordinary $p^\infty$-Selmer groups over $K$ for all these twists too. The Tamagawa numbers, model and period factors, and torsion factors at $p>7$ are units exactly as in R2578; each twist has either two equal rational central-value factors or the corresponding $\pi,\bar\pi$ components in the split case. [Tunnell, Inventiones 72 (1983), §3](https://doi.org/10.1007/BF01389327), [Blomer–Harcos, Theorem 1](https://arxiv.org/abs/0904.2429), and [Rubin, introduction and §12](https://swc-math.github.io/aws/1999/99RubinCM.pdf)

Forward descent to a finite $p$-extension $J/K$ unramified outside the primes over $q$ is valid for all the nontrivial twists, for two different local reasons at those primes. For twists involving $q$ the ramified quadratic sign gives $H^0(K_w,C[p])=0$. For old twists $C$, good reduction and the excluded Frobenius classes give $H^0(K_w,C[p])=0$ as well, since $w\mid q$ is split over $\mathbf Q$. In both instances self-duality and the local Euler characteristic give $H^1(K_w,C[p])=0$ downstairs. Over $K$, $C(K)[p]=0$ from the inertia sign at $17$ for $p>17$. It remains zero in $J$ by the invariants property of finite $p$-groups. Invariance, inflation–restriction, and descent of the local conditions now give
$$
 \operatorname{Sel}_p(C/J)^{\operatorname{Gal}(J/K)}=\operatorname{res}\operatorname{Sel}_p(C/K)=0 .
$$
In detail, outside $p,q$ the unramified extension preserves inertia and the Kummer condition is the unramified one, including at the potentially good bad primes whose component groups have orders at most $4$. At $p$ local descent follows from the surjectivity of the point norm in a good-reduction unramified extension, by Lang on the reduction, the residue trace and successive approximation on the formal group, then local Tate duality. These are all the places. Nonzero residual $p$-group modules have nonzero invariants, so $\operatorname{Sel}_p(C/J)=0$, and thus the entire usual $p^\infty$-Selmer group vanishes. Apply this with $J=L$ or a subextension. The characteristic-zero Mordell–Weil ranks of these twists over $L$ are all zero. Since $[L:K]$ is odd, all $2^{t+1}$ independent characters of $H_t(\sqrt q)$ persist over $L$. Their integral decomposition for the usual groups at odd $p$ proves (1).

For exact Mordell–Weil descent put $B_0=H_tL(\sqrt q)$. Every nontrivial quadratic subfield of $B_0/L$ ramifies somewhere outside $2,17$. A prime in the squarefree defining product has odd valuation after extension to $L$, as $L/K$ has odd degree and the rational prime splits in $K$. Thus again there is no new $2$-primary torsion on $E$. There is no new odd-primary torsion either. In an odd-primary quadratic decomposition over $L$, a nontrivial twist $C$ is the ramified quadratic twist of a good curve both over the places at $17$ and at some other odd prime dividing its twisting squareclass. This second prime exists because the character is nontrivial. The ramified sign survives over $L$ since any ramification index there is odd. For each odd torsion prime $\ell$, take the sign at a residue characteristic different from $\ell$, using one of the two places. It acts as $-1$ on $C[\ell]$, so $C(L)[\ell]=0$. This proves equality of the torsion groups. With ranks equal, the homomorphism $\sigma\mapsto\sigma P-P$ and the unramified half-point field argument over $L$ give $E(B_0)=E(L)$. All the same arguments apply to every sublayer of $L/K$.

For growing $t$, choose dyadic thresholds after which the exceptional fraction for prefix $t$ is at most $1/t$ and its finitely many exceptions from old twist orders have been passed. The resulting diagonal sequence yields (1) with $t(p)\to\infty$ on a density-one set, with no prescribed growth rate. The canonical positive original summand in (1) still carries every old ordinary divisible class. Its finiteness at infinitely many distinct $p$ remains unresolved.
