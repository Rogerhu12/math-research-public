# R1621 — All prime powers and the alternating Heegner scalar

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md)。以下保留全部证明正文。

# All prime powers of the rational Heegner residue and one alternating scalar through the entire Selmer tower

**Proved.** Retain the curve $E:y^2=x^3+225$ of rank two, the fixed auxiliary field $F$ (for example $\mathbf Q(\sqrt{-239})$), marking, parametrization and good primes of the [simultaneous rational residue theorem](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md). Here $K=\mathbf Q(\sqrt{-3})$ is the CM field of $E$, distinct from $F$. At a rational prime $\ell$ inert in both fields put
$$
               m_\ell^*=\prod_{p\notin S} p^{v_p(\ell+1)}
$$
outside the same fixed exceptions. Use the genuine derivative $D_\ell Y_\ell$ with a choice of generator at each conductor. Then there is a unique
$$
      \mathcal P_\ell^*\in E(\mathbf Q)/m_\ell^* E(\mathbf Q),
      \qquad\mathcal P_\ell^*=D_\ell Y_\ell
             \quad\text{in } E(F[\ell])/m_\ell^* E(F[\ell]).        \tag{1}
$$
Thus *all* powers of the varying primes are retained. In particular (1) holds even if a finite nonzero primary subgroup might intervene in Kummer descent. Its reduction at $\ell$ is zero modulo $m_\ell^*$. A nonzero component at $p^a$ implies **finiteness** of the entire usual $p$-primary group, and a nonzero component modulo $p$ implies its triviality.

Moreover choose a basis $P,Q$ of the rational free group. At every retained $p$ there is one scalar $c_p\in\mathbf Z_p$ giving **all** these vectors, at all admissible primes and all powers, by
$$
     \mathcal P_\ell^*\bmod p^a
        =c_p\,b_{\ell,a}\bigl(-L_{\ell,a}(Q)P+L_{\ell,a}(P)Q\bigr)
                              \quad (p^a\mid\ell+1).                 \tag{2}
$$
Here $L_{\ell,a}$ is the positive finite localization row, and $b_{\ell,a}$ is a negative localization paired by the actual local comparison, defined below. In particular, given $p,a$, the ideal of the two coordinates as $\ell$ varies is exactly $(c_p)\bmod p^a$. If either the positive Selmer corank exceeds two or the negative corank exceeds one then $c_p=0$. We do not assume that equality of the two coranks with their minima suffices for $c_p\ne0$.

## Alternating relation before rational descent

