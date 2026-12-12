# R2360 — One rational place simultaneously tests distinct study primes and fixed CM twists without a degree loss

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-place-simultaneously-tests-distinct-study-primes-and-fixed-cm-twists-without-a-degree-loss.md)。以下保留全部证明正文。

# One rational place simultaneously tests distinct study primes and fixed CM twists without a degree loss

Let $E_1,\ldots,E_d$ be fixed elliptic curves over $\mathbf Q$ with CM by the full ring of the same imaginary quadratic field $K$ of class number one. Suppose they are twists of one curve $E$, geometrically identified by CM-linear isomorphisms over a fixed finite abelian extension $L/K$. Suppose that the twisting characters $\eta_i$ on the CM line are pairwise distinct on $G_K$. We can take $L=K$ for a single curve. In the explicit rank-two pair of [R2151](../notes/2026-12-11-two-rank-two-quadratic-twists-and-a-rational-norm-obstruction-independent-of-the-full-cyclotomic-pro-p-tower.md) the equations are $y^2=x^3+65$ and $y^2=x^3+8125$, with $K=\mathbf Q(\sqrt{-3})$ and $L=K(\sqrt5)$. Both ranks and both positive signs are established there. Another single-curve example is the Eisenstein CM curve $y^2=x^3+225$ of R2232.

Take a finite set $P$ of sufficiently large good split primes of simultaneous nonanomalous reduction, outside the ramification of $L$ and the conductors of the fixed curves. Choose one orientation $\pi\mid p$, and a thickness $e_p\ge1$, for each $p\in P$. Put $N=\prod_{p\in P}p^{e_p}$ and
$$
           s_{i,p}=\operatorname{corank}_{\mathbf Z_p}
                    \Sha(E_i/\mathbf Q)[p^\infty].
$$
At a single moving good degree-one prime $\lambda$ of $K$ we impose the following marks. It splits completely in $L$. For every $i,p$ the connected $\pi^{e_p}$-line and the divisions of a Mordell–Weil basis in that line split, while the opposite character at level $p$ is different from $1$. The underlying rational prime is denoted by $\ell$. All densities below are relative natural densities of oriented degree-one primes with precisely these marks. The choice of prime over $\lambda$ in $L$ does not affect any test. The marks are simultaneously possible for every finite $P$.

Let $X_{i,p}$ mean that there is a genus-one torsor of $E_i/\mathbf Q$ of local period $p^{e_p}$ at $\ell$, with local points at every other place and with unrestricted global period. Then all the $X_{i,p}$ are mutually independent and
$$
                        \Pr(X_{i,p})=p^{-e_p s_{i,p}}.                    \tag{1}
$$
At finite extra global budgets $c_{i,p}\ge0$, the same joint independence holds on requiring global period dividing $p^{e_p+c_{i,p}}$, with probability
$$
              |p^{c_{i,p}}\Sha(E_i/\mathbf Q)[p^{e_p+c_{i,p}}]|^{-1}.    \tag{2}
$$
In particular, one genus-one torsor of a fixed $E_i$ whose only nontrivial local period equals $N$ exists at a relative proportion $\prod_p p^{-e_p s_{i,p}}$ of these primes. For the product abelian variety $\prod_iE_i$, one torsor with this local period exists at proportion
$$
                   \prod_{p\in P}
                       \left(1-\prod_{i=1}^d(1-p^{-e_p s_{i,p}})\right).
                                                                         \tag{3}
$$
If one instead requires that at least one of the individual curves have a torsor of the entire local period $N$, the proportion is
$$
                   1-\prod_{i=1}^d
                       \left(1-\prod_{p\in P}p^{-e_p s_{i,p}}\right).    \tag{4}
$$

There is a more rigid consequence for an actual common auxiliary field. Let $M$ be the compositum over $L$ of the connected Mordell–Weil marking fields for all $i,p$. Let $C/M$ adjoin all opposite residual lines. Prescribe one allowable element of $\operatorname{Gal}(C/M)$, so that every opposite residual character is nontrivial. Suppose a finite field $T/M$, possibly nonnormal, has degree-one primes in this phase with positive density, and that, for every such good prime outside a density-zero exception, the product admits a torsor of local period $N$ as in (3). If every $p\in P$ exceeds $d$, then
$$
                [T:M]\ \ge\ \prod_{p\in P} p^{e_p\min_i s_{i,p}}.       \tag{5}
$$
More precisely, one curve $i(p)$ for each $p$ works throughout a fixed subgroup coset over $T$ in this phase, and $TC$ contains the corresponding $p$-primary evaluation fields after adjoining the marks. There is no loss depending on the number of curves per prime in (5).

## One field for each prime and all the twists

