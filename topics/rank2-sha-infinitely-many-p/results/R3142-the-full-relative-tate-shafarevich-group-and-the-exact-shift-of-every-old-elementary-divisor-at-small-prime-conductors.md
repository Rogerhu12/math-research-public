# R3142 — The full relative Tate–Shafarevich group and the exact shift of every old elementary divisor at small prime conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-full-relative-tate-shafarevich-group-and-the-exact-shift-of-every-old-elementary-divisor-at-small-prime-conductors.md)。以下保留全部证明正文。

# The full relative Tate–Shafarevich group and the exact shift of every old elementary divisor at small prime conductors

Fix a non-CM elliptic curve $E/\mathbf Q$. Write $S_L=\operatorname{Sel}_{p^\infty}(E/L)$ and $A_L=\Sha(E/L)[p^\infty]$, with the usual local Kummer conditions. Write $D(A)$ for the maximal divisible subgroup and $A^{\rm red}=A/D(A)$. Take sufficiently large odd primes $p$, allowing good ordinary and supersingular reduction, and a prime $q\ne p$ of good reduction with $q\equiv1\bmod p$. Let $K$ be the degree-$p$ subfield of $\mathbf Q(\mu_q)$, and assume
$$
                      p\nmid\#E(\mathbf F_q).                         \tag{1}
$$
For $G=\langle g\rangle=\operatorname{Gal}(K/\mathbf Q)$ put $t=g-1$, $N=1+g+\cdots+g^{p-1}$, and $M=S_K^\vee$. For any faithful character $\chi$ of $G$ put $\mathcal O=\mathbf Z_p[\zeta_p]$, $\pi=\zeta_p-1$ and
$$
               \ell=\operatorname{length}_{\mathcal O}(M/NM).
$$
This is the length of the integral tensor specialization at $\chi$, allowing infinite length. Let $c=\operatorname{corank}_{\mathbf Z_p}S_{\mathbf Q}$ and $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$.

Suppose the primitive algebraic central value at $\chi$ is nonzero and $\ell<p-1$. One sufficient condition for the latter is the upper bound on its uniformizer valuation in [R3138](../notes/2026-12-13-a-half-linear-bound-on-the-entire-original-residual-selmer-dimension-from-the-first-tame-character-at-small-prime-conductors.md) being strictly less than $p-1$. Then all of the following hold.

1. As endomorphisms of $M$, $S_K$ and $A_K$, the group trace $N$ equals multiplication by $p$. One has $\operatorname{res} A_{\mathbf Q}=p A_K$ and $\operatorname{res} S_{\mathbf Q}=p S_K$, and restriction identifies both old groups with the indicated subgroups. Moreover $\operatorname{cor}:A_K\to A_{\mathbf Q}$ is surjective, and $\operatorname{cor} y=x$ is equivalent to $p y=\operatorname{res}x$.
2. The entire relative usual Tate–Shafarevich group $A_K/\operatorname{res} A_{\mathbf Q}$ is elementary abelian of dimension $\ell-c$. The two maximal divisible subgroups are identified by restriction. If $A_{\mathbf Q}^{\rm red}$ has cyclic elementary divisors $p^{e_1},\ldots,p^{e_f}$, the elementary divisors of $A_K^{\rm red}$ are **exactly**
$$
                   p^{e_1+1},\ldots,p^{e_f+1},
                   \quad \underbrace{p,\ldots,p}_{\ell-s}.            \tag{2}
$$
Here $\ell-s$ is nonnegative and even. No finiteness of $A_{\mathbf Q}$ or $A_K$ is assumed.
3. The faithful specialization itself is $M/pM$ with its natural group action. In particular
$$
      \dim_{\mathbf F_p}\operatorname{Sel}_p(E/K)=\ell
                      \ \le\ v_\pi L_{\rm alg}(E,\chi,1).            \tag{3}
$$
When the integral Fitting equality of [R2721](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md) applies, the last inequality is equality. The equality on the left uses no ordinary or nonanomalous hypothesis on $p$.

For every $0<\epsilon<1/2$, using the prime-predecessor distribution input stated in R3138, a set of $p$ of positive lower logarithmic density among primes has such a witness $q$ with
$$
                    \ell\le(1/2+\epsilon)(p-1).                      \tag{4}
$$
More strongly, each such $p$ can have at least $p^\kappa$ distinct prime conductors as witnesses, for some $\kappa=\kappa(\epsilon)>0$. The assertions hold simultaneously for a prescribed finite list of non-CM curves, on the same primes and the same fields. Previously fixed rational primes can be required inert in each witness field. The conductor selection uses no basis or dimension of the original Selmer group.