Fix $p$ and write $A_a=\mathbf Z/p^a$, $S_a^\pm=\operatorname{Sel}_{p^a}(E/F)^\pm$. The positive group is the rational Selmer group by the prime-to-$p$ quadratic comparison. The negative group is the Selmer group of the quadratic twist by $F$. Its corank at infinite level is odd: the Heegner splitting condition gives twist sign $-1$, and we use [Dokchitser–Dokchitser, p-parity over the rationals](https://arxiv.org/abs/math/0610290). Choose compatible $z_a\in S_a^-$ of exact order $p^a$ from a primitive vector of its Tate module. These comparisons identify $S_a^\pm$ with the $p^a$-torsion in the corresponding infinite Selmer groups, since $E(F)[p]=0$ and the Kummer conditions agree. The transition from $b$ to $a\le b$ is multiplication by $p^{b-a}$ under this identification.

At $\ell$ with $a\le v_p(\ell+1)$ the one-prime derivative gives $\kappa_{\ell,a}\in S_a^+$ with zero localization at $\ell$, by the proof of the simultaneous residue theorem. Choose coordinates on the positive finite local line over $F$ compatibly from the largest such exponent, writing $L_{\ell,a}:S_a^+\to A_a$ for localization in that coordinate. Let $J_{\ell,a}$ send its basis vector to the singular class prescribed by the one-step comparison at $\ell$, using the generator fixed for $D_\ell$. This is a generator of the negative singular line. Set
$$
              b_{\ell,a}=\langle\operatorname{loc}_\ell z_a,
                                              J_{\ell,a}\rangle_\ell .
$$
The scalar-valued pairing uses the local invariant with $p^{-a}\mathbf Z/\mathbf Z$ identified with $A_a$. Rescaling the positive coordinate rescales $b$ inversely.

The local comparison is independent of the other conductor factors by [Howard, Proposition 1.7.4, pp. 1457–1458](https://doi.org/10.1112/S0010437X04000569). We use only that local proposition with the CM image checks in the preceding theorem. Its automorphism on torsion at $\ell$ is taken at the maximal exponent and reduced to the requested level. In particular it respects the Frobenius splitting on torsion, the passage to inertia reverses the sign, and $J$ is compatible under reduction. The finite lines, singular lines and their pairings are compatible as well: reducing both torsion inputs carries the Weil pairing to its $p^{b-a}$-th power, so the invariant in our coordinates reduces modulo $p^a$.

For any two distinct admissible primes $r,\ell$, pair $z_a$ with the class at $r\ell$ by global reciprocity. Only $r,\ell$ contribute. At $r$ the singular value is $L_{r,a}(\kappa_{\ell,a})J_{r,a}$, and reciprocally at $\ell$. Therefore
$$
       b_{r,a} L_{r,a}(\kappa_{\ell,a})
              + b_{\ell,a} L_{\ell,a}(\kappa_{r,a})=0 .             \tag{3}
$$
There is no need to promote a local comparison to a global automorphism. We will also use (3) with other negative classes in place of $z_a$.

## Simultaneous probes with arbitrary extra depth

For any $b\ge a$, we may require $p^b\mid r+1$ while prescribing the row $L_{r,a}$ on the **entire** $S_a^+$ and requiring $b_{r,a}$ to be a unit. Prescribing a row here allows choosing the local positive basis; vanishing, primitivity and the relation (3) do not depend on that choice. One can prescribe the evaluations of several independent primitive negative Tate vectors at once in the finite negative coordinate. We give the module argument since a residual Chebotarev assertion for a pair of nonzero classes would not suffice.

Put $V=E[p^a]$, $B=FK(E[p^b])$, and $S=S_a^+\oplus A_a z_a$ (or add further negative basis vectors). Restriction to $G_B$ is injective on $H^1(F,V)$: an element of the division image acts as a central scalar with scalar minus one a unit, by the full CM Cartan squares over $FK$ and the scalar argument in the preceding theorem. One may take a scalar over $FK$ in the kernel on both quadratic fields, so it is central also on the compositum. On $G_B$ the restrictions are homomorphisms. Their joint image
$$
            H\ \subset\ \operatorname{Hom}_{A_a}(S,V)
$$
is stable under the division group over $F$ acting on the output. The algebra generated by this group is the full matrix algebra. Modulo $p$ this follows from absolute irreducibility (the Cartan and its interchange), and then by Nakayama at $p^a$. Applying all matrix units shows that $H$ consists of two copies of a common submodule of $S^\vee=\operatorname{Hom}_{A_a}(S,A_a)$. That submodule has zero annihilator in $S$ by injectivity, hence equals $S^\vee$ by perfect finite duality. This proves fullness even for nonfree $S$.

Take complex conjugation $c$ and a lift $h c$ with $h\in G_B$. On the respective sign classes the value on $(h c)^2$ is $(1\pm c)$ applied to the value on $h$. The two projected output lines are free, and $2$ is a unit. Thus the evaluations can be prescribed independently in those lines. Chebotarev in the finite extension cut out by these homomorphisms, with a choice of place, realizes this Frobenius at infinitely many $r$: its restrictions ensure both inertness conditions and $r\equiv-1\bmod p^b$. The square computes the finite value over $F$. The pairing defining $b_{r,a}$ is perfect on the indicated lines, so a primitive negative value is equivalent to a unit $b_{r,a}$.

## From arbitrary probes to a single alternating map

Suppress $a$ temporarily. Put $V_\ell=b_\ell L_\ell\in(S_a^+)^\vee$. For every $b\ge a$ the $V_r$ from primes with $p^b\mid r+1$ generate the full dual even after deleting any finite set: use the preceding prescription on generators of the dual and take unit negative evaluations. There is a unique linear map
$$
                 T_a:(S_a^+)^\vee\longrightarrow S_a^+,\qquad
                      T_a V_\ell=\kappa_{\ell,a}.
$$
Indeed for any finite relation among the $V_\ell$, pairing the corresponding combination of $\kappa_{\ell,a}$ with $V_r$ outside its support gives zero by (3). The spanning statement proves the relation. Identity (3) and $L_\ell(\kappa_\ell)=0$ make the map alternating under evaluation.

For each $b\ge a$ express $V_\ell$ as a linear combination of $V_r$ at this extra depth. Then $\kappa_{\ell,a}$ is the same combination of $\kappa_{r,a}$, each of which lifts to $\kappa_{r,b}$ in $S_b^+$. Here the derivative generators and Hilbert lifts at $r$ can be kept the same in the two constructions; Kummer reduction gives compatibility. Thus
$$
             \operatorname{im}T_a\ \subset\
                      \bigcap_{b\ge a}\operatorname{im}(S_b^+\to S_a^+).
$$
The intersection is exactly the $p^a$-torsion in the divisible part of the positive infinite Selmer group: the complementary finite group disappears for sufficiently large $b$.

If the positive corank exceeds two, the free rank-three vanishing of the preceding theorem kills all one-prime derivatives at every depth. Otherwise that divisible part is precisely the rational Mordell–Weil contribution because the rank is two. This proves rationality at each prime power. Restriction to $F[\ell]$ is injective by the absence of $p$-torsion there, and the actual Kummer construction gives the prescribed derivative. The Chinese remainder theorem proves (1). Reduction at $\ell$ follows from the zero local value as before.

The image of $T_a$ therefore lies in the free rational submodule $W_a=\langle P,Q\rangle$. By skew symmetry the map kills every functional annihilating $W_a$, and restriction onto $W_a^\vee$ is surjective by finite duality. The resulting two-by-two alternating map is given by one scalar $c_{p,a}$ as in (2). At deeper admissible primes the rows on $W_a$, the negative pairings and the classes reduce compatibly. We can choose such a prime with both a primitive row and a unit negative pairing, so $c_{p,b}\equiv c_{p,a}\pmod{p^a}$. This gives $c_p$ and proves the assertion about the coordinate ideal.

If the negative corank is at least two, choose a second compatible primitive negative vector independent modulo $p$. At depth $a$ take probes $r$ where the first negative localization vanishes, the second is primitive, and the positive rows generate the dual. The formula for the first vector gives $\kappa_{r,a}=0$ there. Relation (3) with the second vector now forces every $\kappa_{\ell,a}$ to be zero. Finally, the residual triviality conclusion is the dimension-two consequence in the preceding theorem.

Thus the full variation in $\ell$ at a fixed $p$ can recover $v_p(c_p)$, including the possibility $+\infty$. Nonzero $c_p$ for infinitely many study primes would suffice for the original goal. The alternating relation does not prove that nonvanishing.


## 补证：Six cross reductions of three actual Heegner orbits

完整补证原稿见 [来源笔记](../notes/2026-12-10-six-cross-reductions-of-three-heegner-orbits-detect-the-full-alternating-content-at-all-prescribed-prime-powers.md)。以下保留全部证明正文。

# Six cross reductions of three Heegner orbits detect the full alternating content at all prescribed prime powers

**Proved.** Use the same $F,E,K,S$ and actual projected modular points as in the [all prime powers theorem](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md). For any $M$ supported on retained primes take the set
$$
     \mathcal L(M)=\{\ell:\ell\text{ inert in }F,K,\quad
                                  \ell\equiv-1\bmod M\}
$$
with the fixed finite exceptions removed. This has positive density by complex conjugation and Chebotarev. For distinct $r,\ell$ in it reduce the conductor-$\ell$ derivative at $r$ and set
$$
          B_{r\ell}(M)=
            \left[\frac{r+1}{M}\right]\overline{D_\ell Y_\ell}
                                 \quad\text{in }E(\mathbf F_{r^2}).
$$
Choose any prime over $r$. All points being summed reduce over this one field: the prime of $F$ at $r$ is generated by the rational integer $r$ and splits completely in $F[\ell]$ by ring class reciprocity. In fact $B_{r\ell}(M)$ lies in $E(\mathbf F_r)[M]$.

For each retained $p$ let $t_p=v_p(c_p)$ with $+\infty$ allowed, for the actual alternating scalar. Write
$$
              D(M)=\prod_{p^a\parallel M} p^{(a-t_p)_+}.
$$
The following uses just three distinct primes of $\mathcal L(M)$ at a time:
$$
             D(M)=\max_{\ell_1,\ell_2,\ell_3}
                     \operatorname{lcm}_{i\ne j}
                     \operatorname{ord} B_{\ell_i\ell_j}(M).         \tag{1}
$$

Moreover a positive **absolute** proportion of triples attain (1), uniformly in $M$. More precisely, the proportion generating the entire coordinate module $D(M)$-torsion of $E(\mathbf Q)/M$ by their three rational residues is
$$
 \prod_{\substack{p^a\parallel M\\a>t_p}}
   \left(1-(p+1)(2/p-1/p^2)^3
               +p(1/p+1/p^2-1/p^3)^3\right).                      \tag{2}
$$
Every such triple attains (1). Densities are limits of proportions among ordered triples with the three primes at most $X$, letting $X$ tend to infinity for each fixed $M$. No assertion uniform in the prime size cutoff is made.

## The cross reductions

As $r$ is inert in $K$, $\operatorname{Fr}_r^2=[-r]$ on the reduction of $E$, so $r+1$ annihilates all points over $\mathbf F_{r^2}$. The rational residue $\mathcal P_\ell^*$ agrees with the derivative modulo $M$ over $F[\ell]$. Their images under the displayed multiplier therefore coincide. In particular the result lies over $\mathbf F_r$, independently of the reduction place. On the retained part of $E(\mathbf F_r)$ the group is cyclic, of order the retained part of $r+1$: on $E[p^a]$ the Frobenius polynomial has distinct roots $+1,-1$ modulo $p^a$ for $p^a\mid M$. Hence the multiplier identifies $E(\mathbf F_r)/M$ with $E(\mathbf F_r)[M]$.

At a prime power $p^a\parallel M$ the local Kummer coordinate on this cyclic quotient is $L_{r,a}$ up to a unit. Indeed restriction to the unramified quadratic local extension identifies the rational condition with the positive line, and reduction is an isomorphism on the prime-to-$r$ quotient. In the notation of the alternating theorem, write $U_i=(L_{\ell_i,a}(P),L_{\ell_i,a}(Q))$, $b_i=b_{\ell_i,a}$. Thus the $p^a$ component of the entry in row $i$, column $j$ has, up to a unit, scalar
$$
                         c_p b_j\det(U_j,U_i).                       \tag{3}
$$
It follows at once that the right side of (1) divides $D(M)$.

## Independence in the prescribed congruence class

For each $p\mid M$ take the three residual classes of $P,Q$ and the chosen negative Tate vector. Over $B=FK(E[M])$ the joint evaluations on $G_B$ are onto
$$
                            \prod_{p\mid M} E[p]^3.
$$
Indeed the extension over $FK$ is abelian by CM. For each $p$ the restriction to $G_B$ is injective on the classes over $FK$ by the scalar argument: in the abelian quotient an element projecting to a scalar different from one modulo $p$ suffices. Restriction from $F$ to $FK$ is injective as well by the quadratic degree. The three classes are independent by signs, rational saturation and primitivity. The matrix-unit proof of the alternating theorem over $F$ therefore gives surjectivity onto each triple of outputs. The different primary targets have coprime exponents, so the image is their product.

Condition on any one base Frobenius $g$ in $\operatorname{Gal}(B/\mathbf Q)$ giving both inertness conditions and $-1\bmod M$. Its square is one: on each torsion component it is in the nontrivial normalizer coset of the CM Cartan, with trace zero and determinant $-1$, and its restriction to $FK$ has order two. On the residual output at $p$ the two eigenspaces are lines. For a lift of $g$ multiplied on the left by $h\in G_B$, the evaluation on its square differs from that for the fixed lift by $(1+g)$ applied to the outputs of $h$ on $P,Q$ and $(1-g)$ applied to the negative output. This follows by conjugation of the cocycles, since $g$ is nontrivial over $F$. The square is the Frobenius over $F$. These translations fill the three lines independently and uniformly at all $p\mid M$.

The events needed below depend only on whether a negative evaluation vanishes and on the projective positive row, with the zero row allowed. They are invariant under changes of place and local bases. The finite extension cut out by the joint homomorphisms is normal over $\mathbf Q$ by the sign action. Chebotarev with conjugacy-invariant counts therefore gives precisely the preceding probabilities for rational primes, independently of the selected base element. Ordered triples use the product of these distributions, since coincidences have limiting proportion zero.

## Counting the triples

At an active prime $p$ with $a>t_p$, divide the three coordinate vectors by $p^{t_p}$ and reduce modulo $p$. Up to units and the same quarter turn on the two coordinates, the resulting vectors have the law of $b_i U_i$ with $b_i$ a uniform scalar and $U_i$ a uniform row in dimension two, all independent for the tests of line membership. The chance for one product to lie on a given line is $2/p-1/p^2$ and the chance to be zero is $1/p+1/p^2-1/p^3$. Failure to span means that all products lie on one of the $p+1$ lines, with only the all-zero triple counted multiply. This proves (2) by Nakayama and the Chinese remainder theorem. Each factor is positive and its deficit is $O(p^{-2})$, so the product over every retained prime gives a positive lower bound independent of $M$.

For a spanning triple, at every active $p$ some two rows are independent with both corresponding negative evaluations units. Formula (3) then gives an entry of order divisible by $p^{a-t_p}$. This proves attainment and (1).

For $M_X$ the retained part of $\operatorname{lcm}(1,\ldots,\lfloor X\rfloor)$, the limit of $\log D(M_X)/\log X$ is the number, possibly infinite, of retained $p$ with $c_p\ne0$. Each such prime contributes a ratio tending to one, and for infinite support one takes arbitrary finite subsets. Thus superpolynomial growth in (1) would suffice for the desired result. The uniform lower proportion concerns attainment of the exact ideal, and gives no lower bound by itself on its order.
