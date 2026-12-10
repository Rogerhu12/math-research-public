# The two cubic tame characters at a split prime and a second descent for the coefficient-225 curve

Let $E:y^2=x^3+225$, $K=\mathbf Q(\zeta)$ with $\zeta=(-1+\sqrt{-3})/2$, and let $q\equiv1\bmod18$ be prime. At these primes the two order-three characters on the original split angular torus are permitted by the old sixfold symmetry. There is a Chebotarev set $\mathcal C$ of relative density $52/81$ in every fixed invertible progression contained in $1\bmod18$ such that, for **both** $j=1,2$,
$$
         E_j:y^2=x^3+225q^{2j},\qquad
       \operatorname{Sel}_{3^\infty}(E_j/\mathbf Q)=0,\qquad
                             L(E_j,1)\ne0 .                           \tag{1}
$$
In particular, for the original Hermite numerator ideals $J_m(L)$, outside the finite exceptions of the ordinary comparison,
$$
 q\in\mathcal C,\quad 90\mid L,\quad 3\mid\frac{q-1}{(q-1,L)}
       \quad\Longrightarrow\quad v_{\mathfrak q}J_m(L)=0
                              \quad(\mathfrak q\mid q,\ m\ge1).       \tag{2}
$$
The Frobenius conditions use the three fixed numbers $2,3,5$ and one central cubic character over the associated Kummer field for each of its thirteen planes. We compute the two descent pairings together, including their different multipliers at $q$.

## The two isogeny Selmer groups

For $b>0$ put $A_b:y^2=x^3+b^2$ and $T_b=(0,b)$. The rational three-isogeny $\phi:A_b\to A'_b$ with kernel $\langle T_b\rangle$ has target $A'_b:y^2=x^3-27b^2$. Its dual $\hat\phi$ has kernel $\mu_3$; full $3$-descent uses the sequence
$$
       0\longrightarrow\mathbf F_3\longrightarrow A_b[3]
                    \longrightarrow\mu_3\longrightarrow0 .           \tag{3}
$$
We use $T_b$ for the first identification and a compatible Weil-pairing identification on the quotient. In the dual isogeny descent the Kummer coordinate is $y-b$ modulo cubes: its divisor is $3[T_b]-3[O]$, its leading coefficient at $O$ is a cube, and its value at $T_b$ as a descent class is $(2b)^{-1}$, by $(y-b)(y+b)=x^3$. Reversing the common identifications inverts the descent coordinates and leaves the subspaces below unchanged. See also [van Beek–Fisher, *Computing the Cassels–Tate pairing on 3-isogeny Selmer groups*, §§1–2](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/185/4/112589/computing-the-cassels-tate-pairing-on-3-isogeny-selmer-groups-via-cubic-norm-equations).

At $b=15$ the points $(-6,3),(6,21),T_{15}$ give the classes $-12,6,(30)^{-1}$. They span
$$
               W=\langle 2,3,5\rangle\ \subset\mathbf Q^\times/
                                     \mathbf Q^{\times3}.             \tag{4}
$$
In fact the first two exponent pairs at $2,3$ are $(2,1)$ and $(1,1)$ modulo three and the third class has nonzero exponent at five. All of $W$ is represented by rational points on the original curve. At the primes $2,5$ this spans the whole local cube quotient by valuation. At $3$ its image spans both local coordinates, since $3$ is a uniformizer and $2$ is a unit which is not a cube modulo $9$.

For $b=15q^j$ the ratio $q$ is a local cube at $2,3,5$ and at the real place. At $2,5$ the cube map on units is an automorphism and at $3$ one uses $q\equiv1\bmod9$. Scaling $x,y$ by a cube root of $q^{2j}$ and by $q^j$, respectively, identifies the curves with the original curve there, preserving the Kummer coordinate modulo cubes. Hence the dual-isogeny local conditions at $2,3,5$ are still full, and the local conditions for $\phi$ are zero by isogeny local duality.

