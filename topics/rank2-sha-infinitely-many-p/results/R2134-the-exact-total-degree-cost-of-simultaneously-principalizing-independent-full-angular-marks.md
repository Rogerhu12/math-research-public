# R2134 — The exact total degree cost of simultaneously principalizing independent full angular marks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-total-degree-cost-of-simultaneously-principalizing-independent-full-angular-marks.md)。以下保留全部证明正文。

# The exact total degree cost of simultaneously principalizing independent full angular marks

Keep the two CM curves, the fields $F'_j=K(\vartheta\bmod p^j)(\sqrt[3]{15})$, the full real anti-CM marks and the original equivariant Hom of [the single-cover theorem](../notes/2026-12-11-one-arbitrary-cyclic-cover-detects-the-full-real-brauer-mark-at-both-splitting-types.md). Write $W$ for a rational $\mathbf Q_p$-subspace of this Hom, $V$ for the span of the two rational point evaluations, and put
$$
                    k=\dim W,\qquad q=\dim W/(W\cap V).
$$
Choose a lattice spanning $W$ with basis of integral compatible original lifts (or multiply a rational basis by a common power of $p$). Denote their full values at thickness $m$ by $\beta_{1,m},\ldots,\beta_{k,m}$. All are classes on $D=E_1$ over $F'_m$ by the target cubic scaling. Over any finite extension of any further angular layer of degree prime to $p$, allow a product of any number of smooth geometrically connected cyclic étale covers of arbitrary genus-two bases, of degrees $p^{a_1},\ldots,p^{a_s}$. Define $c_m(W)$ as the least $\sum_i a_i$ over these families whose product function field annihilates all $k$ classes. We allow a different further layer, a different prime-to-$p$ constants extension of arbitrary degree, and entirely different covers for every $m$. The empty family means restriction to the chosen constant layer.

**Theorem.** For every sufficiently large split or inert study prime,
$$
                         c_m(W)=(k+q)m+O_{W,p}(1).                    \tag{1}
$$
There is no bound on the individual degrees or the number of factors in the minimum. For every sufficiently large $m$, if each individual degree is required to be at most $p^{m+h}$ for a sufficiently large fixed $h$ depending on the chosen lattice, the least number of factors is exactly $k+q$. A fixed larger $h$ gives the same number eventually. The coefficient of $m$ in (1) is independent of the spanning lattice and its lifts.

For the whole Hom let $r=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ and $v=\dim V$. The coefficient in (1) is $2(1+r)-v$. When $r=0$ it is one, since the given nontorsion evaluation is nonzero. When $r>0$ it is at least four: $r$ is even and $v\le2$. Consequently a sequence of simultaneous principalizations of the whole marked group with $4m-\sum a_i$ unbounded suffices for original finiteness at the given prime. So do three covers of degree at most $p^{m+O(1)}$ at cofinally many depths. In this test the covers must work on the full real marks of a spanning lattice, and they may be deformed separately at every depth.

## A single balanced generator bounds everything an arbitrary cover can kill

