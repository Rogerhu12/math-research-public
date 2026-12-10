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
