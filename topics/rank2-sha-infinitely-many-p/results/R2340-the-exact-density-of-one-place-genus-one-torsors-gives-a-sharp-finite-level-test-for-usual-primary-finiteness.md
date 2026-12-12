# R2340 — The exact density of one-place genus-one torsors gives a sharp finite-level test for usual primary finiteness

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-density-of-one-place-genus-one-torsors-gives-a-sharp-finite-level-test-for-usual-primary-finiteness.md)。以下保留全部证明正文。

# The exact density of one-place genus-one torsors gives a sharp finite-level test for usual primary finiteness

Let $E/\mathbf Q$ be a fixed elliptic curve of Mordell–Weil rank $r$, with free generators $P_1,\ldots,P_r$ modulo torsion, and take a sufficiently large odd prime $p$. Put $n=p^e$, $R=\mathbf Z/n$, $V=E[n]$ and
$$
                  M_e=\mathbf Q(V,n^{-1}P_1,\ldots,n^{-1}P_r).
$$
For the proofs at all $e$ assume that the image on $V$ contains a central scalar different from $1$ modulo $p$ and that its $R$-group algebra on $V$ is $M_2(R)$. These hypotheses hold for every sufficiently large $p$ for the fixed non-CM curve $389\mathrm a1$, and also for every sufficiently large $p$ of a fixed CM elliptic curve over $\mathbf Q$, as explained below. Finite exclusions also remove the primes of rational torsion.

Among good rational primes $\ell\ne p$ splitting completely in $M_e$, let $D_e$ be the relative natural density of the following property: there exists a genus-one torsor for $E$ over $\mathbf Q$ of global period $n$, with local period $n$ at $\ell$ and a point at **every other completion**. Its index is automatically $n$. The torsor is allowed to depend on $\ell$. Write $A_e=\Sha(E/\mathbf Q)[p^e]$ for the usual group. Then
$$
 D_e=\frac{1+(1+p^{-1})\displaystyle\sum_{j=1}^e
                   p^j\big(|A_e[p^j]|-|A_e[p^{j-1}]|\big)}
                 {|A_e|^2}.                                           \tag{1}
$$
If the property is strengthened to require realization of two local directions forming an $R$-basis of $H^1(\mathbf Q_\ell,E)[n]$ by two such global torsors with that one exceptional place, its exact relative density is
$$
                              H_e=|A_e|^{-2}.                          \tag{2}
$$

For $E=389\mathrm a1$ with rank two and sign $+1$, put
$$
                C_p=\frac{(p+1)^2}{p^2+p+1},\qquad
                B_{p,e}=C_p p^{-e}+(1-C_p)p^{-4e}.
$$
The following is an equivalence at each sufficiently large fixed $p$:
$$
          \Sha(E/\mathbf Q)[p^\infty]\ \hbox{is finite}
                       \quad\Longleftrightarrow\quad
                     D_e>B_{p,e}\quad\hbox{for some }e\ge1.           \tag{3}
$$
More generally (3) holds whenever the known parity of the $p^\infty$-Selmer corank equals the parity of the known Mordell–Weil rank. In particular at $e=1$ a strictly greater relative density than
$$
                             p^{-1}+p^{-2}-p^{-3}                      \tag{4}
$$
suffices. This is a criterion using the existence of even **one** primitive local direction per counted prime. The right side is the exact extremal density compatible with two divisible extra directions and no additional finite obstruction.

## Localization at a single place

Let $S_e=\operatorname{Sel}_n(E/\mathbf Q)$ be the ordinary Selmer group. At a selected split prime put $L_\ell=H^1(\mathbf Q_\ell,E)[n]\simeq R^2$. The equality uses local Tate duality, good reduction, and full $E[n]$ in the finite residue field. Define $L_\ell^{\mathrm{gl}}$ as the subgroup of $L_\ell$ realized by global $n$-torsion Weil–Châtelet classes trivial away from $\ell$. The ordinary local Kummer condition is self-dual, and at $\ell$ it is exactly the unramified subgroup. The finite-module change-of-Selmer-conditions sequence relaxing just $\ell$ gives exactly
$$
           L_\ell^{\mathrm{gl}}=
              \operatorname{ann}\big(\operatorname{loc}_\ell S_e\big)
               \quad\text{under the perfect local pairing}.           \tag{5}
