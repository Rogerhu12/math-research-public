# R4336 — The actual mixed torsors are totally isotropic on the full square while their directional first differences read the pure height pencil

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-actual-mixed-torsors-are-totally-isotropic-on-the-full-square-while-their-directional-first-differences-read-the-pure-height-pencil.md)。以下保留全部证明正文。

# The actual mixed torsors are totally isotropic on the full square while their directional first differences read the pure height pencil

Fix the $389\mathrm a1$ ordinary Heegner rectangle of [the two-direction theorem](../notes/2026-12-14-exactly-two-heegner-directions-carry-point-norms-and-the-common-mixed-height-radical-is-the-original-usual-tate-module.md). Work at an eligible $p\ge5$ and write $N=p^n$, $J=J_n$, $G=\operatorname{Gal}(J/L)=C_N^2$, $F_{12,n}=J^\Delta$, $B=E^{\epsilon_1\epsilon_2}$. Let $U$ be the entire common radical mapping isomorphically to $V_p\Sha(E/\mathbf Q)$, and put $s=\dim U$. Choose a fixed full lattice in $U$ clearing denominators of its simultaneous ordinary lifts modulo $(X^2,Y^2)$. Write $Z_{12,n}(u)$ for [the actual marked mixed torsor](../notes/2026-12-14-the-rank-zero-twist-has-a-canonical-mixed-torsor-and-old-point-coefficients-cannot-sustain-its-ambiguous-part.md). Then
$$
       \operatorname{CT}_{F_{12,n}}(Z_{12,n}(u),Z_{12,n}(v))=0             \tag{1}
$$
for every $u,v$ in that lattice and every $n$. This also holds for all genuine integral finite inputs to the simultaneous construction. It holds on the full square $J$ before descent to its reflection field.

Let $b_\ell=x b_1+y b_2$ be a primitive mixed character and let $D_{\ell,n}/L$ be its degree-$N$ layer. Its central reflection $c$ acts by inversion, and we write $F_{\ell,n}=D_{\ell,n}^{c}$ and $F=L^c$. For coefficients on $F_{\ell,n}$ take the quadratic twist of $E/F$ by $L/F$, identifying it with $E$ over $L$. The first-order torsor $Z_{\ell,n}(u)$ satisfies
$$
 \begin{aligned}
  \operatorname{res}_{J} Z_{\ell,n}(u)
     &=-(x I_2+y I_1)\operatorname{res}_{J} Z_{12,n}(u),\\
  2\,\operatorname{CT}_{F_{\ell,n}}(Z_{\ell,n}(u),Z_{\ell,n}(v))
     &=\frac{x^2 A(u,v)+y^2 B_2(u,v)}{N}\pmod{\mathbf Z_p},               \tag{2}
 \end{aligned}
$$
where $I_i=\gamma_i-1$. Here $A,B_2$ are the actual pure second heights over $L$ of [the capitulation pencil](../notes/2026-12-14-every-growing-mixed-capitulation-space-lifts-to-all-orders-in-its-own-direction-and-lies-in-one-explicit-pencil-of-two-pure-cassels-tate-heights.md). The pairings in (1) and (2) are in different fields. Restricting both arguments in the second line of (2) from $D_{\ell,n}$ to $J$ multiplies the result by $N$.

Except on a finite set of mixed directions the reduced cyclic-invariant group of the quadratic companion over $D_{\ell,n}$ has length $ns+O(1)$ and is generated up to bounded error by these particular $Z_{\ell,n}(u)$. This includes both single-place Cornut–Vatsal directions. The claim includes extra original classes surviving on every level in pure case I.

There is also a full-square conclusion. Suppose both pure directions are in the universal-point case I, and the pencil $A+zB_2$ is invertible for every nonzero square $z\in\mathbf Q_p$. For $R_J=\Sha(B/J)[p^\infty]/\mathrm{div}$ the actual $Z_{12,n}(u)$ and their two first differences give a map
$$
      \big((\mathbf Z/N)[G]/I^2\big)^s\longrightarrow R_J,
              \qquad I=(I_1,I_2),                                        \tag{3}
