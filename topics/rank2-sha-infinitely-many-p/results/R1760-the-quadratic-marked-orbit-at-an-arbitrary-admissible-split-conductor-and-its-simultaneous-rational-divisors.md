# R1760 — The quadratic marked orbit at an arbitrary admissible split conductor and its simultaneous rational divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)。以下保留全部证明正文。

# The quadratic marked orbit at an arbitrary admissible split conductor and its simultaneous rational divisors

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $q=\mathfrak q\bar{\mathfrak q}$ split and prime to $30$, and $m=(q-1)/6$. Take the **full one-sided** ray field $D/K$ modulo $\mathfrak q$. Its group is cyclic of order $m$ by $h_K=1$ and injectivity of the six units in the residue field. Choose a generator of this group before choosing any study prime. Denote by $b_l$, $0\le l<m$, the [original marked orbit](../notes/2026-12-10-the-full-split-ray-pencil-and-the-integral-galois-lattice-of-a-single-marked-value.md) projected to that group. We may keep both conductor-prime Euler factors omitted, grouping the full Eisenstein–Kronecker marking by one-sided ideal class. Put
$$
                         V_i(q)=\sum_{l=0}^{m-1}\binom li b_l .
$$
These are single algebraic numbers in $D$, independent of the subsequent choice of study prime. At a sufficiently large study prime away from $q$ they are integral: choose an integer division multiplier congruent to one modulo the modulus and congruent to neither zero nor one at $p$. Its division-function logarithmic derivative gives the algebraic integral Eisenstein–Kronecker value on prime-to-$p$ torsion. The fixed and modulus normalization factors are units at $p$.

Suppose $p^j\parallel m$ with $p$ sufficiently large and $p\nmid\#E(\mathbf F_q)$. Write $k_p=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ and $p^{t_{\rm red}}$ for the order of its finite quotient modulo the divisible subgroup. At **every** prime of $D$ above $p$ one has, for the positive indices and positive precisions indicated,
$$
 \begin{split}
 V_i(q)&=0\bmod p^{j-\lfloor\log_p i\rfloor}\quad
             (1\le i<k_p,\ \lfloor\log_p i\rfloor<j),\\
 V_{k_p}(q)&=0\bmod p^{\min(t_{\rm red},\,j-\lfloor\log_p k_p\rfloor)}
                       \quad(\lfloor\log_p k_p\rfloor<j).              \tag{1}
 \end{split}