At $q$ both minimal models have split type IV if $j=1$ and split type IV* if $j=2$. The discriminant valuations are respectively four and eight, and the leading unit in the constant coefficient is a square for each model since $-3$ is a square modulo $q$. In particular both component groups have order three. Equivalently the two curves are locally isomorphic at $q$ since $-27=(\sqrt{-3})^6$. The local isogeny ratio at $q\ne3$ is the quotient of their Tamagawa numbers, as the isogenies have degree prime to $q$ and give unit multipliers on the minimal differentials. As $\mu_3(\mathbf Q_q)$ has order three, $A_b(\mathbf Q_q)/\hat\phi A'_b(\mathbf Q_q)$ therefore has order three. Its image is the line of $30q^j$ since that class is represented by $T_b$ and has valuation $j\ne0\bmod3$.

For a choice of prime above $q$ in $K$, let $u\in W^\vee$ assign to each element of $W$ its cubic residue exponent at $q$. Changing the prime negates $u$, hence preserves its kernel. The $\hat\phi$-Selmer classes lie in the span of $2,3,5,q$, by the unramified conditions at the other finite places. Quotienting by the line of $30q^j$ removes the $q$-valuation uniquely. On $W$ the condition at $q$ is now just local cubeness. Thus
$$
 \operatorname{Sel}_{\hat\phi}(A'_b)
        =\langle 30q^j\rangle\oplus\ker(u:W\to\mathbf F_3).           \tag{5}
$$
When $u\ne0$, $\operatorname{Sel}_{\phi}(A_b)=0$. Indeed its elements are cyclic cubic characters of $\mathbf Q$ locally trivial at $2,3,5$, and unramified outside those primes and $q$. By Kronecker–Weber, or class field theory over $\mathbf Q$, a possible nontrivial character has conductor $q$ and is one of its two cubic Dirichlet characters. Its values at $2,3,5$ are the cubic symbols above, up to simultaneous inversion. At least one is nontrivial. This proves the claim.

## A fixed central extension for each plane

Fix a nonzero $u$ and write $W_0=\ker u$. Select a basis of $W_0$ represented by positive products of $2,3,5$, with Kummer cocycles $A,B$ valued in $\mu_3$. Use the exponents relative to $\zeta$ and write $h(g)=1$ or $-1$ for the action on $\mu_3$. Then $A\cup B$ takes values in $\mu_3^{\otimes 2}\simeq\mathbf F_3$ with trivial action, by multiplication of the exponents. Its global class is zero. Outside $2,3,5$ it is unramified, and the unramified quotient has cohomological dimension one. At each of $2,3,5$ local duality gives $H^2(\mathbf Q_v,\mathbf F_3)=0$ since $\mu_3(\mathbf Q_v)=1$. The real group has order prime to three. Finally the locally trivial subgroup of $H^2(\mathbf Q,\mathbf F_3)$ is dual to the locally trivial subgroup of $H^1(\mathbf Q,\mu_3)$, which is zero by valuations and the fact that $-1$ is a rational cube. We can therefore fix a continuous $\mathbf F_3$-valued cochain $\Gamma$ with
$$
                             d\Gamma=A\cup B.                        \tag{6}
$$

Let $M=K(\sqrt[3]{2},\sqrt[3]{3},\sqrt[3]{5})$, whose Kummer group over $K$ is $W^\vee$. The three classes are independent over $K$ by valuations, including the ramification index two at $3$. With $v_g\in W^\vee$ the vector of Kummer exponents, the map $g\mapsto(v_g,\Gamma(g),h(g))$ is a homomorphism into the group
$$
 (v,t,h)(v',t',h')=
     (v+hv',\,t+t'-A(v)B(hv'),\,hh').                               \tag{7}
$$
Here $A,B$ in the evaluations also denote the corresponding two characters of $W^\vee$. The minus sign gives the convention in (6). The image projects onto $W^\vee\rtimes\{\pm1\}$. In lifts of translations the central commutator is the alternating form $-A\wedge B$, nonzero because $A,B$ are independent. Thus the image contains the full order-three center over $M$, and has order $162$. Write $\widetilde M_{W_0}$ for the field. Its abelianization is exactly the order-two quotient with field $K$: the center lies in the derived group and complex conjugation acts as $-1$ on the translations modulo that center.

The cochain may be normalized unramified outside $2,3,5$. Over a further ramified prime $\ell$, inertia in (7) has image in the central $\mathbf F_3$. The tame inertia relation forces $\ell\equiv1\bmod3$. An appropriate power of a cubic Dirichlet character of conductor $\ell$ cancels that inertia; adding the sum of these characters to $\Gamma$ preserves (6). This normalization is available for each of the thirteen planes separately; only the plane determined by the actual $q$ enters its test.

At a prime with nonzero translation $u$ and $W_0=\ker u$, the restrictions of $A,B$ to $G_{\mathbf Q_q}$ are zero cocycles, since $\mu_3\subset\mathbf Q_q$ and their elements are cubes there. Hence $\Gamma$ restricts to an unramified character there. Write
$$                            t_q=\Gamma(\operatorname{Fr}_q)
                                      \quad\text{in }\mathbf F_3.     \tag{8}
$$
This is conjugacy invariant on the marked pair of translations $\{u,-u\}$: $u$ belongs to the radical of the commutator in (7), and conjugation by a lift of complex conjugation sends $(u,t,1)$ to $(-u,t,1)$. In particular nonvanishing in (8) is independent of the prime above $q$.

## Comparing the two actual three-descent pairings

We give the cochain comparison for the single prime, to specify which curve and which local term are measured. Its only general inputs are the descent pairing and its kernel. We use [Morgan–Smith, *Field change for the Cassels–Tate pairing*, Theorem 2.1 and Definition 2.2](https://doi.org/10.1007/s40993-024-00545-2), or the three-isogeny form of [van Beek–Fisher, §1](https://arxiv.org/pdf/1711.02432). It is related to the variation formula in [Koymans–Smith, Proposition 4.1](https://arxiv.org/pdf/2405.09311#page=30); the single-prime comparison used here follows below.

Write $\delta=\sqrt{-3}$ and $\zeta=(-1+\delta)/2$. Choose $\beta_b^3=-4b^2$ and put $R_b=(\beta_b,\delta b)$. This is a point of order three since the nonaxial factor of the three-division polynomial is $x^3+4b^2$. Moreover $(x,y)\mapsto(\zeta x,y)$ sends $R_b$ to $R_b+T_b$. For example the addition formula for $R_b-T_b$ gives $(\zeta^2\beta_b,\delta b)$. Thus $T_b,R_b$ form a basis of $A_b[3]$. If $\ell_b$ denotes the cubic Kummer exponent of $\beta_b$, then
$$
 gT_b=T_b,\qquad gR_b=h(g)(R_b+\ell_b(g)T_b).
$$
For $b=15q^j$ choose $\beta_b=\beta_{15}(\sqrt[3]q)^{2j}$. Let $\chi_q$ denote the $\mu_3$-valued Kummer cocycle of $q$ itself, distinct from the cubic Dirichlet character in the calculation of $\operatorname{Sel}_\phi$. We have $\ell_b-\ell_{15}=2j\chi_q$. The Weil identification of the quotient of (3) associated to the ordered pair $T_b,R_b$ differs from the exponent convention by a fixed nonzero factor independent of $b$, by the displayed scaling of the two points from $b=15$. In particular the following comparison has one common nonzero constant.

For a cocycle $A$ as above, choose the lift $f_b(g)=A(g)R_b$ to a one-cochain for (3), in additive exponent notation. Its coboundary in the $T_b$ coordinate is $\ell_b\cup A$, since $g$ acts on the second factor $A(g')$ by $h(g)$. For the descent pairing with $B$, choose a two-cochain $\epsilon_{15}$ with differential $(\ell_{15}\cup A)\cup B$ using the Weil evaluation. Absorb its common fixed normalization in the identification of the final $\mu_3$. For $b=15q^j$ take
$$
                   \epsilon_b-\epsilon_{15}=-2j\chi_q\cup\Gamma .    \tag{9}
$$
Indeed $d(\chi_q\cup\Gamma)=-\chi_q\cup A\cup B$ with the above graded convention. The local contribution to the pairing is the invariant of $(f_{b,v}-\phi_{b,v})\cup B_v-\epsilon_{b,v}$, taking the first difference in the $T_b$ coordinate, for a local Kummer cocycle $\phi_{b,v}$ lifting $A_v$.

At $2,3,5$ choose the embedding in the algebraic local closure so that $\sqrt[3]q$ maps to a cube root in the ground local field. Such embeddings can be selected independently at the places; conjugation of a local decomposition map does not change its invariant. Now $\chi_q|_v=0$ as a cocycle. The actual isomorphism between the local curves sends $T_{15},R_{15}$ to $T_b,R_b$ and transports the local Kummer lifts. The two contributions there agree, including (9). The same holds at the real place. At every other place outside $q$ the difference has zero invariant: the curves have good reduction, the degree-three maps are étale, and each local lift can be chosen unramified. In this difference all the fixed $\epsilon_{15}$ terms cancel and (9) is unramified. At $q$ both $A_v$ and $B_v$ vanish and the remaining difference of the local invariants is $2j\operatorname{inv}_q(\chi_q\cup\Gamma)$, in the one common normalization. The Kummer class of $q$ is the uniformizer, so its local pairing with the unramified character is the Frobenius value (8), with a possible common sign from reciprocity. The original pairing on $W_0$ vanishes because its classes in (4) come from rational points and hence lift to full three-Kummer classes. We conclude that for one $\eta\in\mathbf F_3^\times$,
$$
          \operatorname{CTP}_{15q^j}(A,B)=
                      \frac{\eta j t_q}{3}\pmod{\mathbf Z},
                                      \qquad j=1,2.                  \tag{10}
$$
In particular the two pairings on this common plane vanish together. The torsion class $30q^j$ in (5) lifts to $\operatorname{Sel}_3(A_b)$ as it comes from a rational point. When $t_q\ne0$ the pairing is nondegenerate on its complementary plane. Its radical on the three-dimensional group (5) is therefore exactly that torsion line. By the kernel theorem for (3), this radical is the image of the full $3$-Selmer group. Since $\operatorname{Sel}_{\phi}(A_b)=0$, the map from the full $3$-Selmer group to (5) is injective. Thus $\operatorname{Sel}_3(A_b)$ is exactly one rational torsion Kummer line. Its image in $\operatorname{Sel}_{3^\infty}(A_b)[3]$ is zero. This proves the first part of (1), including absence of nontrivial $3$-primary Tate–Shafarevich elements on either twist. The [published CM rank-zero converse, Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) at the prime three now gives the two asserted complex nonvanishings.

## The physical angular characters and the index-three window

Let $\mathcal C$ consist of the primes $q\equiv1\bmod18$, $u\ne0$ and $t_q\ne0$. This is a Chebotarev set in the fixed compositum of the thirteen extensions. Its count can be made one plane at a time with **no independence assumption between planes**. For a fixed plane its two nonzero annihilating vectors in $W^\vee$ account for $2/27$ of the primes in each permitted invertible progression. This follows since the maximal abelian subfield of $\widetilde M_{W_0}$ is $K$, and $q$ is split in $K$. Over either such vector the three values of $t$ are equally frequent; two are nonzero. The thirteen cases are disjoint, giving the claimed $13(2/27)(2/3)=52/81$.

The extension $K(\sqrt[3]q)/K$ is anticyclotomic, unramified outside the two primes over $q$. At the prime over three this uses $q\in(\mathbf Q_3^\times)^3$. At each prime over $q$ its tame character is nontrivial. It therefore gives one of the two cubic characters on the split angular group via $x_1/x_2$, with its square giving the other. More explicitly, the finite anticyclotomic quotient of conductor $q$ is $\mathbf F_q^\times/\operatorname{im}(\mu_6)$ in the first-over-second ratio, where the image has order three. This follows from the ring class description since $K$ has class number one. There are exactly two characters of order three because $9\mid q-1$, and both $\theta_{\pm(q-1)/3}$ are trivial on the displayed units and on the enlarged old sixfold mask. The local action on the two CM lines under the scaling $A_{15}\to A_{15q^j}$ is through the inverse cubic powers on the conjugate lines. Thus, up to their ordering, the two degree-one CM Hecke factors $\psi_{225}\theta_{\pm(q-1)/3}$ give precisely the two individual rational curves in (1). This identification introduces no character at $2,3,5$ or auxiliary Euler factor. At a fixed line it is a direct consequence of $(x,y)\mapsto ((\sqrt[3]q)^{2j}x,q^j y)$ and the original elliptic endomorphism $(x,y)\mapsto(\zeta x,y)$.

For $(q-1)/(q-1,L)$ divisible by three the actual allowed indices include $\pm(q-1)/3$. The [ordinary split angular transfer](2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md) at either index now gives (2), with the two positive-weight Euler factors and the estimate for the inner ball of the same ordinary Hermite data. One can take $q\equiv1\bmod270$ and $L=(q-1)/3$ to obtain the original index-three subgroup exactly.

For fixed $90\mid k$, set $b_3=v_3(k)$ and $c(k)=\sum_{d\mid k}\varphi(d)/\varphi(\operatorname{lcm}(3,d))$ as in the [native stride average](2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md). Then
$$
 \lim_{X\to\infty}\frac1{X\log X}
 \sum_{X<n\le2X}\ \sum_{\substack{q\in\mathcal C,\ q\le X\\
                            q-1\mid3kn,\ q-1\nmid kn}}\log q
       =\frac{52}{81}\,\frac{c(k)}{b_3+1/2}.                         \tag{11}
$$
Indeed for $e=(q-1)/(k,q-1)$ the index window requires $3\mid e$ and contributes $2X/e+O(1)$ indices $n$. Expand $(k,q-1)$ into the divisor sum of $\varphi(d)$. In each fixed progression $1\bmod\operatorname{lcm}(18,3^{b_3+1},d)$ the fraction $52/81$ is unchanged. Partial summation and the $O(1)$ total normalized floor error give (11): the replacement factor at three including the multiplier $2$ is $2\sum_{j=0}^{b_3}\varphi(3^j)/\varphi(3^{b_3+1})=1$, whereas its factor in $c(k)$ is $b_3+1/2$. The window (11) is disjoint from the index-two window $q-1\mid2kn$ with $q-1\nmid kn$, and from the native window $q-1\mid kn$.

## The shared cubic subfield in the simultaneous quadratic and cubic count

If $q\equiv1\bmod36$ and $6\mid(q-1)/(q-1,L)$, one can use either the [quadratic Cassels–Tate test](2026-12-10-the-cassels-tate-pairing-on-the-order-three-frobenius-classes-of-the-coefficient-225-curve.md) or (2). Their certified union has relative density $521/648$ in each fixed invertible progression contained in $1\bmod36$ (the density concerns the Frobenius tests, with the stride divisibility imposed for their application). We give the correlation because the quadratic and cubic probabilities cannot be multiplied independently.

Write $B_2=K(\sqrt[3]{15})$, the linear two-division field of $E$. It lies in $M$ by (4). For any of the planes, the quadratic governing extension $\widetilde M_2$ has degree $96$ over $K$ and $\widetilde M_{W_0}$ has degree $81$. Their common subfield thus has degree dividing three over $K$, so is exactly $B_2$. Their joint Galois group is the fiber product over $\operatorname{Gal}(B_2/\mathbf Q)=S_3$. Its maximal abelian subfield is still $K$. Here are details for also imposing the fixed progressions. The kernel over $B_2$ is the product of the two separate kernels. On the two-primary side the center is a commutator of elements of that kernel, and the two translation copies have zero coinvariants under the three-cycle. On the three-primary side the translations in this kernel form the plane $u(15)=0$ after quotienting by the cubic center. This plane has dimension two, strictly greater than the one-dimensional radical of $A\wedge B$. Thus a pure translation in this kernel and a lift of a suitable unrestricted translation have commutator equal to a nontrivial element of the cubic center, with trivial component in the other group. The remaining cubic translation quotient has zero coinvariants under complex conjugation. These computations kill the whole kernel in the abelianization, leaving just the sign of $S_3$. This proves the assertion about the abelian subfield.

Consequently one may count first the vector $u\in W^\vee$ under the fixed progression, then the quadratic translations and the cubic central character independently conditional on their common restriction to $B_2$. Again only one cubic plane at a time is used. The quadratic linear part is the identity for the nine vectors with $u(15)=0$. Given this linear part the quadratic test succeeds exactly on the independent translation pairs, with probability $6/16$. For the remaining eighteen vectors the linear part has order three and the quadratic test succeeds on half its lifts, including the fixed old local correction for that progression. The cubic test succeeds on two thirds of the lifts over each nonzero $u$ and has not been asserted at $u=0$. The proportion where both tests fail is therefore
$$
      \frac{1}{27}\frac58
      +\frac{8}{27}\frac58\frac13
      +\frac{18}{27}\frac12\frac13=\frac{127}{648}.
$$
This gives the stated $521/648$. In the exact index-six window $(q-1)/(q-1,kn)=6$, the analogous normalized logarithmic mass of this certified union is
$
                 \frac{521}{648}\,
                 \frac{c(k)}{(v_2(k)+1)(v_3(k)+1/2)}.
$
In fact $6\mid e$ is necessary and the congruence condition on $n$ then contributes $\varphi(6)X/e+O(1)$. In the divisor sum the replacements at two and three are $1$ and $1/2$ respectively, and $\varphi(6)=2$ cancels the latter factor. These are exclusions for nonnative support in the same original ideals. They leave the size of the contribution from the other primes, and the infinite-prime assertion for the fixed coefficient-225 curve, undetermined.


## The inert index-three components and localization at three

There is a complementary exact Selmer calculation on $q\equiv-1\bmod18$. We state the arithmetic conclusions separately from the analytic conclusion (1). For relative density $26/27$ in every fixed invertible progression contained in $-1\bmod18$,
$$
       \operatorname{Sel}_{3^\infty}(A_{15q^j}/\mathbf Q)
                        \simeq \mathbf Q_3/\mathbf Z_3,\qquad j=1,2.
                                                                        \tag{12}
$$
On a subset of relative density $2/3$ in the original progression, both localization maps in (12) to $A_{15q^j}(\mathbf Q_3)\otimes\mathbf Q_3/\mathbf Z_3$ are isomorphisms.

Indeed the positive rational unit $q$ is again a cube locally at all of $2,3,5$; this time $q\equiv-1\bmod9$. At $q$ all units in $\mathbf Q_q$ are cubes. The dual-isogeny local image contains $30q^j$ and hence is the entire one-dimensional local cube quotient. The first Selmer group for $\phi$ vanishes, since a cubic character of $\mathbf Q$ trivial at the old places cannot ramify at the only remaining prime $q\equiv-1\bmod3$. Thus (5) now holds with the entire three-dimensional $W$ in place of $\ker u$.

Use the three basis pairs from the ordered basis $2,3,5$ of $W$. For each pair choose (6) with the same normalization at the primes away from $30$. The single extension over $M$ obtained by adjoining all three cochains has center $\mathbf F_3^3$: commutators of lifts of the three pairs of basis translations give the three independent alternating coordinates. Its abelianization over $\mathbf Q$ is still the sign quotient $K$. Write an element over complex conjugation as $(v,t,-1)$, with $v\in W^\vee$ and $t$ in the three central coordinates as in (7). Conjugation by a translation changes $v$ to $v+2w$. One can and does make $v=0$. The resulting vector $t$ is unique on the conjugacy class: further translations preserving $v=0$ have $2w=0$ and are trivial, and the center and a lift of the pure sign with zero translation fix $(0,t,-1)$. The conjugacy classes indexed by these 27 possible $t$ have the same size. Thus every $t$ has relative density $1/27$ on each of the stated progressions by (4)'s abelianization argument applied to this extension.

This Frobenius marking selects the local embeddings at $q$ in which all three rational cube roots for (4) lie in $\mathbf Q_q$. Hence all three cocycles vanish there. Exactly as in (9)–(10), their three descent-pairing coefficients are given by $\eta j$ times the three entries of $t$. The uniformizer is now paired with an unramified $\mathbf F_3$-character by $H^1(\mathbf Q_q,\mu_3)\times H^1(\mathbf Q_q,\mathbf F_3)\to H^2(\mathbf Q_q,\mu_3)$, which does not require $\mu_3$ in the ground field. For $t\ne0$ this alternating form on $W$ has rank two, so its radical is a line $D_t$ common to both twists. Including the torsion class, (3) and the vanishing of the first isogeny Selmer group give $\dim\operatorname{Sel}_3(A_{15q^j})=2$. Its rational three-primary torsion maps to precisely the line generated by $30q^j$; the class has nonzero $q$-valuation and so the rational three-torsion point cannot be the triple of another rational point. The discrete Selmer group has therefore one-dimensional three-torsion. By the alternating perfect pairing on the finite quotient of $\Sha[3^\infty]$ by its divisible subgroup, the number of finite cyclic summands of the discrete Selmer group is even. This proves (12).

Finally the Kummer map at $3$ identifies the quotient by three with the whole dual-isogeny cube quotient there. In fact the $\phi$ local image is zero and $A'_b[\hat\phi](\mathbf Q_3)=\mu_3(\mathbf Q_3)=1$. The local point $T_b$ generates the three-primary local torsion: the quotient representation in (3) has no local rational elements, and the Kummer class $30q^j$ has valuation one at $3$, preventing divisibility of $T_b$ by three. Under (4) the map from $W$ onto the local cube quotient modulo this torsion line is surjective of rank one, the same for both twists since $q$ is a local cube. Its kernel is a fixed plane $H$ in $W$. When $D_t$ is outside $H$, the discrete Selmer localization is nonzero on its order-three subgroup and hence is an isomorphism. Each of the thirteen lines in $W$ occurs as $D_t$ for exactly two choices of $t\ne0$, and nine lines are outside $H$. This gives the claimed relative density $18/27=2/3$. On this set the rational cyclotomic CM main conjecture and specialization, as in [Burungale–Tian, Theorem 2.6 and equations (3.1)–(3.2)](https://annals.math.princeton.edu/2026/203-1/p01), likewise give a nonzero *ternary* finite localization of the Beilinson–Kato element of each twist. Here Poitou–Tate gives zero global $H^2$ because the strict kernel is zero, local $H^2$ vanishes by finiteness of local torsion, and the global relaxed $H^1$ is the one-dimensional finite line since its local image annihilates the already globally filled finite line. The cited specialization then gives a generator. These assertions refer to the cohomology at $3$. For a negative tame component the passage to its simple complex zero, needed to exclude the research prime $q$ from $J_m(L)$ by the [negative tame transfer](2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md), would require a rank-one comparison at the additive, CM-ramified prime three. Equations (12) and the localization computation make no such analytic inference.