Set $\mathcal O_p=\mathcal O_K\otimes\mathbf Z_p$, with its two factors together when $p$ splits, and $A_D=D[p^\infty]$. Enlarge the common angular layer to $F'_j$ with $j\ge m,a_1,\ldots,a_s$, replacing any given constants extension by its compositum $L$ with $F'_j$. The degree $[L:F'_j]$ is still prime to $p$ since the increase of angular layers is Galois. Over $L$ $D[p^{a_i}]$ has rational scalar Galois action for each $i$. For each cover $Y_i$ the argument in the single-cover theorem gives the following stronger assertion on its entire $p$-primary kernel over $L$. There exists a finite-coefficient class $z_i^+\in H^1(L,D[p^{a_i}])$ with values in the conjugation-fixed cyclic line $H_{+,a_i}$ such that, writing $\delta_i=[z_i^+]$ in the usual Weil–Châtelet group,
$$
 \ker\!\left(H^1(L,D)[p^\infty]\to H^1(L(Y_i),D)\right)
                                  \ \subset\ \mathcal O_p\delta_i .   \tag{2}
$$
Here $\mathcal O_p$ acts on $p$-primary torsion by its finite quotients. The bounding generator need not be killed by $Y_i$.

Indeed the exact-order stabilizer argument of the single-cover theorem gives one fixed cyclic subgroup $B$ of the deck group and a representative $z$ of the neutral twisting cocycle with values in $B$, and the bound on every kernel element is $\phi_*[z]$ for some equivariant $\phi:B\to D[p^{a_i}]$. For a generator of $B$ of order $p^e$, its allowable image is precisely the subgroup of $D[p^e]$ annihilated by all the integer scalar differences between the deck character and the scalar arithmetic action on $D[p^e]$. This subgroup is $D[p^b]$ for some $b\le e$. The module $D[p^b]$ is free of rank one over $\mathcal O_p/p^b$ and has a generator on $H_{+,b}$. For the last claim, on the real model $D$ the fixed sign line is primitive of rank one over $\mathbf Z/p^b$. In the inert case any primitive element generates the unramified quadratic module. In the split case the involution interchanges the two CM coordinates, so a primitive fixed vector has both coordinates primitive. Choose the map $\phi_+$ with this generator as value. Every equivariant $\phi$ is an $\mathcal O_p$-multiple of $\phi_+$. Set $z_i^+=(\phi_+)_*[z]$. This proves (2), including the zero subgroup case.

For a product of covers the kernel is the sum of their individual kernels: a map to a torsor induces a map from the Albanese, the Albanese variety of the product is the product of the Jacobians, and its torsor of degree one has the tuple of the separate Albanese classes. This computes the image of the product Albanese class under any homomorphism as a sum of individual classes. Each summand splits on its own curve, and each $p$-primary projection of a summand is an integer multiple of it. The reverse inclusion follows by projection to the factors. Corestrict from $L$ to $F'_j$. On each original test mark restriction followed by corestriction multiplies by $[L:F'_j]$, a unit on $p$-primary torsion. The balanced coefficient line $H_{+,a_i}$ is already stable over $F'_j$ by rational scalar action, so corestriction of $z_i^+$ still has values in that line and still has order at most $p^{a_i}$. Continue to denote the resulting generators by $z_i^+,\delta_i$. Thus if the product kills the test marks, the $\mathcal O_p$-submodule generated by their restrictions to $F'_\infty$ lies in
$$
                        A=\sum_{i=1}^s\mathcal O_p\delta_i
                      \quad\text{over }F'_\infty.                     \tag{3}
$$
In particular $\log_p|A|\le2\sum_i a_i$. This bound holds for arbitrary depth even if the covers acquire further kernel after an increase of constants: apply (2) at a finite layer where the original product splits all the given marks and which has been enlarged as above.

## The common obstruction measured in the two old cubic components