$$
In particular, form the integer
$$
 L(q)=\prod_{\substack{p^j\parallel m,\ p\ {\rm sufficiently\ large}\\
       p\nmid\#E(\mathbf F_q),\ \Sha(E/\mathbf Q)[p^\infty]\ {\rm infinite}}}
                      p^j.
$$
Both $V_2(q)$ and $V_3(q)$ belong to $L(q)\mathcal O_{D,\mathcal P}$ in the semilocalization at the primes above its factors. The third moment is included since the original divisible corank is even by rational $p$-parity. The first moment is divisible by the entire admissible part of $m$ irrespective of the original primary. The zeroth moment vanishes in characteristic zero. Splitting of $p$ in $D$ is unnecessary.

## The integral local row at an unramified study prime

Take the quotient field $F$ of degree $p^j$ of $D$, $G=\operatorname{Gal}(F/K)$ and $R=O[G]$ at the chosen CM coefficient. The global cofactor calculation of the [exact moment theorem](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md) applies without restrictions on the two governing matrices. At the conductor $\mathfrak q$ residual Frobenius has no fixed vector since $q\equiv1\bmod p$ and $p\nmid\#E(\mathbf F_q)$; the same holds on its dual and at $\bar{\mathfrak q}$. Thus adjoining the conductor primes to the initial ramification set does not change the residual local Selmer condition. The global basicness argument and its smoothing unit apply as before.

At the places over $p$ the extension $F/K$ is unramified of $p$-power local degree. Nonanomalous reduction stays nonanomalous in the ordinary case: a nonidentity Frobenius eigenvalue of prime-to-$p$ order cannot become one on raising to a $p$-power. At an inert supersingular prime the reduction has trivial geometric $p$-torsion. The formal logarithm of the dual at each selected completion has image $p\mathcal O_{F_w}$. Its trace-dual lattice has no different. By local Tate duality $p\exp^*$ identifies the singular quotient with the unramified integers at that completion; at ordinary $p$ use the one place giving the singular row in the indicated CM component. By induction from the decomposition group the product of these lattices is free of rank one over $R$. Indeed an integral normal basis of an unramified extension is obtained by lifting a finite-field normal basis generator. Its trace is a unit, since the sum of the elements of a residue normal basis is nonzero. Norms on the formal logarithms are the surjective traces of the unramified integers. Restriction and corestriction on the singular row are their duals, so in particular projection to a quotient extension or to the augmentation gives the true local finite quotient there. Equivalently the invariant correction groups vanish on the residual coefficients, and local Shapiro with the finite integral lattices gives these identifications.

Extend coefficients to finite unramified integers $O'$ splitting the corresponding étale algebra. In the split embeddings the tuple of actual local conjugates is the group-ring coordinate of the singular row. Passing from the integral normal basis to these embeddings is an isomorphism of free rank-one $O'[G]$-modules, hence changes that coordinate by a unit. The $p$-Euler factor times the row normalization is $p+\tau_p$ in the inert case and $(p-\alpha\tau_{\mathfrak p})(1-\alpha^{-1}\tau_{\bar{\mathfrak p}})$ in the ordinary case for the unit root $\alpha$, up to inversion and conjugation of conventions. These are units by reduction at the augmentation. The reciprocity and determinant argument therefore gives the actual marked element over $O'$ as an integral multiple of the determinant of the usual finite Selmer complex.

In fact the multiplier may be made a unit also at this arbitrary admissible conductor. Append a split conductor $\ell$ of the exact pencil at the same $p$ and its successful order-$p$ quotient $F_0$. It is disjoint from $F$: the two fields have disjoint ramification and $h_K=1$. Take both conductors in the initial set of the determinant construction. At a character faithful on $F_0$ and trivial on $F$, the extra Euler factors above $q$ are units and the extra local cohomology there vanishes by admissibility. Hence at this specialization the true primitive marked valuation and the determinant valuation both equal $r=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ by the exact pencil. The integral multiplier must be a unit in the local group ring on the compositum. Project to $F$; the extra Euler operators above $\ell$ are units by its own Frobenius condition. This proves the determinant equality on $F$. For the lower bounds in (1) integral membership alone suffices.

## A single algebraic number at all divisors

At the augmentation the Smith form of the square complex has exactly $k_p$ zero rows and columns, and the product of its nonzero Smith entries has valuation $t_{\rm red}$ by the original usual Selmer exact sequence. Thus its determinant vanishes below degree $k_p$. In degree $k_p$ it is that product times the integral determinant on the free kernel and free cokernel, which may vanish at the arbitrary $q$ considered here. Read degree $i$ in $(O'/p^{j-\lfloor\log_p i\rfloor})[Z]/Z^{i+1}$ using $v_p\binom{p^j}{l}\ge j-\lfloor\log_p i\rfloor$ for $1\le l\le i<p^j$. The determinant expansion gives (1) for the actual coefficients on $F$.

The projection to $F$ of the full one-sided orbit sums coefficients in cosets. Whenever $l'\equiv l\bmod p^j$, the difference $\binom{l'}i-\binom li$ is divisible by $p^{j-\lfloor\log_p i\rfloor}$ for $1\le i<p^j$; expand the difference of $(1+Z)^{l'}$ and $(1+Z)^l$ to degree $i$. The same congruences therefore hold for the fixed $V_i(q)$, with no division by the prime-to-$p$ coset size. Changing the selected place over $p$ translates the entire marked coefficient tuple by its Artin action; multiplication by the corresponding group element preserves determinant vanishing through these degrees. Thus the divisibility holds at all places above each $p$. Intersecting the local conditions gives the claimed rational product. On the special pencils equality in the first surviving degree was proved separately. Here the divisibility is uniform in the conductor, with no upper bound as $q$ varies that would exclude an infinite primary at all but finitely many study primes.