$$
For detail a local singular class is the image modulo the Kummer subgroup of a local $V$-cocycle. It admits a global $V$-lift with all other ordinary conditions exactly when its pairings with the old dual Selmer group sum to zero, which is just the indicated annihilation at $\ell$. A global Weil–Châtelet class killed by $n$ has a $V$-lift by the Kummer sequence; if it is locally trivial away from $\ell$, any such lift satisfies the ordinary conditions there. This proves both directions of (5). See [J. S. Milne, *Arithmetic Duality Theorems*, I, §§4–5](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf).

A primitive element of $L_\ell^{\mathrm{gl}}$ yields a global class with period $n$ since it has that local order. Given any $V$-lift of the class, its degree-$n$ theta obstruction vanishes away from $\ell$ because there the torsor has a point; Brauer reciprocity forces it to vanish at $\ell$ as well. Its rational degree-$n$ divisor hence proves the index assertion. Equivalently this is the one-place period–index result for Kolyvagin classes in [P. Clark, *There are genus one curves of every index over every number field*](https://arxiv.org/abs/math/0411413). The result does not require finding a Kolyvagin system.

## Conditional Frobenius distribution for the entire finite Selmer module

Put $K_e=\mathbf Q(V)$. For a finite list of cocycle representatives of all of $S_e$, their simultaneous restrictions to $G_{K_e}$ are homomorphisms. Their value at an element of $G_{K_e}$ is canonical on cohomology classes (all coboundaries are zero there), and the joint values form a subgroup
$$
                         X\subset \operatorname{Hom}_R(S_e,V).
$$
The finite field cut out by this evaluation is Galois over $\mathbf Q$. Conjugation by the linear group on the values makes $X$ stable under its entire matrix algebra, as in [R2336](../notes/2026-12-12-the-same-exceptional-primes-and-local-periods-realize-every-detection-thickness-including-zero.md). Under a basis of $V$, applying each matrix unit shows $X=U\oplus U$ for a submodule $U\subset S_e^\vee$, where $S_e^\vee=\operatorname{Hom}_R(S_e,R)$. Its annihilator in $S_e$ is zero: a class killed by $X$ restricts to zero over $K_e$, and the kernel of restriction is zero by the assumed central scalar and inflation–restriction. The evaluation pairing on a finite $R$-module and its dual is perfect (identify $R$ with the order-$n$ subgroup of $\mathbf Q/\mathbf Z$). A proper subgroup of the dual would have nonzero annihilator. Hence
$$
                         X=\operatorname{Hom}_R(S_e,V).               \tag{6}
$$
This includes invariant factors smaller than $n$.

To split $M_e$ imposes zero evaluations on the Mordell–Weil Kummer subgroup. In the finite extension in (6) above $M_e$ the full remaining translation group is exactly
$$
                  \operatorname{Hom}_R(A_e,V)\simeq
                                    A_e^\vee\oplus A_e^\vee.
$$
Chebotarev, conditioned on splitting $M_e$, assigns uniform counting measure on this finite group to invariant events. Indeed conjugacy classes of absolute Frobenius are weighted by their cardinalities, and the event and the subgroup are conjugation-stable. The two rows of a representative evaluation matrix may thus be counted as independent uniform $u,v\in A_e^\vee$. By unramified evaluation the image of $S_e$ at $\ell$ is the image of this map from $A_e$ to $V$. The local marked points have value zero since $\ell$ splits their division fibers.

Through a dual basis, (5) is exactly the group of solutions in $R^2$ to
$$
                               a u+b v=0.
$$
There exists a primitive solution if and only if the subgroup of $A_e^\vee$ generated by $u,v$ is cyclic, including the zero subgroup. Indeed a unit coefficient expresses one generator as a multiple of the other. Conversely in a nontrivial cyclic $p$-group at least one of a generating pair is a generator. Two solutions spanning $R^2$ exist exactly when $u=v=0$, proving (2).

For every $j\ge1$ the number of cyclic subgroups of $A_e^\vee$ of order $p^j$ is
$$
       \frac{|A_e[p^j]|-|A_e[p^{j-1}]|}{p^j-p^{j-1}},
$$
by counting generators. In each cyclic subgroup of that order exactly $p^{2j}-p^{2j-2}$ ordered pairs generate. Add the single zero pair and divide by $|A_e|^2$. Cancelling the factors gives (1).

## The sharp cutoff and its scope

The $p$-primary ordinary group is cofinitely generated, hence is a sum of $(\mathbf Q_p/\mathbf Z_p)^s$ and a finite group for some $s\ge0$. If $s\ge2$, then $A_e^\vee$ surjects onto $R^2$. A cyclic pair remains cyclic under a quotient, so $D_e$ is at most the probability for $R^2$ itself. Substituting $|A_e[p^j]|=p^{2j}$ in (1) and summing its geometric progression yields exactly $B_{p,e}$. At $e=1$ this is (4), the probability that a uniform $2$-by-$2$ matrix over $\mathbf F_p$ has determinant zero. At every $e$ the bound is attained by the abstract module $A_e=R^2$. This extremality is algebraic and makes no assertion that such a usual group occurs for the curve.

For $E=389\mathrm a1$ the root number is $+1$ and the Mordell–Weil rank is two. The $p$-parity theorem over $\mathbf Q$ implies that $s$ is even. Thus if the ordinary $p$-primary group is infinite, $s\ge2$ and all the inequalities $D_e\le B_{p,e}$ hold. If it is finite, $A_e$ eventually stabilizes, the cyclic-pair probability is a fixed positive number, and $B_{p,e}\to0$. This proves (3). The same reasoning applies to a fixed rank-two CM candidate with root number $+1$. See [T. and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010)](https://annals.math.princeton.edu/2010/172-1/p11).

The rate can also be read without parity. If $s\ge1$ and the finite part has order $f$, then $|A_e|=f p^{se}$ for all large $e$. In (1) the large-$j$ summands use $|A_e[p^j]|=f p^{sj}$. Summing the resulting geometric series and treating the finitely many smaller $j$ as an $e$-independent numerator gives
$$
            D_e\sim \frac{(1+p^{-1})(1-p^{-s})}
                              {f(1-p^{-(s+1)})}\ p^{-(s-1)e}.
$$
In particular one primitive direction cannot asymptotically separate $s=0$ from $s=1$ merely by positivity of a limiting density. For the two-direction statistic (2), the eventual ratio $H_{e+1}/H_e=p^{-2s}$ distinguishes all coranks without parity.

The representation assumptions used in (6) hold for a fixed non-CM elliptic curve over $\mathbf Q$ at every sufficiently large $p$ by the open image theorem. For a fixed CM curve over $\mathbf Q$, work first over its CM field. The CM open-image theorem gives an open subgroup of the adelic units of the CM order; at all sufficiently large $p$ its projection contains all units of the local order, and the primes ramified in the CM order can be discarded. The rational image also contains complex conjugation, acting by the other field automorphism. In the split case the Cartan units span the diagonal algebra modulo $p$ and conjugation interchanges the two lines. In the inert case the field $\mathbf F_{p^2}$ and its Frobenius semilinear involution span the full $\mathbf F_p$-endomorphism algebra (the endomorphisms $x\mapsto a x+b x^p$ run through all of it). Any scalar unit from the Cartan is central, and Nakayama lifts the full matrix algebra to $R$. This verifies the stated CM application. For the open subgroup assertion see [D. Lombardo, *Bounds for Serre's open image theorem for elliptic curves over number fields*](https://arxiv.org/abs/1403.3813) for the non-CM setting and [the same author's *Galois representations attached to abelian varieties of CM type*, Theorem 6.6](https://smf.emath.fr/system/files/2017-08/smf_bull_145_469-501.pdf) for the CM setting.

## One auxiliary field costs at least $n^2$ in the infinite case

There is a stronger test when the one-place torsors can be produced by a fixed auxiliary splitting condition at a chosen level. Let $L/M_e$ be finite, possibly nonnormal. Suppose that every good rational prime outside finitely many which splits $M_e$ and has **at least one degree-one prime in $L$ over $\mathbf Q$** admits the primitive one-place torsor. If (as for $389\mathrm a1$) a positive $p$-corank is at least two, then
$$
                         [L:M_e]<n^2
                 \quad\Longrightarrow\quad
                         \Sha(E/\mathbf Q)[p^\infty]\ \text{finite}.   \tag{7}
$$
This improves the degree scale available from the mere density of the primes having a fixed point. If all primes *splitting completely* in a nonnormal $L$ are used instead, apply the assertion to the corresponding normal closure, with its degree.

To prove (7), assume there are two independent divisible directions. Project the two uniform rows to a quotient $A_e^\vee\twoheadrightarrow R^2$. The full translation group over $M_e$ projects onto $M_2(R)$. Let $H$ denote the image of $G_L$ in this additive matrix group. Its index divides $[L:M_e]$ by the subgroup-index formula. Every element of $H$ has a representative fixing $L$; in a Galois closure including the evaluation field, its Frobenius conjugacy class gives good rational primes split in $M_e$ with a degree-one place in $L$. By the hypothesis and (5) each element of $H$ has a primitive relation between its two projected rows. In particular their row subgroup is cyclic at the original thickness.

Filter $H$ by intersection with $p^jM_2(R)$. In the $j$-th graded image over $\mathbf F_p$, $0\le j<e$, all matrices have rank at most one. A matrix with invertible leading coefficient would give a matrix $p^j B$ with $B$ invertible over $R$, whose row subgroup is $p^jR^2$ and needs two generators. A linear space of singular $2$-by-$2$ matrices over $\mathbf F_p$ has dimension at most two. For a direct proof put a nonzero rank-one member in the form $E_{11}$. The determinant of each $X+tE_{11}$ vanishes for all $t$, so $X_{22}=0$ and $X_{12}X_{21}=0$ for every $X$. A vector space cannot be the union of two proper subspaces, whence all the $X_{12}$ vanish or all the $X_{21}$ vanish. This proves the dimension bound. It follows that $|H|\le p^{2e}$ and $[M_2(R):H]\ge n^2$, as asserted. Equality in the matrix bound is attained by either a fixed row relation or a common rank-one row target.

For an auxiliary field $L$ Galois over $\mathbf Q$ there is also an exact least degree at each finite level, without a parity assumption:
$$
                 \min [L:M_e]=\big(|A_e|/\exp A_e\big)^2              \tag{8}
$$
among such splitting-field conditions, with $\exp(0)=1$. Indeed the image of $G_L$ in the full translation group $(A_e^\vee)^2$ is stable under the full matrix algebra, hence equals $U^2$ for a subgroup $U\subset A_e^\vee$. Every pair from $U$ generates a cyclic group precisely when $U$ is cyclic, giving $|U|\le\exp A_e$. This bounds the index by (8) from below. Conversely choose a cyclic subgroup of maximum order. The subgroup $U^2$ of the translation group is normal in the full arithmetic group, since conjugation on the two rows is by the linear Galois image and translations commute. Its fixed field in the full Selmer evaluation field gives equality. This existential choice uses the Selmer field: an independently constructed field satisfying the low-degree bound in (7) is the arithmetic input still needed.

The marked split set is itself thin as $p,e$ grow; (1)–(4) are densities **relative to that set** at each fixed $p,e$. The sparse-support constructions of [P. Clark and S. Sharif, *Period, index and potential Sha*](https://arxiv.org/abs/0811.3019) establish existence statements for prescribed period and index, including results with at most two local exceptions under their rational-torsion hypotheses. Such existence does not supply a relative lower bound exceeding (3). Even a positive Chebotarev density at each fixed $e$ may tend to zero at the indicated rate. Producing a lower bound above the cutoff for infinitely many distinct $p$ would prove the original existence goal with the specified fixed curve.