Over $F'_\infty$ the entire $A_D$ has rational scalar Galois action. Coefficient conjugation $c$ therefore acts on $G=H^1(F'_\infty,A_D)$. The old order-three generator $\sigma$ commutes with $c$ on $G$: the extension by the old cubic commutes with the angular tower, and its action on $A_D$ can be taken scalar because $\vartheta$ is trivial over $F_\infty$. Write $e_E,e_C$ for the two complementary nontrivial old projectors in $\mathcal O_p[\langle\sigma\rangle]$, ordered by the source and target cubic scalings. Their denominators are units. As $c$ conjugates the CM scalars, $c_* e_C=e_E c_*$. Let $M\subset G$ be the full divisible-coefficient Kummer image of $D(F'_\infty)$, and put
$$
             B_0=e_EG/(e_EM+c_*e_CM).
$$
For any class $x\in H^1(F'_\infty,D)[p^\infty]$ with Kummer lift $\widetilde x\in G$, define
$$
       d_E(x)= e_E\widetilde x\bmod(e_EM+c_*e_CM),\qquad
       d_C(x)= c_*e_C\widetilde x\bmod(e_EM+c_*e_CM).
$$
Both maps are independent of the lift. The first is $\mathcal O_p$-linear and the second is conjugate-linear. We apply $c_*$ only to finite or divisible torsion **coefficients**. For each generator in (2) its chosen lift is fixed by $c_*$. Consequently $d_E(\delta_i)=d_C(\delta_i)$ and
$$
                              d_E(A)=d_C(A) .                           \tag{4}
$$
Equality of the images follows even for the split coefficient ring: conjugation permutes its two factors and is surjective on the ring. It would not follow for each arbitrary unscaled class in (2); the balanced bounding generators are needed.

For the original $\beta_{b,m}$, the old source projection is zero, so $d_E(\beta_{b,m})=0$. The second map returns precisely the original depth-$m$ class in the common quotient by the two point groups. To see this restrict an original source coefficient lift to the cubic angular field and scale to $D$. Its old component is $e_E$. The coefficient transfer $u_m$ is $c$, so applying $c_*e_C$ to the transferred lift gives back the source. Under old cubic descent, $e_EM$ and $e_CM$ correspond to the point Kummer groups of $E(F_\infty)$ and $C(F_\infty)$ respectively, by the prime-to-$p$ norm projectors. The source is in the trivial tame component; the first point group is stable under tame action and the transported second group is likewise stable because the transfer transforms through the angular scalar and the point group is CM stable. Tame projection thus gives the same quotient on original classes as the $U/(P_E+P_C)$ of [the inert comparison](../notes/2026-12-11-across-every-cyclic-order-the-compatible-classes-principalized-over-the-cubic-angular-tower-are-exactly-the-point-evaluations.md) and [the ordinary comparison](../notes/2026-12-11-the-exact-loss-from-a-nearly-cm-cyclic-line-and-arbitrarily-slow-separation-at-ordinary-primes.md). Allowing all global cohomology in $G$ does not enlarge the two point subgroups: all point classes satisfy the finite conditions away from $p$. These comparisons identify the kernel of this second map on original rational compatible Tate vectors with the point evaluation span $V$.

## Length at each depth and sharpness

Write $Y_m=\sum_b\mathcal O_p\beta_{b,m}$ in the Weil–Châtelet group over $F'_\infty$. Then
$$
                 \log_p|Y_m|\ \ge\ 2km-O(1),\qquad
                 \log_p|d_C(Y_m)|\ \ge\ 2qm-O(1).                   \tag{5}
$$
For the first bound the unrestricted comparison identifies the original rational Hom with the real compatible values on the full mark in the Weil–Châtelet group over $F_\infty$. Old cubic restriction is injective on this primary. After scalar extension a rational independent real basis is still independent over $K_p$ at an inert prime by conjugation descent; at a split prime it has rank $k$ in each conjugate orientation. For the second bound use the just-established kernel $W\cap V$ to select an independent complement of rank $q$ in the defect group. It too gives the two full scalar dimensions per rational dimension, by the same conjugation argument.

One way to check the finite-level constants in (5) is the following lattice fact. For a DVR of integers $\mathcal O$ in one oriented local factor, take independent rational Tate vectors in any $p$-primary module and integral representatives. The coefficient vectors in $\mathcal O^n$ whose linear combinations have zero $m$-th coordinate form nested compact subgroups $K_m$ with zero intersection. The primitive vectors form a compact set, so $K_h$ contains no primitive vector for some fixed $h$. Compatibility implies $K_m\subset p^{m-h}\mathcal O^n$ for $m>h$: factor out the common valuation of the coefficients and apply the preceding assertion to the resulting primitive vector at the lower depth. The image thus has length at least $n(m-h)$. This works for the full defect quotient without a finite-generation assertion about that quotient. Apply it to an integral set of representatives of a rational complement, clearing fixed denominators if necessary. At the inert prime the residue degree is two; at a split prime add the lengths of the two factors. This proves (5).

Now $Y_m\subset A$ and $d_E(Y_m)=0$. From (4) and (5),
$$
  2\sum_i a_i\ \ge\ \log_p|A|
    \ \ge\ \log_p|Y_m|+\log_p|d_E(A)|
    \ \ge\ 2(k+q)m-O(1).
$$
All constants here come from the fixed vector space and the chosen lattice, independently of the covers, their orders, and the constants layer.

For the upper bound choose a rational basis comprising $k-q$ point evaluation directions and $q$ complementary ones. A basis of an arbitrary original lattice differs by bounded denominators from integral such vectors. The single-cover theorem supplies one conjugation-fixed cover for each point direction; using the two explicit conjugation-sign covers for each remaining vector always suffices. For integral point coefficients the covers have degree $p^m$ at depth $m$, with a finite extension of the angular layer permitting a different lift in the lost line. Clearing a fixed denominator uses depth $m+h$ and compatibility, as in the single-cover theorem. A single common $h$ works for the basis change, rational point coefficients and the original lifts. Taking the product and a common finite layer costs at most $(k+q)(m+h)$ and kills every original basis vector. A product also kills their $\mathcal O_p$-span, since all endomorphisms of $D$ are defined over $K$. This proves (1), and dividing the lower bound by $m+h$ gives the asserted exact minimum number when the degrees are capped. Obtaining the indicated simultaneous cost saving at infinitely many study primes is still an arithmetic input.