$$
with bounded-order kernel independently of $n$. Its image is totally isotropic. Thus
$$
 \operatorname{length}R_J\ \ge\ 6ns-O(1),\qquad
 \operatorname{length}\big(\Sha(B/F_{12,n})[p^\infty]/\mathrm{div}\big)
                       \ \ge\ 2ns-O(1).                                 \tag{4}
$$
The upper row in (3) is generally non-invariant under $G$: its two first differences themselves carry $s$ independent readings each.

## Integral cancellation in the finite linking map

It suffices first to work from $L$ to $J$. Denote by $V_N$ the four coefficient slots of the first-order rectangle with coefficients in $E[N]$ and by $P_N$ the induced permutation coefficient system on the $N$-by-$N$ square. The coefficient homomorphism $\Phi_N:V_N\to P_N$ from the mixed-torsor construction takes the table
$$
 \Phi_N(a,a_1,a_2,a_{12})(j,k)=a_{12}-j a_2-k a_1+jk a .
$$
Shapiro identifies its ordinary torsor image with the actual mixed coefficient over $J$. Equip the permutation coefficients with the sum of the coordinate Weil pairings, as required by Shapiro and local trace. Use $0\le j,k<N$ as integral representatives. Take the $\mathbf Z/N^2$-linear lift $\widetilde\Phi$ given by the same polynomial with $E[N^2]$ coefficients, with appropriate source reduction $E[N^2]\to E[N]$. On its source use the actual character deformation by $b_1,b_2$ over $\mathbf Z/N^2$, truncated in each variable at degree one. On its target keep the *same* degree-$N$ group in each coordinate. The lift need not be equivariant.

For any two lifted tables the sum of their paired coordinates is zero modulo $N^2$: after expansion, each sum factors as a $j$-power sum times a $k$-power sum, each of exponent at most two. Each such power sum, including the constant sum, belongs to $N\mathbf Z$ since $p\ge5$. This gives $\widetilde\Phi^\vee\widetilde\Phi=0$ with the trace pairing (equivalently view the adjoint as taking values in the Cartier dual of the four coefficient slots).

There is a separate identity for every $g\in G_L$, where $G_L$ denotes the absolute Galois group. The equivariance defect of $\widetilde\Phi$ is divisible by $N$ since $\Phi_N$ is equivariant. Modulo $N$ after division, the defect consists of a sum of terms
$$
        d_1(j;g)\,f_1(k;g)+d_2(k;g)\,f_2(j;g),
$$
where $f_1,f_2$ have degree at most one in the indicated coordinate. Indeed replacing an integer translated representative of $j$ by the representative in $[0,N)$ changes it by $N d_1(j;g)$ with no $k$-dependence, and the analogous statement holds for $k$. Terms with both carries have coefficient $N^2$. Changing the lift of a translation by a constant multiple of $N$ adds only a constant to the relevant carry. This argument also applies after acting on the coefficient values of the table. Pair the divided defect with any genuine table in $P_N$. Each term has in the unwrapped coordinate a polynomial of degree at most two, whose sum is zero modulo $N$. Hence
$$
       \Phi_N^\vee\big((g\widetilde\Phi-\widetilde\Phi g)/N\big)=0
                       \quad\bmod N .                                    \tag{5}
$$