## Usual descent, including the place above the coefficient prime

Take $p$ sufficiently large for the residual representation to have image containing $\mathrm{SL}_2(\mathbf F_p)$, for good reduction at $p$, and for $p$ to miss the orders of the geometric component groups at the fixed bad places. Since $K/\mathbf Q$ is abelian and the natural residual module is irreducible, $E(K)[p^\infty]=0$: if the $G_K$-fixed space were nonzero, the whole representation would factor through $G$. Global restriction on $H^1(-,E[p^\infty])$ therefore identifies the base group with the invariants.

At each unramified nonsplit finite place, the local norm is surjective on the identity component of the Néron model. On formal congruence quotients the norm induces the trace of the residue-field extension on the additive tangent space. This trace is onto, including at residue characteristic $p$. Successive approximation proves surjectivity on the entire formal subgroup. On the connected commutative special fiber, Lang's theorem gives vanishing $H^1$ of the finite cyclic residue-field group on the finite extension's rational points by inflation–restriction; its degree-zero Tate cohomology also vanishes since the module is finite. This is norm-surjectivity on the connected reduction. Unramified base change preserves the Néron model. The remaining component quotient has order prime to $p$ at every bad place by choice of $p$, and is trivial at good places. The full norm contains $p$ times the base group, so the component part creates no obstruction. At the unique ramified place $q$, the formal group is uniquely $p$-divisible and (1) gives the same divisibility on the finite reduction. Multiplication by $p$ is surjective on $E(\mathbf Q_q)$, which therefore lies in the local norm. The real places split. Local Tate duality now gives injectivity on all local Weil–Châtelet $p$-primary groups. In the local Kummer squares this proves
$$
            \operatorname{res}: S_{\mathbf Q}\simeq S_K^G,
                    \qquad M/tM\simeq S_{\mathbf Q}^\vee.             \tag{5}
$$