Write $e=e_p$, $R=\mathbf Z/p^e$, and $V=E[\pi^e]$. The following construction also works with different finite or infinite budgets for different curves. For $E_i$ take $S_i$ to be the image of its usual $\pi^{e+c}$-Selmer group over $K$ in its $\pi^e$-Selmer group under multiplication by $\pi^c$. At $c=\infty$ take the eventual image. It exists for fixed $p,e$ by finiteness at level $e$. The finite reduction maps may equivalently use powers of $p$ on the chosen slot, up to units. Write $W_i\subset S_i$ for the Mordell–Weil Kummer subgroup. Then
$$
            S_i/W_i\simeq A_i,\qquad
 A_i=
 \begin{cases}
 p^c\Sha(E_i/\mathbf Q)[p^{e+c}]& c<\infty,\\
 (\mathbf Z/p^e)^{s_{i,p}}& c=\infty .
 \end{cases}                                                           \tag{6}
$$
Indeed restriction from $\mathbf Q$ identifies the rational $p$-primary group with the conjugation invariants over $K$. Projection to one CM slot identifies these invariants with that slot over $K$, with inverse given by the sum with its conjugate. This uses that $2$ is a unit. The Kummer sequences, the surjectivity on Mordell–Weil quotients and the structure theorem for the cofinitely generated primary group give (6). The same argument applies to the compatible Selmer groups. In particular the marks using a rational Mordell–Weil basis span the required one-slot Kummer subgroup for sufficiently large $p$.

After the fixed CM-linear identifications over $L$, the $S_i$ inject into $H^1(L,V)$ with direct sum. Restriction is injective since $[L:K]$ is prime to $p$ after the fixed exclusions. With the coefficient action of the untwisted $E$, the image of $S_i$ is in the isotypic space of $\eta_i^{-1}$ if $E_i[\pi^e]=V\otimes\eta_i$. The group-ring projectors exist over $R$ since the order of $\operatorname{Gal}(L/K)$ is a unit and these distinct CM roots of unity remain distinct modulo $p$. This proves directness without choosing compatible Kummer lifts for different curves.

Put $D_p=L(E[\pi^e],E[\bar\pi])$. Its group over $L$ is the product $R^\times\times\mathbf F_p^\times$. In fact inertia at the connected study place surjects onto the first factor and acts trivially on the second, and at the conjugate place the roles reverse at their respective levels. These inertia descriptions follow from the height-one CM formal module and the étale opposite line. The fixed base change $L/K$ is unramified there and preserves the inertia images. The group is abelian and contains an element acting as $-1$ on $V$. Consequently its positive-degree cohomology with coefficients in $V$ vanishes by the central-scalar lemma. Restricting from $L$ to $D_p$ is injective on $H^1(L,V)$.

Cut out the finite Galois field $J_p/D_p$ by the evaluations of the restricted $\bigoplus_i S_i$. Its translation group is exactly
$$
                    X_p=\bigoplus_i\operatorname{Hom}_R(S_i,V).         \tag{7}
$$
Indeed the annihilator of the evaluation image in $\bigoplus S_i$ is zero by restriction injectivity; finite duality for groups of exponent $p^e$ proves (7). The evaluation field is normal over $L$ since all classes before restriction are defined over $L$. The conjugation action of $\operatorname{Gal}(D_p/L)$ on $X_p$ is scalar by the first character: this is equivariance of the restrictions of $L$-cocycles, whose indices are fixed over $L$. In particular a lift of an element acting as $-1$ has commutators covering $X_p$. Since the base group is abelian,
$$
                 [\operatorname{Gal}(J_p/L),\operatorname{Gal}(J_p/L)]
                                      =X_p.                            \tag{8}
$$
For the initial marks, restrict translation evaluations to $\bigoplus W_i$. In the fiber above the identity of the connected Kummer marks and one prescribed opposite scalar, the residual evaluations are jointly uniform on $\bigoplus_i\operatorname{Hom}(A_i,V)$. Here is also a way to see the origin of this affine fiber. Over the connected-only division field the same duality argument gives (7); adjoining the opposite residual field of degree prime to $p$ preserves its full translations, and is independent of the connected evaluation field. Indeed the abelianization of the latter is the connected division field by the same $-1$ argument, and its intersection with the opposite residual field is trivial by the two separate inertias. The zero translation on every $S_i$ therefore occurs above each allowed opposite scalar. Restriction to $W_i$ has all fibers of the same size by finite duality.

For a marked $\lambda$ the local quotient on the connected Kummer side is a single cyclic group of order $p^e$; the opposite residual character is nontrivial. Local Tate duality and global Poitou–Tate say that a generator of its dual line occurs as the sole localization of a global torsor at the given budget if and only if every class in $S_i$ evaluates to zero at $\lambda$. Under $\mathbf Q$-descent the other place over $\ell$ is supplied by conjugation. This is the one-sided calculation of [R2348](../notes/2026-12-12-one-sided-cm-division-a-square-ray-modulus-and-the-exact-torsor-test-at-one-moving-prime.md), with the reduction of the dual Selmer condition as in [R2344](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md). Its equivalent eventual ray-ideal criterion is [R2356](../notes/2026-12-12-one-place-torsors-of-unbounded-period-are-exactly-eventual-principal-relations-in-the-single-cm-ray-tower.md). Thus the success event is exactly the vanishing of the $i$th remaining coordinate. This proves the within-$p$ assertions over $L$.