For clarity apply these identities to the actual Bockstein computing the Cassels–Tate pairing for $0\to E[N]\to E[N^2]\to E[N]\to0$. Lift a closed ordinary source cochain to the $N^2$ source, then lift its induced cochain by $\widetilde\Phi$. Its differential divided by $N$ is the sum of the lifted-table image of the source Bockstein and the divided equivariance error. The first contribution has zero image under $\Phi_N^\vee$ by the power sums, the second by (5). The same identities apply to the local cochains and homotopies in the ordinary mapping cone. On ordinary plus coefficients the table preserves the plus submodule; on unramified coefficients it preserves the inertia condition (away from $p$ the square is unramified), and the linear restriction and comparison maps commute with it. Degree-three global and local trace pairings are those for Shapiro-induced coefficients. Thus the pullback of the finite linking map on these cocycles is zero. This is stronger than isotropy for the coefficient pairing modulo $N$ alone. The finite linking interpretation is [Morgan–Smith, Example 1.4 and Section 3](https://arxiv.org/abs/2103.08530), with the ordinary comparison at the eligible places justified in the cited mixed construction. This proves (1) over $J$. Restriction from $F_{12,n}$ multiplies Cassels–Tate by four, a unit, proving (1) there.

## The actual directional first difference

On $D_{\ell,n}$ the first coefficient of the ordinary deformation by $b_\ell$ is a closed ordinary class modulo $N$. Take minus parity under $c$ and descend to the quadratic twist over $F_{\ell,n}$. Different choices of invariant first lift change its torsor by zero: the $c$-negative bottom Selmer group consists of the two actual rank-one companion point lines, whose fixed finite primaries have already been excluded. The common two-variable first lift gives the coefficient $x a_1+y a_2$. After restriction to $J$ this is exactly $xZ_{1,n}+yZ_{2,n}$ on the common coefficient curve, proving the first line of (2) by the finite differences of the marked table. The one-direction finite Cassels–Tate computation applies over $L/F$ with the same integral ordinary complex, scaling restriction of the additive character by $N$ and restriction of the pairing by the extension degree. It gives $h_\ell^{(2)}/(2N)$ in $F_{\ell,n}$. The pencil theorem computes this second height and proves the second line of (2).

In a direction where the cyclic ordinary dual has generic rank zero, its sufficiently deep primitive characters have zero rational Selmer group: a nonzero one-variable annihilator has at most finitely many finite-character roots. The finite-direction saturation theorem supplies such directions off a finite set, including the two single-place lines by its nonvanishing argument. All divisible Sha groups in these cyclic layers are therefore fixed by $\gamma^{p^b}$ for a fixed $b$, and the actual mixed point ranks are bounded. The mixed point-rank test gives bounded original capitulation on the entire line. Since $(\gamma-1)Z_{\ell,n}(u)=-\operatorname{res}_{D_{\ell,n}}\bar u_n$, the defect $(\gamma^{p^b}-1)Z_{\ell,n}(u)$ measures $-p^b\operatorname{res}\bar u_n$ independently of the lift from the reduced quotient. This gives $s$ generators with uniformly bounded kernel modulo $N$. For the matching upper bound use the elementary-module calculation of [the reduced-ambiguity theorem](../notes/2026-12-14-the-entire-original-tate-shafarevich-rank-and-every-even-augmentation-length-in-the-reduced-ambiguous-groups-of-the-rank-one-companion.md) on this one-variable tower. The generic rank is zero, the augmentation fiber has dimension $4+s$, and the first height on the four actual old point directions has rank four, leaving precisely $s$ torsion exponents at least two. Thus the full cyclic-invariant group in the reduced primary has length $ns+O(1)$. All these terms are accounted for by the marked $c$-invariant torsors for the twisted coefficient curve. In particular this step does not send a reduced class to a fixed lift in the unreduced primary.

## Keeping both first differences on the full square

Assume the two hypotheses preceding (3). Any positive generic rank of the *full* ordinary dual on a mixed line supplies a nonzero ordinary universal specialization on that disk. Indeed in the self-dual two-term presentation over the augmentation DVR, the free dual is precisely the space of such specializations, as in the pencil theorem with $X$ itself in place of the point quotient. It lies in $\ker(A+zB_2)$ by the same first and second obstruction calculation. Consequently every mixed line has generic rank zero under the stated square test.

Use the finite union of flats for the full two-variable ordinary dual from the finite-direction saturation theorem. Kill all flats disjoint from the identity by a group-ring polynomial with augmentation $p^{O(1)}$ and include its reflection conjugates. Each of the finitely many remaining mixed lines has only finitely many characters with nonzero rational Selmer space, by generic rank zero on that line. Their nontrivial characters can likewise be killed by fixed cyclotomic polynomials with augmentation a power of $p$. Write $P$ for the resulting product. Its augmentation is $p^a$ with $a$ independent of $n$. The surviving rational Selmer characters are on the two pure axes. Every sufficiently high pure character on either axis has its entire Selmer group generated by genuine points. Over $L$ this follows by quadratic descent into the two fixed genus-character components over the relevant imaginary quadratic field, applying [Castella–Hsieh, Theorem 6.1(1),(2)](https://web.math.ucsb.edu/~castella/HeegnerCycles-print.pdf) with trivial character and with the fixed genus character, respectively. Both have sign minus, infinity type zero and prime-to-$p\cdot389$ conductor for the original split-level newform. The weight-two Heegner classes are Kummer classes of actual points. It follows, by applying the character calculation to the torsion-free Tate module of the divisible group, that for some fixed $b$
$$
       (g_i^{p^b}-1)\,P\,\Sha(B/J_n)[p^\infty]_{\mathrm{div}}=0
                        \qquad(i=1,2;\ n\ge b).                          \tag{6}
$$
This assertion permits growth on translated flats.

The original capitulation kernel into the full square now has bounded exponent. Indeed $P W$ lies in the saturation $T$ of the two actual pure point lattices, in the notation of the orbit relation bound. Its augmentation acts as $p^a$ on $H^1(G,W)$. The proof of the relation bound gives bounded $H^1(G,S)$ for the integral sum of the two axes because both pure cap groups are bounded in case I. The quotient $T/S$ has bounded invariants by the same calculation, and its entire first cohomology has bounded exponent by the integral augmentation-ideal calculation (for the two complementary pure axes the augmentation ideal already kills $T/S$). Hence $H^1(G,W)$ has bounded exponent. Its inclusion in the base Weil–Châtelet group measures exactly the original cap kernel. Being inside a fixed cofinitely generated primary, the kernel has bounded order as well.

For the first torsor $Z_{i,n}$ on $J_n$, its difference under $g_i$ is $-\operatorname{res}\bar u_n$ and its difference under the other generator is zero. If it lies in the divisible group, apply (6) to it. The result is $-p^{a+b}\operatorname{res}\bar u_n=0$. The same implication holds for every multiple and every lattice combination of the inputs. The bounded cap kernel and the fixed-index identification of the chosen lattice with the original Tate lattice imply that each first row has bounded kernel on $(\mathbf Z/N)^s$ in $R_J$. Both rows are $G$-invariant after reduction since their differences are divisible.

The three rows in (3) have distinct $\Delta$-characters. With coefficients $B$, the mixed row has trivial character and each first row has one of the two nontrivial coordinate characters. The relations $I_1Z_{12,n}=-Z_{2,n}$ and $I_2Z_{12,n}=-Z_{1,n}$ show that the mixed row also has bounded kernel. All second differences vanish after reduction. This proves (3), since the quotient $(\mathbf Z/N)[G]/I^2$ has the three indicated free coefficient slots. The first rows pair to zero with one another: they are at once invariant in $R_J$ and images of augmentation operators, and Cassels–Tate is invariant under $G$. They pair to zero with the mixed row by reflection. The latter pairs to zero with itself by (1). Perfectness and alternation on the reduced usual primary now give (4), including the separate bound in the invariant character by prime-to-$p$ descent to $F_{12,n}$.

These are lower bounds conditional on the displayed square test and the two pure case-I assumptions. No independent estimate for the corresponding rank-zero *non-invariant* reduced group of smaller slope is established here. Boundedness of its genuine $G$-invariant transgression cannot supply such an estimate.