Nonvanishing of the faithful Fitting specialization gives $\ell<\infty$ by [Bullach–Honnor, Theorem (1.4)(b)](https://dominikbullach.github.io/MazurTate.pdf), as in R3138. The nontrivial rational representation of $C_p$ cannot then occur in $M\otimes\mathbf Q_p$. Thus $G$ acts trivially there and (5) gives rational dimension $c$ upstairs. The same holds for the rational Mordell–Weil representation by the Kummer sequence. The inclusion $E(\mathbf Q)\subset E(K)$ is $p$-saturated: if $pP$ is rational, all $gP-P$ lie in $E(K)[p]=0$. The rank equality therefore makes the map on $E(-)\otimes\mathbf Q_p/\mathbf Z_p$ an isomorphism. Together with (5), the Kummer diagram gives injections on $S$ and on $A$. Both base and upstairs divisible subgroups of $S$ have corank $c$, and both those of $A$ have corank $c-\operatorname{rank}E(\mathbf Q)$. An injection between two divisible groups $(\mathbf Q_p/\mathbf Z_p)^d$ of the same finite corank is onto, by duality and finite generation over $\mathbf Z_p$. Consequently restriction identifies the divisible subgroups and injects $A_{\mathbf Q}^{\rm red}$ into $A_K^{\rm red}$.

The Cassels–Tate pairings on the two finite reduced groups are perfect. Corestriction there is adjoint to restriction, hence is surjective. For the adjointness see [Fisher, *The Cassels–Tate pairing and the Platonic solids*, Proposition 2.16](https://www.dpmms.cam.ac.uk/~taf1000/papers/ctp.pdf) or [Morgan–Smith, Corollary 4.9](https://doi.org/10.1007/s40993-024-00545-2). Corestriction on the divisible parts is surjective because corestriction after restriction equals $p$. The reduced and divisible statements together give surjectivity on $A$; the same argument using the Kummer point groups gives surjectivity on $S$.

## The trace computation and the full elementary divisors

Let $0\le\ell<p-1$. Since the residue field of $\mathcal O$ is $\mathbf F_p$ and $p$ is a unit times $\pi^{p-1}$, $p(M/NM)=0$. Multiplying by $t$ gives $ptM=0$ from $tN=0$. The map $M/NM\to tM$, $x\mapsto tx$, is surjective; its target has $\mathbf F_p[t]$-length at most $\ell$ and $t^\ell(tM)=0$. In particular $t^{p-1}M=0$ since $\ell\le p-2$. The exact identity in $\mathbf Z_p[C_p]$
$$
                 N=p+\binom{p}{2}t+\cdots+\binom{p}{p-1}t^{p-2}
                         +t^{p-1}
$$
now gives $N=p$ on all of $M$. The trace is invariant under $g\mapsto g^{-1}$, so $N=p$ on its discrete dual and on the Kummer quotient as well. Since $\operatorname{res}\operatorname{cor}=N$ and corestriction is surjective, this proves the first assertion.

In particular $M/NM=M/pM$, so its length is the dimension of $M/pM$ over $\mathbf F_p$. The dual of the latter is $S_K[p]=\operatorname{Sel}_p(E/K)$ since $E(K)[p^\infty]=0$. Faithful Fitting membership gives the right inequality in (3). Because $pA_K=\operatorname{res}A_{\mathbf Q}$ and $D(A_K)=\operatorname{res}D(A_{\mathbf Q})$, we have a specified isomorphism
$$
                       p A_K^{\rm red}\simeq A_{\mathbf Q}^{\rm red}.
$$
Also $\dim_{\mathbf F_p}A_K^{\rm red}/p A_K^{\rm red}=\ell-c$. Indeed the Kummer point part and the maximal divisible part of $A_K$ have total corank $c$ in $S_K$, and the Kummer point part is divisible. The corresponding base dimension is $s-c=f$. Multiplication by $p$ shortens each nontrivial cyclic elementary divisor by one exponent and kills the order-$p$ ones. It follows that the multiset is exactly (2). Both reduced groups have square order by the perfect alternating Cassels–Tate pairing, with even multiplicities of each elementary divisor. This gives the indicated parity without invoking a parity conjecture.

## Many independent small prime conductors for the same coefficient prime

For each fixed $7/8<a<b<1$ sufficiently close to $1$ as in R3138, take primes $X/2<q\le X$ with $(q-1)^a<p=P^+(q-1)<(q-1)^b$. The horizontal input is [*The Poisson–Dirichlet law for prime predecessors*, Theorem 1.1, September 2026 preprint](https://github.com/openai/math/tree/main/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026). It supplies $\gg_{a,b}X/\log X$ such primes. The finite-pair calculations above are independent of this input. R3138 and [Chinta, Theorem 3](https://doi.org/10.1515/crll.2002.021) give nonvanishing for every faithful twist and the rightmost bound (4). The finitely many desired inertness conditions discard $o(X/\log X)$ possibilities, by the product of $l^j-1$ argument there.

The trace value $a_q(E)=2$ occurs on a density-zero set of $q$ for each fixed non-CM curve. For example, the open image and Chebotarev at a fixed large auxiliary prime give this by letting the congruence precision tend to infinity: the trace-two locus has Haar measure zero in the open image. Since $p\gg X^a$ and $|a_q|\le2\sqrt q$, for large $X$ the excluded trace is the only possible $a_q\equiv2\bmod p$. Thus (1) holds simultaneously throughout the remaining positive proportion.

Choose $0<\delta<1-b$. All study primes $p\le X^b$ supporting fewer than $X^{1-b-\delta}$ retained conductors in this window account for at most $X^{1-\delta}$ conductors, so may be removed. The Brun–Titchmarsh bound $\pi(X;p,1)\ll_b X/(p\log X)$ gives a positive lower bound on the sum of $1/p$ over the remaining $p$ in $((X/3)^a,X^b)$. Applying this to disjoint windows with $\log X_j=B^j$, $B>b/a$, gives positive lower logarithmic density. Each retained $p$ admits at least $p^{(1-b-\delta)/b}$ of the stated conductors (and hence the claimed exponent $\kappa$). Their degree-$p$ subfields are jointly linearly disjoint since the prime conductors are distinct. No assertion about their joint $p$-Selmer dimension is required.

[The prescribed cyclic-block construction, R3130](../notes/2026-12-13-prescribing-every-new-finite-tate-shafarevich-elementary-divisor-in-a-point-stable-cyclic-block-with-trivial-galois-action.md), and [its central-value computation, R3134](../notes/2026-12-13-exact-character-valuations-for-prescribed-finite-primary-growth-on-one-abelian-field-with-the-original-mordell-weil-group.md), control carefully constructed conductors using original Selmer data. Here a single independent prime conductor of small relative size forces the trace identity on every usual element. It determines all exponents above one and bounds the remaining multiplicity. The estimate allows positive original divisible corank; the required assertion about its vanishing at infinitely many primes remains open.