## Independence of the different characteristics

For each $p$, $J_p/L$ is unramified at the places above any other member $q$ of $P$. At such a place the curve has good reduction and the coefficient order is prime to the residue characteristic. The torsion is unramified and a usual finite local Kummer class is unramified: multiplication by that coefficient on the abelian scheme is étale, and division of a local integral point is unramified. Equivalently the cocycle restricts as a coboundary on inertia and the coefficient action on inertia is trivial. This applies to subgroups and finite-level reductions of usual Selmer classes as well.

Intersect $J_p$ with the compositum of the $J_q$ for $q\ne p$. The common Galois quotient has derived subgroup of $p$-power order by (8). Its derived subgroup also has order prime to $p$: the Galois group of the other compositum embeds in the product of its Galois groups, and its commutators lie in the product of the $q$-groups $X_q$. The common quotient is thus abelian. Its field is contained in $D_p$ by (8) and is unramified at all the study places above $p$ by the preceding paragraph. The inertia groups there generate $\operatorname{Gal}(D_p/L)$, so this field equals $L$. This proves joint linear disjointness even when some $p$ divides another $q-1$. It also proves the compatibility of all the marks.

Chebotarev now gives the product of the individual translation distributions on each prescribed opposite phase. Prime ideals of $L$ of absolute residue degree greater than one have density zero. Counting its degree-one primes is equivalent to counting degree-one primes of $K$ split in $L$, since each of the latter has the same number of primes above it and the tests are invariant on these lifts. In fact $\operatorname{Gal}(L/K)$ acts by units on each twist component, so preserves every vanishing test. Equations (1) and (2) follow. Summation of primary Weil–Châtelet classes on the same curve gives local period the product of the distinct primary periods. Conversely the primary decomposition of any torsor separates these local conditions, and globally locally soluble components at other primes may be discarded. In the product variety at least one component must attain the prescribed $p$-power for each $p$; the witnessing component can depend on $p$. These observations give (3) and (4).

## Lower bounds for one genuine auxiliary field

Work in a common finite Galois extension of $L$ containing every $J_p$ and the normal closure of $T/L$. Choose a representative $g_0$ of the prescribed linear phase fixing $T$ pointwise; such an element exists by the nonvacuity assumption. Over the fixed $C$-phase all elements of $g_0H$, where $H$ fixes $TC$ pointwise, fix $T$ and have that phase. Chebotarev applied to each of them gives primes with a degree-one prime in $T$, connected marks and the stated opposite phases. Each conjugacy class has positive density. All their translations therefore pass the product test. For any fixed $p$ this means every element of $g_0H$ has a zero in at least one of the $d$ corresponding twist coordinates.

On $H$ each projected translation is a homomorphism into the finite $p$-group $\operatorname{Hom}(A_i,V)$. On $g_0H$ it is translated by a constant (and, if needed, composed with an invertible scalar). A fiber at zero is empty, the whole coset, or has relative size at most $1/p$. If $d<p$ the last two proper possibilities cannot cover the coset. Hence for a single $i(p)$ this translation is identically zero there, and the $i(p)$th translation on $H$ is zero. The corresponding connected evaluation field for $E_{i(p)}$, enlarged by $C$, is contained in $TC$. Its degree over $C$ is $p^{e_p s_{i(p),p}}$ by (6), (7), and the connected marking. Joint linear disjointness gives the product of these degrees over $C$. Since $[TC:C]\le[T:M]$, this proves (5). The same proof with (6) gives the finite-budget bound with $|A_i|$ in place of $p^{e_ps_{i,p}}$.

## Horizontal thresholds

Suppose the curves have rank at least two and that parity forces all $s_{i,p}$ to be even; for example use the explicit rank-two positive-sign pair above. In the single-curve case write $D_N$ for the relative density of local period $N$, with $N$ squarefree. Then
$$
           \sum_{\substack{p\mid N\\s_p=0}}\log p
                       \ \ge\ \log N+\tfrac12\log D_N.                 \tag{9}
$$
Indeed the exact logarithm of the density is $-\sum_{p\mid N}s_p\log p$, and each nonzero slope contributes at least two. Thus unbounded $N^2D_N$ on any sequence of squarefree $N$ would give infinitely many distinct finite usual primary groups for that fixed curve. Squarefreeness ensures that any fixed exceptional set contributes bounded weight. For the fixed family the corresponding conclusion follows if the ratio of (3) for squarefree $N$ to $\prod_{p\mid N}(1-(1-p^{-2})^d)$ is unbounded, or if it is bigger than one for infinitely many pairwise coprime $N$. By (5) an auxiliary field as above of degree strictly smaller than $N^2$ for infinitely many pairwise coprime $N$ would suffice for one fixed curve of the family. Finite pigeonhole is used only at this last step. The derivation provides the exact probabilities and necessary field degrees. An arithmetic construction meeting any of these strict inequalities remains open.