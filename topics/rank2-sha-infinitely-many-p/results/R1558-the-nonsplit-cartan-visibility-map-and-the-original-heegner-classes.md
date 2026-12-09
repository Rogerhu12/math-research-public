# R1558 — The nonsplit Cartan visibility map and the original Heegner classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md)。以下保留全部证明正文。

# A finite isogeny on the nonsplit Cartan Jacobian reading the original one-prime Heegner classes

Let $E=389{\rm a}1$, $N=389$, and let $\phi:X_0(N)\to E$ be the optimal parametrization taking infinity to zero. Fix a good prime $p>3$ for which $E[p]$ has surjective Galois representation and the pullback of a Néron differential has unit leading Fourier coefficient at infinity. These hypotheses exclude only finitely many primes independently of everything below. We allow good supersingular $p$. Let $q\nmid Np$ be a prime greater than three and assume
$$
             M=p^a\mid(q+1,a_q(E)),\qquad a\ge1.
$$
We construct over $\mathbf Q$ an abelian variety $B_q$, an isogeny $v_{q,a}:A_{q,a}\to B_q$ with kernel $E[M]$, and Heegner traces $P_F\in B_q(\mathbf Q)\otimes\mathbf Z_{(p)}$. For each imaginary quadratic $F$ in which $N$ splits and $q$ is inert, of discriminant prime to $Npq$ and different from $-3,-4$, one has
$$
      {\rm res}_{F/\mathbf Q}\,\partial_{v_{q,a}}P_F
                    =\kappa_{q,a}(E/F).                                      \tag{1}
$$
Here $\kappa_{q,a}$ is the original integral one-prime Kolyvagin class, using the cyclic generator specified below. Its order equals the order of the coset of $P_F$ modulo $v_{q,a}A_{q,a}(\mathbf Q)$ after localization at $p$. A nonidentity coset for just one pair $(F,q)$ at any depth $a$ implies finiteness of the whole usual $p$-primary Shafarevich–Tate group of this fixed curve.

## The Cartan cover and an integral descent

At $q$ use the modular curve $Y'$ of full frames up to simultaneous scalars, retaining the old cyclic subgroup of order $N$. Take the full rational model, including both geometric determinant components. Let $C=\mathbf F_{q^2}^{\times}/\mathbf F_q^{\times}$ embedded by its multiplication representation, $m=q+1$, $\tau$ a generator, and $Y=Y'/C$. This compact nonsplit Cartan modular curve is geometrically connected since the Cartan determinant is onto. The order-two normalizer on $Y$ is denoted by $w$, and the old Atkin–Lehner involution by $w_N$. They commute. Write $J=\operatorname{Jac}(Y)$.

For a framed point $z$ write $b(z)=\phi(z_{\rm old})$ and $b_i(z)=\phi(z_{\rm old}/\tau^i L_0)$, with the induced old cyclic subgroup. Choose the right frame action so that $b_i(\tau z)=b_{i+1}(z)$. The $q+1$ lines give $\sum b_i=a_q b$ as maps to $E$. The identity of correspondences on Jacobians gives this up to a constant, and the constant is zero at every cusp over old infinity. In fact all cusps of $X_0(N)$ are rational, hence map to zero by Manin–Drinfeld and $E(\mathbf Q)_{\rm tors}=0$. Put
$$
       B(z)=\sum_{i=0}^{m-1}i b_i(z),\qquad
       R(z)=(m/M)b_0(z)-(a_q/M)b(z).
$$
Then $B(\tau z)-B(z)=M R(z)$ and $\sum_i R(\tau^i z)=0$, integrally. The torsor $MT=B(z)$ on $Y'$ is equipped with the action
$$
                    (z,T)\longmapsto(\tau z,T+R(z)).
$$
Its $m$-th power is the identity. The quotient is an étale $E[M]$-torsor $\Xi$ on $Y$. Indeed the action is free on the nonelliptic open modular locus; at an elliptic point the effective geometric stabilizer has order dividing two or three, and at a cusp the geometric inertia of the projective full-level cover over the $q$-unmarked curve is unipotent of order dividing $q$. These stabilizers have order prime to $p$, so act trivially by translations on each fiber of the covering torsor. This is the descent criterion across the branch points in characteristic zero.

The old involution negates all $b_i$ since $w_N$ acts on the original newform by $-1$ and maps cusps to cusps. Thus $w_N^*\Xi=-\Xi$. To check the Cartan normalizer on the descended torsor, choose a representative sending line index $i$ to $j-i$. For $0\le i<m$ the sum of $i$ and the representative of $j-i$ is either $j$ or $j+m$ (choose $0\le j<m$). Consequently $B(wz)+B(z)=M U(z)$, with $U$ an integral combination of $b$ and the $b_i$ by the Hecke identity. Moreover
$$
          U(\tau z)-U(z)=R(z)-R(\tau^{-1}wz).
$$
Multiplication by $M$ gives this equality directly, and the possible constant in $E[M]$ is zero at a cusp of each component. The map $(z,T)\mapsto(wz,-T+U(z))$ therefore intertwines the deck generator with its inverse, proving $w^*\Xi=-\Xi$ after descent.

## The isogeny and its degree

Geometric monodromy of $\Xi$ gives a Galois-equivariant map $\Psi:J[M]\to E[M]$. We use the identification of the maximal abelian geometric fundamental group modulo $M$ with $J[M]$, induced by the Abel map and multiplication on $J$. For a degree-zero divisor $D$ over any number field, evaluation of $\Xi$ on $D$ is $\Psi_*\delta_M([D])$. This follows by pulling the multiplication torsor on $J$ back by the Abel map after choosing a base point; the remaining torsor from the ground field contributes its class times $\deg D$. Equivalently, subtract evaluations at two points and then take trace. The identity descends from any extension of degree prime to $p$ supplying a base point, by restriction and corestriction. Cusps defined over $\mathbf Q(\zeta_q)$ supply such points since $q-1$ is prime to $p$.

On each connected component of $Y'$ the pullback monodromy is induced by the homomorphism $B_*:\operatorname{Jac}(Y')\to E$ of that component. At some full cusp the differential
$$
                         \sum_i i\, b_i^*\omega
$$
is nonzero modulo $p$. In Tate coordinates there is one quotient of parameter $v^q$ and $q$ quotients with parameters $\zeta_q^j v^{1/q}$ for $0\le j<q$. Use cusps over old infinity, which stays infinity under all the prime-to-$N$ quotients. The assigned weights $w_j$ are the distinct indices among $0,\ldots,q$ after removing one entry. Modulo $p$ these are not all equal. The finite Fourier transform over $\overline{\mathbf F}_p$ is invertible, so $\sum_j w_j\zeta_q^{kj}\ne0$ for some $k\ne0$. Choose the cusp frame with this scaling of the unipotent parameter, allowing both determinant components. Explicitly, fix the canonical line in the frame and replace the identification of the other lines with the Tate lines by $j\mapsto kj$ using a diagonal frame change. The coefficient of $d(v^{1/q})$ is then this sum times the leading unit of $\phi^*\omega$. Quotient by frame scalars does not change the geometric cusp width $q$. This calculation takes place at good reduction since $p\nmid Nq$. If $B_*$ killed all $p$-torsion in characteristic zero it would factor through $[p]$ as a homomorphism, and its differential on the good model would reduce to zero. This contradicts the calculation.

It follows that $\Psi(J[p])$ is nonzero; irreducibility makes it all of $E[p]$. Multiplication by $p^{a-1}$ now gives $\Psi(J[M])=E[M]$. Let
$$
       B_q=(1-w)(1-w_N)J,\qquad
       A_{q,a}= B_q/\ker(\Psi|_{B_q[M]}).
$$
Both involutions act by minus on monodromy, hence the restriction still surjects (four is a unit). Multiplication by $M$ on $B_q$ induces $v_{q,a}:A_{q,a}\to B_q$ with kernel canonically $E[M]$, of degree $p^{2a}$. Its connecting map is the pushforward of ordinary Kummer by $\Psi$. The original $E$ does not occur as an isogeny factor of $B_q$ in characteristic zero: the unramified $q$-component of $E$ has at projective full level the permutation representation on $\mathbf P^1(\mathbf F_q)$, and the invariants under the nonsplit Cartan are constant and normalizer-even. This explains how a surjective finite torsion quotient can occur on an abelian variety with no rational map onto $E$.

## The rational Heegner points giving the quotient

Choose the orientation $\mathcal O_F/q\simeq\mathbf F_{q^2}$ and a prime above $N$. The conductor-one full-Cartan point $x$ is defined over $F[1]$. Its lifts to $Y'$ are defined over the ring class field $F[q]$: modulo the Hilbert class field the projective framing has Artin action of $(\mathcal O_F/q)^\times/\mathbf F_q^\times=C$. The stabilizer consists of principal generators scalar modulo $q$, exactly the ring-class condition. Identify $\tau$ with the Artin generator acting on these lifts, reversing the initial generator if necessary. Set $Z_F=\sum_{\mathrm{Pic}(\mathcal O_F)}[x^{\mathfrak a}]$. Complex conjugation changes the split $N$-orientation by $w_N$ and the inert $q$-orientation by $w$; any accompanying ideal class translates the whole sum bijectively. On lattices this follows by conjugating both actions of $\mathcal O_F$, using $a\mapsto\bar a$ on $\mathcal O_F/q$, and then replacing the chosen $N$-isogeny by its dual. Thus
$$
                  P_F=\tfrac14(1-w)(1-w_N)Z_F
                        \ \in B_q(\mathbf Q)\otimes\mathbf Z_{(p)}.
$$
The projected divisor has degree zero. Membership in the indicated summand follows by first subtracting an averaged degree-one cusp divisor invariant under both involutions, using only denominators prime to $p$.

Choose one lift $z_{\mathfrak a}$ of each summand. Its $q$-neighbour $b_0$ is the original Heegner point of conductor $q$. Over $F[q]$ the sum of the evaluated torsors is exactly the Kummer class of $\sum_{\mathfrak a}B(z_{\mathfrak a})$, the cyclic derivative of the lifted Heegner trace. Choice of lifts does not change this residue by the displayed difference formula. Restriction from $F$ to $F[q]$ is injective on $H^1(F,E[M])$: this ring class field is generalized dihedral over $\mathbf Q$, whereas the surjective residual image contains the perfect group $\operatorname{SL}_2(\mathbf F_p)$, which fixes no nonzero vector. Thus $E[M](F[q])=0$. This proves equality with the original descended class. The two involution signs prove (1), using the isogeny connecting map on the projected divisor. Restriction from $\mathbf Q$ to $F$ is injective at odd $p$, so even the order of the two sides agrees.

If a coset thus obtained is nonidentity, one member of the Kolyvagin system with at most one prime is nonzero. The least number of primes for nonvanishing is at most one. Kolyvagin's structure theorem bounds each complex-conjugation eigencorank of the usual Selmer group over $F$ by two, without an ordinarity assumption. In the rational eigenspace the two independent rational points already give corank two. This proves the asserted finiteness. It applies with $F$ varying with $p,q,a$. For the previous ordinary fixed BFH fields the alternating formula supplies the same output and precise valuations for all $q$.

Surjectivity on geometric torsion holds for every indicated $q$. The arithmetic test evaluates on the subgroup generated by the actual rational $P_F$. Its missing condition is that this subgroup survive in $B_q(\mathbf Q)/v_{q,a}A_{q,a}(\mathbf Q)$ for infinitely many distinct $p$. Nontorsion of an individual Heegner point over the complex numbers does not determine this integral index.

**References.** Kohen–Pacetti, [Heegner points on Cartan non-split curves](https://arxiv.org/pdf/1403.7801), §§2–3, for the rational Cartan model, reciprocity and the Cartan Gross–Zagier formula. Jetchev–Lauter–Stein, [Explicit Heegner Points](https://arxiv.org/pdf/0707.0032), §§3.1–3.4, especially Theorem 3.4, for the residual hypotheses, derivative descent and the two Selmer coranks. The [alternating Mordell–Weil formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) concerns the same original derivatives.


## 补证：The ordinary reciprocity function on the original Cartan Heegner traces

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-ordinary-locus-reciprocity-function-in-the-rational-cartan-isogeny-test.md)。以下保留全部证明正文。

# The ordinary-locus reciprocity function in the rational Cartan isogeny test

Let $E=389{\rm a}1$ and retain $\phi,q,M=p^a,F,Z_F,P_F$ from [the finite Cartan isogeny](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). In this note $p$ splits in $F$ and satisfies the good-prime hypotheses of Buium–Poonen for the fixed modular parametrization. We can take all sufficiently large such ordinary primes of $E$. Complete the maximal unramified extension of $\mathbf Z_p$ to $R$. Use the differential with normalized Fourier coefficient one. Changing to the fixed minimal differential multiplies the formulas by a fixed $p$-unit.

Let $G_p$ be the integral reciprocity function of Buium–Poonen on the formal ordinary modular locus with $j=0,1728$ removed. Their Theorem 3.17 uses $X_1(N)$. We use its pullback to a choice of generator of the old cyclic structure. All evaluations on canonical lifts descend to $X_0(N)$ since the parametrization does. Equivalently the function descends on the diamond-invariant open: its exact $t$-expansion is that of a trivial-character form, or one can average over the diamonds for $p\nmid\varphi(N)$. The target $E$ has no CM, hence cannot itself be a canonical lift. In their noncanonical-lift case the exact expansion and the reduced ordinary function are
$$
       G_p(t)=\sum_{(n,p)=1}\frac{a_n(E)}n t^n,\qquad
       \overline G_p=\frac{\theta^{p-2}\overline f_E}{{\rm Ha}^{p}},
       \qquad\theta=t\,d/dt.                                                \tag{1}
$$
For the second equality one uses the Katz ordinary weight-zero trivialization or the $t$-expansion principle. The numerator has weight $2+(p-2)(p+1)=p(p-1)$. The analytic germ in (1) is a single function of the fixed newform for each $p$, independent of the auxiliary prime and the quadratic field.

For each ideal class $\mathfrak a$ of $F$ choose a lift of its marked point to the projective full $q$-frame. Let $z_{\mathfrak a,i}$ be the old modular point of the quotient by its line $\tau^i L_0$. All these elliptic curves are canonical lifts at the fixed embedding into $R$: their CM orders are prime to $p$ and split at $p$, so all endomorphisms lift. More explicitly the ordinary CM $p$-divisible group splits by the two idempotents of $\mathcal O_F\otimes\mathbf Z_p$. Their ordinary reductions have endomorphism field $F$, so for the indicated $F$ none has $j=0,1728$. The level structures are prime to $p$. We have
$$
                    U_{q,p,a}(F)=
                 \sum_{\mathfrak a}\sum_{i=0}^q i G_p(z_{\mathfrak a,i})
                       \pmod {p^aR}.                                       \tag{2}
$$
This scalar is independent of the frame lifts after fixing the Artin generator and the two orientations.

Indeed the integral arithmetic differential character $\psi:E(R)\to R$ satisfies $G_p(z)=\psi(\phi z)$ at all these canonical lifts. This is the equality in the proof of Theorem 3.5, (4.77), prior to taking reductions. Consequently (2) equals $\psi(\sum_{\mathfrak a}B(z_{\mathfrak a}))$ modulo $p^a$. Changing a lift changes its argument by an actual $p^a$-multiple over the ring class field. In particular $U_{q,p,a}(F)\ne0$ gives a nonzero original class and finiteness of $\Sha(E/\mathbf Q)[p^\infty]$. For $a=1$ one can evaluate (2) entirely on ordinary reductions using the second function in (1). For $a>1$ use the genuine integral evaluations.

There is an all-depth converse for the fixed quadratic fields and primes of [the alternating formula](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) satisfying the split condition here. Keep its normalization of $W_q,P,Q,\lambda_p$. Then
$$
      U_{q,p,a}(F)=\lambda_p
       \bigl(W_q(Q)\psi(P)-W_q(P)\psi(Q)\bigr)\pmod {p^aR}.                \tag{3}
$$
Restriction to the ring class field identifies the Heegner Kummer class with the Kummer class of the stated Mordell–Weil combination. Their representatives therefore differ by a $p^a$-multiple there. The field is unramified at the marked $p$, so applying the same integral $\psi$ proves (3), including when the right side is zero. For a rational point $V$ its exact value is
$$
                  \psi(V)=\frac{1-a_p(E)+p}{p}\log_E(V).                  \tag{4}
$$
To see this first take a multiple in the formal group. The order-two character there is $(\varphi^2-a_p\varphi+p)\log_E/p$, with $\varphi$ unramified Frobenius, and the input lies in $\mathbf Q_p$. Divide back in characteristic zero. Hasse's bound gives $1-a_p+p\ne0$, and either rational nontorsion point has nonzero local logarithm. Thus $t=\min(v_p\psi(P),v_p\psi(Q))$ is finite. In the finite-$h$ case choose $a>h+t$, $h=v_p(\lambda_p)$, and realize the two marked Weil coordinates to isolate the entry of valuation $t$ by the joint Kummer choice in the alternating formula. Then (2) is nonzero. Conversely if $\lambda_p=0$, all (2) vanish at every allowed depth. This proves that some scalar (2) is nonzero exactly when the usual primary group is finite in that setting, retaining all positive finite values of $h$.

The first Fourier coefficient in (1) is a unit. The sum in (2) imposes both the cyclic derivative and the complete ideal-class trace. A unit coefficient before these operations gives no lower bound for their value. The geometric isogeny and its rational Heegner subgroup identify which traces are required.

**Primary source.** Buium–Poonen, [Independence of points on elliptic curves arising from special points on modular and Shimura curves, II](https://math.mit.edu/~poonen/papers/local.pdf), Theorems 3.5 and 3.17, Lemma 4.7, and identities (4.8), (4.77)–(4.79).


## 补证：The actual rank-one Heegner subgroup and its local isogeny index

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-analytic-rank-one-heegner-subgroups-and-the-local-index-in-the-cartan-isogeny-test.md)。以下保留全部证明正文。

# The analytic-rank-one Heegner subgroups and the local index in the Cartan isogeny test

Use the objects $Y,J,B_q,M=p^a,\Psi,P_F$ and the orientation of [the Cartan isogeny construction](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). Assume $E(\mathbf Q_p)[p]=0$. This holds at every indicated sufficiently large supersingular prime and every good ordinary prime with $a_p(E)\not\equiv1\bmod p$. We give a sufficient criterion involving local indices of nonzero Heegner points on analytic-rank-one modular factors with different conductor from $E$.

Write $\mathbb T$ for the algebra of integral common Hecke correspondences away from $Nqp$, acting on $B_q$. The torsion quotient satisfies
$$
                     \Psi T_l=a_l(E)\Psi\quad(l\nmid Nqp).                   \tag{1}
$$
To check the possible descent ambiguity, pull both sides back to the full-projective-frame cover. There the quotient on torsion is induced by the sum $B(z)$ of the degeneracy maps. The prime-to-$Nq$ correspondence transports the $q$-frame and commutes with every degeneracy map; as a correspondence on Jacobians the equality is exact upstairs. For one connected geometric component of the cover the cokernel of its map on abelian fundamental groups modulo $M$ is cyclic: after deleting the branch locus it is a quotient of the cyclic deck group of that component, and filling the punctures only takes a further quotient. Thus the image of the difference in (1) is cyclic. It is Galois stable, and the irreducible $E[p]$ contains no Galois-stable subgroup of order $p$. This proves (1), including integrally at depth $a$. It implies that vanishing at every $P_F$ forces vanishing after every integral Hecke correspondence, by functoriality of Kummer.

## A finite index in a known-rank factor

Let $C\subset B_q$ be the simple factor over $\mathbf Q$ attached to a Galois orbit of weight-two newforms $g$ of conductor precisely $Nq^2$, trivial character and signs $w_N=w=-1$. Use its embedded image inside $J$, so no unidentified isogeny denominator is discarded. Multiplicity is one by local newvector theory at $N$ and the Cartan newform isogeny at $q$. Let $K_g$ be its Hecke field of degree $d=\dim C$. Suppose $L'(g,1)\ne0$ and the root sign is minus. Write $e_g$ for the rational Hecke idempotent on $B_q$ cutting out $C$ and choose an integer $D>0$ with $D e_g\in\mathbb T$. Define
$$
                 H_C=\sum_F \mathbb T\,D e_g(4P_F)\ \subset C(\mathbf Q),
$$
where the fields satisfy the conditions of the Cartan construction. One may also impose $p$ split in $F$.

Some summand is nontorsion. Indeed for fundamental quadratic $\chi_F$ prime to $Nq$ with $N$ split and $q$ inert, the twist has sign plus because $\chi_F(-Nq^2)=-1$. Such seed characters exist by elementary prime progressions. Friedberg–Hoffstein's nonvanishing theorem with specified local components gives infinitely many such fields with $L(g\otimes\chi_F,1)\ne0$, including after prescribing splitting at $p$. The Cartan Gross–Zagier formula gives
$$
 \widehat h(e_gZ_F,e_gZ_F)>0
     \quad\Longleftrightarrow\quad
              L'(g,1)L(g\otimes\chi_F,1)\ne0,                               \tag{2}
$$
where writing positivity for the rational orbit means that its height is nonzero, or equivalently that its projection has nonzero height at a contributing embedding. In applying this formula one projects the degree-zero normalization of the complete Hilbert class trace, with the trivial ring class character. At the inert $q$ the Cartan order has units containing the unramified quadratic torus modulo scalars, the actual one-dimensional Cartan-fixed space is torus-fixed, and its trivial-character local period has positive norm. At $N$ the split Cartan-Heegner orientation is the standard split-newvector one. These are exactly the Cartan order and test described by Kohen–Pacetti in the proof of Theorem 3.7, applying Zhang's Theorem 6.1 to the isotypic projection inside the Jacobian. The two involution signs identify this projected trace with $e_gP_F$. This argument neither uses the fixed zero $L(E,1)$ nor requires an indivisibility assertion for the rank-one point.

In fact the closure of $H_C$ is open in $C(\mathbf Q_p)$. To see this, take a rational nontorsion point $U\in H_C$. The cyclic subgroup generated by $U$ is Zariski dense in $C$: its closure is defined over $\mathbf Q$, and a proper positive-dimensional identity component would contradict simplicity over $\mathbf Q$. No algebraic hyperplane in $\operatorname{Lie}C$ contains $\log U$, by the $p$-adic analytic subgroup theorem: such a hyperplane would contain the Lie algebra of a proper algebraic subgroup containing a nonzero multiple of $U$. Each of the $d$ eigenspaces of $K_g$ in the tangent space has multiplicity one, as seen on the differentials of the conjugate weight-two forms. Thus $\log U$ has nonzero component in each eigenspace. The vectors $\log(tU)$ for $t$ in an order of $K_g$ from $\mathbb T$ span a $d$-dimensional space over $\mathbf Q_p$: after scalar extension the evaluation matrix of a field basis under the $d$ embeddings is invertible and the diagonal entries from the logarithm are nonzero. This proves openness. In particular
$$
                       i_C=v_p[C(\mathbf Q_p):\overline{H_C}]
$$
is an actual finite integer for every such $(p,q,C,D)$. The same proof works for any finite sum of distinct multiplicity-one factors satisfying (2), by using integral multiples of the further rational Hecke projections to supply independent subspaces. One can use the smaller index coming from the joint subgroup before making the further projections.

## The finite flat comparison

Let $b_C\in[0,a]$ be defined by
$$
                    \Psi(C[M])=E[p^{b_C}].
$$
Any submodule of $E[M]$ stable under the Galois action is of this form: divide out its common power of $p$, reduce, use irreducibility, and apply Nakayama. The value zero is permitted. Let $A_C=C/\ker(\Psi|_{C[M]})$, where in this quotient only the finite kernel inside $C[M]$ is used. Its isogeny $v_C:A_C\to C$ induced by multiplication by $M$ has kernel $E[p^{b_C}]$. The group $C$ and its isogenous $A_C$ have good reduction at $p$. On their abelian schemes over $\mathbf Z_p$ this kernel is the standard finite flat $E[p^{b_C}]$. Indeed the kernel of an isogeny of abelian schemes is finite flat, and the generic isomorphism with $E[p^{b_C}]$ extends with its inverse by the full faithfulness of the generic-fiber functor on finite flat $p$-groups over an absolutely unramified DVR for $p>2$.

The length of the cokernel on invariant differentials equals the length of the conormal module of the kernel, namely $b_C$ (pullback by $[p^{b_C}]$ on $\omega_E$ is multiplication by $p^{b_C}$). Both reductions have the same number of rational points by isogeny over the residue field. The change of measure on the two compact groups now gives
$$
       [C(\mathbf Q_p):v_C A_C(\mathbf Q_p)]
          =p^{b_C}\,\# E[p^{b_C}](\mathbf Q_p)=p^{b_C}.                       \tag{3}
$$
The corresponding local Kummer map still has this image order after including $E[p^{b_C}]\hookrightarrow E[M]$, since $H^0(\mathbf Q_p,E[p^{a-b_C}])=0$. On $C(\mathbf Q_p)$ it is precisely $\Psi_*\delta_M$.

If the original one-prime class vanishes for every permitted $F$ at this $p,q,a$, (1) places $H_C$ in $v_CA_C(\mathbf Q_p)$, which is closed. Hence (3) proves the necessary bound
$$
                              b_C\le i_C.                                    \tag{4}
$$
Conversely the strict inequality $i_C<b_C$ forces at least one of the actual rational prime-conductor Heegner classes for $E$ to be nonzero, and gives finiteness of $\Sha(E/\mathbf Q)[p^\infty]$. All quantities in (4) concern the auxiliary modular factor, its finite flat congruence quotient, and conductor-one Heegner points. Neither the rank-two regulator of $E$ nor an order assumption on its Shafarevich–Tate group enters their definitions. For a certificate it suffices to upper bound $i_C$ by using finitely many actual Heegner traces and computing their local index, retaining $D$.

The result gives finiteness of the auxiliary index, not a bound uniform as $q$ varies. Geometric surjectivity on $B_q[M]$ does not imply $b_C=a$ on a chosen factor. Even when $b_C>0$, the integral Hecke projections and the Heegner-point index can contribute to $i_C$. Proving a favorable inequality for infinitely many distinct study primes remains necessary for this criterion.

**Sources.** S. Zhang, [Gross–Zagier formula for GL(2), II](https://archive.ymsc.tsinghua.edu.cn/pacm_download/355/9133-gzes.pdf), §6, and Kohen–Pacetti, [Cartan Heegner points](https://arxiv.org/pdf/1403.7801), §§2–3. Friedberg–Hoffstein, [Nonvanishing theorems for automorphic L-functions on GL(2)](https://annals.math.princeton.edu/1995/142-2/p04). Fuchs–Pham, [p-adic analytic subgroup theorem](https://arxiv.org/pdf/1502.00768), Theorem 2.2. For the extension of the finite flat kernel use Raynaud, *Schémas en groupes de type $(p,\ldots,p)$*, Corollaire 3.3.6.


## 补证：The exact image of each full tame inertial block

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-exact-image-at-each-tame-inertial-order-in-the-nonsplit-cartan-isogeny.md)。以下保留全部证明正文。

# The exact image at each tame inertial order in the nonsplit Cartan isogeny

Use the optimal curve $E=389{\rm a}1$, $N=389$, the double-minus subvariety $B=B_q$ of the Cartan Jacobian, and the surjection $\Psi:B[p^a]\twoheadrightarrow E[p^a]$ from [the Cartan isogeny](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). Suppose
$$
                 v_p(q+1)=a\ge1,\qquad p^a\mid a_q(E).
$$
For each sufficiently large $p$ and every $a$ there are such primes $q$. Indeed the full $p$-adic image of this fixed non-CM curve is $\operatorname{GL}_2(\mathbf Z_p)$ for all sufficiently large $p$. Prescribe Frobenius modulo $p^{a+1}$ conjugate to $\operatorname{diag}(1,-1+p^a)$ and apply Chebotarev.

Among the rational simple isotypic factors of $B$, let $B_t$ be the connected sum of those whose semisimple $q$-inertial characters have exact order $p^t$, for $1\le t\le a$. For a subset $S$ let $B_S=\sum_{t\in S}B_t$. These are abelian subvarieties over $\mathbf Q$: order of the inertial character is unchanged under conjugation of the coefficient field. All multiplicities of each isotypic factor are included. We prove the exact identity of Galois submodules
$$
                       \Psi\bigl(B_S[p^a]\bigr)=E[p^{|S|}].                 \tag{1}
$$
In particular every indicated inertial order occurs. At every such order there is a characteristic-zero modular factor contributing the residual eigensystem of $E$ (this last assertion is about a constituent or congruence, not an integral projection onto any preassigned individual eigenform).

## Annihilating the complementary rational factors

Every rational newform in $B$ has $q$-conductor exponent exactly two. One can use the Chen–Edixhoven isogeny in mixed level at $q$ and the fact that $q$-unramified representations have normalizer-even Cartan invariants, while unramified Steinberg has none (subtract the constants from the permutation representation on the lines). Equivalently, full principal level $q$ permits conductor at most two, and the anti-Cartan part removes the two lower exponents. All representations here have trivial central character. Use the associated two-dimensional $p$-adic representations in the rational Tate space, with $p\ne q$.

For clarity, choose an element $\sigma$ of inertia mapping to a topological generator of its tame quotient. When monodromy is zero, inertia acts through a finite group, and its determinant is trivial. If it had a nonzero invariant vector, semisimplicity and the determinant would make the entire finite inertia action trivial. Thus its invariants have dimension zero and the conductor-two equality forces Swan conductor zero. Its two eigenvalues on $\sigma$ are $\zeta,\zeta^{-1}\ne1$. Frobenius preserves this pair and raises it to the $q$-th power, so the order $d$ divides $q-1$ or $q+1$. Its action is annihilated by the cyclotomic polynomial $\Phi_d(X)$. For nonzero monodromy the representation has special type, i.e. an unramified special representation twisted on inertia by a finite scalar character whose square is trivial. Conductor two forces this character to be the nontrivial tame quadratic. On this part $(\sigma+1)^2=0$. These descriptions apply also to duals. Only $d=p^t$ for $1\le t\le a$ gives $p\mid\Phi_d(1)$, and then $\Phi_{p^t}(1)=p$.

Write $B_0$ for the connected sum of all remaining isotypic factors, excluding every pure $p$-order above. There is an integral polynomial $P_0(X)$ annihilating $V_pB_0$ at $X=\sigma$, with $P_0(1)\in\mathbf Z_p^\times$: take $(X+1)^2$ when needed and one $\Phi_d$ for every remaining finite order. Use the polynomial $1$ if no such factor occurs. We use the inertia operator on Tate modules only; the assertion requires no action of $\sigma$ by algebraic endomorphisms of $B$.

Now $\prod_{t\in S}\Phi_{p^t}(\sigma)$ annihilates $V_pB_S$, hence its integral Tate lattice and its $p^a$-torsion. The target $E[p^a]$ is unramified at $q$. Equivariance of $\Psi$ shows that the left side of (1) is killed by $p^{|S|}$. For the other direction act on $T_pB$ with
$$
                  U_S=P_0(\sigma)\prod_{t\notin S,\ 1\le t\le a}
                                       \Phi_{p^t}(\sigma).
$$
The image lies in $V_pB_S$ because the polynomial kills each complementary rational factor. Integrality puts it in
$$
                    T_pB\cap V_pB_S=T_pB_S.
$$
The equality follows from the torsion-free Tate lattice of $B/B_S$. Reducing the map modulo $p^a$ and using $\Psi$, its image is therefore contained in $\Psi(B_S[p^a])$. But on the unramified target $U_S$ acts as the $p$-unit $P_0(1)$ times $p^{a-|S|}$, and $\Psi$ surjects before this operation. This proves the opposite inclusion in (1). In particular none of the $B_t$ can be empty. The Hecke equivariance in [the local index comparison](../notes/2026-12-09-the-analytic-rank-one-heegner-subgroups-and-the-local-index-in-the-cartan-isogeny-test.md) shows that the restriction to $B_t$ has the residual Hecke eigensystem of $E$ in its support. Reduction of the finite torsion-free Hecke algebra then puts a characteristic-zero eigenpacket above this residual maximal ideal.

## The integral intersection and the rank-one test

Let $S_1,\ldots,S_u$ partition $\{1,\ldots,a\}$ and set $k=\max |S_i|$. The finite gluing module of the Tate lattices has a Galois-equivariant surjection
$$
  T_pB\Big/\Big(T_pB_0+\sum_i T_pB_{S_i}\Big)
        \ \twoheadrightarrow\ E[p^a]/E[p^k]\simeq E[p^{a-k}].              \tag{2}
$$
Indeed compose reduction modulo $p^a$ with $\Psi$ and quotient by $E[p^k]$. The numerator surjects, (1) kills the specified summands and $P_0(1)$ being a unit kills the image of $B_0$. In particular dividing into the $a$ individual pure-order factors loses a quotient of order $p^{2(a-1)}$. The depth-$a$ obstruction is an integral feature of their joint lattice.

At the nonanomalous primes of the [rank-one index test](../notes/2026-12-09-the-analytic-rank-one-heegner-subgroups-and-the-local-index-in-the-cartan-isogeny-test.md), restriction to a complete $B_S$ gives a local isogeny of exact cokernel order $p^{|S|}$, whether or not its modular factors have analytic rank one. If its factors are multiplicity-one primitive analytic-rank-one forms of conductor $Nq^2$ with the specified signs, the subgroup $H_{B_S}$ of integral Hecke projections of the actual rational Heegner traces is open locally by that proof. Thus simultaneous vanishing of all original one-prime classes forces
$$
                 v_p[B_S(\mathbf Q_p):\overline{H_{B_S}}]\ \ge |S|.
$$
This supplies the full geometric side of that inequality, including arbitrarily large depths. The assertion that the arithmetic index violates the inequality for infinitely many study primes remains open. A rank-one factor identified only over characteristic zero need not by itself carry the congruence: the restriction to a single pure inertial order can read at most one power of $p$.

**References.** Kohen–Pacetti, [Heegner points on Cartan non-split curves](https://arxiv.org/pdf/1403.7801), §§1.4 and 2, for the mixed-level newform correspondence and the three possible local types. The finite isogeny and the integral Hecke comparison are proved in the two linked notes.


## 补证：A fixed old-level projector on the genuine unramified quotient

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-fixed-level-389-hecke-operator-on-the-unramified-cartan-quotient.md)。以下保留全部证明正文。

# A fixed level-389 Hecke operator on the unramified Cartan quotient

Let $E=389{\rm a}1$ and $B=B_q$ as in [the Cartan isogeny](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). For $M=p^a$ define the finite Galois module
$$
  Q_{q,a}=B[M]\Big/\sum_{\gamma\in G_{\mathbf Q}}
                      \gamma(I_q-1)B[M],
$$
where $(I_q-1)B[M]$ denotes the sum over all inertia elements. This is the maximal quotient on which $q$-inertia acts trivially. The sum over all global conjugates is essential. The geometric map to $E[M]$ factors through it and the prime-to-$Npq$ Hecke algebra acts on it.

There is a fixed integral polynomial $P$ in the operators $T_l$ at primes $l\le65$, independent of $q,p,a$, with this property: for all sufficiently large $p$, $q>65$, $q\ne p$, on $Q_{q,a}$ the Fitting projector onto the invertible part of $P$ is exactly the projector to the generalized residual Hecke system of $E$. On every other residual system its action is nilpotent. The projector acts as the identity on the geometric quotient $E[M]$ for all depths in the Cartan construction. It can equivalently be written $\lim_{j\to\infty}P^{j!}$ on this finite module. The polynomial is fixed; an exponent realizing the idempotent need not be.

Here is the argument. Decompose the finite module under its commuting Hecke algebra and Galois action and take a simple constituent in characteristic $p$ over a residue field enlarged to $\overline{\mathbf F}_p$. The usual modular representations attached to the characteristic-zero constituents of $B$ give its residual eigensystem: the saturated Tate lattice is commensurable with the direct sum of modular Tate lattices, and residual semisimplifications are lattice independent (also with Hecke action). Projection to a finite quotient admits only these constituents. If the associated two-dimensional residual representation is irreducible, a nonzero constituent in $Q_{q,a}$ makes this residual representation unramified at $q$. Its determinant is cyclotomic. It is finite flat at $p$: take the subquotient of $p$-torsion from good reduction, using flat closure and quotient of finite flat groups over $\mathbf Z_p$ (Raynaud full faithfulness for $p>2$). At 389 the old cyclic level makes the characteristic-zero representation unramified or a twist of unramified Steinberg by an unramified character. Therefore its residual conductor divides 389. Serre's strong modularity theorem and the finite-flat weight rule give a weight-two form of level dividing 389 and trivial character with the same residual eigensystem. At weight two and prime-to-$p$ level use base change for regular differentials on the modular curve to lift a residual eigensystem to characteristic zero; alternatively use the classical-newform formulation of that theorem. There is no weight-two cusp form at level one.

For a reducible residual packet, a one-dimensional constituent in the quotient is unramified at $q$. Its partner is unramified there as well, by the cyclotomic determinant. At 389 inertia is unipotent before reduction, so both characters are unramified there. At $p$ each rank-one finite-flat character over an unramified base has inertial exponent zero or one, and the determinant fixes the pair. This can also be read directly from the ordinary and supersingular good-reduction local types in weight two (the niveau-two pair cannot split into global characters over $\mathbf Q$). Kronecker–Weber now gives the pair $1,\overline\chi_p$. Its Hecke values away from $389pq$ are $1+l$, those of the fixed weight-two Eisenstein series at level 389.

For explicit construction include the normalized level-389 Eisenstein system together with the fixed weight-two cusp newform orbits other than the orbit of $E$. Each such orbit $h$ has a prime $l_h\le65$ with $a_{l_h}(h)\ne a_{l_h}(E)$. Indeed the weight-two Sturm bound is $2(389+1)/12=65$; the good-prime multiplicative recurrences convert equality at all these primes into equality at the first 65 positive coefficients. For the Eisenstein series one can simply use $l=2$, where $a_2(E)=-2$. For $h$ cuspidal the constant coefficients both vanish. Take $P=\prod_h m_h(T_{l_h})$, where $m_h$ is the monic rational minimal polynomial of $a_{l_h}(h)$ (integral). Since $a_{l_h}(E)$ is rational and different, $P(E)=c$ is a nonzero integer. Outside the finitely many primes dividing $c$ and the primes at most 65, $P$ is a unit on the $E$-residue support and zero on every other residual eigensystem on the quotient just classified. The Fitting decomposition and the factorial powers give the assertion integrally. This use of a fixed bound does not assert that a modular form at level $389q^2$ is determined there by its first 65 coefficients.

There is a further necessary condition on the individual congruent characteristic-zero lifts furnished by [the exact inertial-order calculation](../notes/2026-12-09-the-exact-image-at-each-tame-inertial-order-in-the-nonsplit-cartan-isogeny.md). Let such a lift have pure inertial order $p^t$ and be congruent away from $389pq$ to $E$, with a place $\lambda$ of its coefficient field above $p$. Its residual representation is globally absolutely irreducible, hence isomorphic to $E[p]$ over the residue field, in particular unramified at $q$. On a stable integral lattice a tame generator at $q$ has matrix $1+\varpi_\lambda X$, determinant one, so
$$
           {\rm tr}(\sigma)-2=-\varpi_\lambda^2\det X\in(\varpi_\lambda^2).
$$
But its actual trace is $\zeta+\zeta^{-1}$ for a primitive $p^t$-th root $\zeta$. The real cyclotomic local subfield $K_t=\mathbf Q_p(\zeta+\zeta^{-1})$ lies in the local coefficient field, and $\zeta+\zeta^{-1}-2=(\zeta-1)^2/\zeta$ is a uniformizer of $K_t$. Consequently
$$
                  e(K_{g,\lambda}/K_t)\ge2,\qquad
                  [K_{g,\lambda}:\mathbf Q_p]\ge\varphi(p^t).
$$
This distinguishes genuine unramified residual lifts even among forms of the same characteristic-zero tame type. Mere congruence of their two inertial eigenvalues to one leaves open a residual transvection. An archimedean average over that whole type therefore does not implement the fixed projector above. The new assertions give a fixed residual filter on the correct quotient and a degree constraint. They do not assert a bound on the index of the actual Heegner traces under its Cartan isogeny.

**Primary references.** Khare–Wintenberger, [Serre's modularity conjecture I](https://www.math.ucla.edu/~shekhar/papers/results.pdf), Theorem 1.2, and its proof with Part II. For the mixed level see Kohen–Pacetti, [Heegner points on Cartan non-split curves](https://arxiv.org/pdf/1403.7801), §2. For comparison Lawrence, [Nonvanishing of Central Derivatives of Modular L-series in Level $q^2$](https://arxiv.org/pdf/2010.12999), §1, treats the Rankin derivative averaged over prime-squared level, with no localization at this residual system.


## 补证：The entire integral unramified Cartan block is the original Tate representation with multiplicity

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-integral-mordell-weil-representation-on-the-entire-unramified-cartan-block.md)。以下保留全部证明正文。

# The integral Mordell–Weil representation on the entire unramified Cartan block

Let $E=389{\rm a}1$, $N=389$, $B=B_q$, $M=p^a$, with the hypotheses of [the Cartan isogeny](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). Use the actual maximal $q$-unramified quotient $Q_{q,a}$ of $B[M]$, obtained by killing the images of all global conjugates of $I_q-1$. Write $D$ for its generalized residual $E$-Hecke block, isolated by [the fixed level-389 projector](../notes/2026-12-09-a-fixed-level-389-hecke-operator-on-the-unramified-cartan-quotient.md). For all sufficiently large $p$, with fixed exceptions independent of $q,a$, there is a finite abelian $p$-group $X$ with trivial Galois action such that
$$
           D\simeq T_pE\otimes_{\mathbf Z_p}X,\qquad
           T_l|_D=a_l(E)\quad(l\nmid Npq).                                 \tag{1}
$$
The multiplicity group $X$ need not be free over $\mathbf Z/p^a$. Intrinsically it is $\operatorname{Hom}_{\mathbf Z_p[G_{\mathbf Q}]}(T_pE,D)$ with evaluation giving (1). In the situation of the geometric surjection $D\to E[M]$ its exponent is $p^a$ and it has a direct summand $\mathbf Z/p^a$.

## The fixed minimal deformation problem

Put $V=E[p]$. The residual image is full for large $p$, so $V$ remains absolutely irreducible on the quadratic subfield of $\mathbf Q(\mu_p)$. At $N$ it is genuinely ramified unipotent for $p$ prime to the valuation of the minimal discriminant, by Tate uniformization. At $p$ it is finite flat. Use the semistable weight-two minimal deformation problem with cyclotomic determinant, finite flat at $p$, unramified outside $Np$, minimal semistable at $N$. The Wiles–Taylor–Wiles minimal theorem identifies its universal ring over $\mathbf Z_p$ with the corresponding minimal Hecke algebra. Its characteristic-zero level is $N$: the residual conductor at $N$ is one and the condition is finite flat at $p$. The finite set of other weight-two newform systems at this fixed level is distinguished from $E$ away from $Np$ for all sufficiently large $p$ (for instance use the fixed Sturm separation in the linked note). Thus the minimal Hecke algebra is $\mathbf Z_p$ itself, and the universal representation is $T_pE$. This uses the integral minimal theorem, including its finite-Artin coefficient functor, not only modularity of characteristic-zero lifts. The full residual image supplies the Taylor–Wiles restriction hypothesis; there is no auxiliary ramification in this minimal problem.

We explain why this theorem can actually be used on $D$, without treating $D$ itself as a free rank-two deformation. Its Galois composition factors are all $V$ by the definition and preceding identification of the block. It is finite flat at $p$: $B$ has good reduction there; finite subgroups and finite quotients are handled by flat closure and quotient over $\mathbf Z_p$. The resulting finite flat generic-fiber category over this absolutely unramified DVR is closed under subquotients, and the generic-fiber functor is fully faithful for $p>2$. At $N$ every factor of $B$ has semistable reduction, since the old cyclic level has exponent one at $N$. For inertia elements $s,t$ one has $(s-1)(t-1)=0$ on the rational Tate space, hence on its lattice and on $D$. All other places except $p$ are unramified on $D$, including $q$ by its definition.

## A faithful algebra and its two columns

Let $R$ be the image of $\mathbf Z_p[G_{\mathbf Q}]$ in $\operatorname{End}_{\mathbf Z_p}(D)$; assume $D\ne0$. This is a finite ring. Since $D$ is faithful and every composition factor is $V$, its quotient by its Jacobson radical is $M_2(\mathbf F_p)$: on $V$ this is the full image, and the ideal killing every composition factor acts nilpotently on the whole composition filtration. Lift the two diagonal matrix idempotents through the nilpotent radical. The off-diagonal equivalences lift as well: lift the off-diagonal matrix units in the two corners; their products are the corresponding identities modulo the radical, hence invertible in the corners, and one adjusts one lift by the inverse to make the products identities. Consequently $R=M_2(S)$ with $S=e_{11}Re_{11}$ local, residue field $\mathbf F_p$. No commutativity of $S$ has been assumed.

For any commutative ring quotient $S'$ of $S$, the map $R\to M_2(S')$ gives a free rank-two Galois representation, reducing to $V$ when $S'$ is local and residue $\mathbf F_p$. Each of its columns is a subquotient of a finite direct sum of copies of $D$. Indeed the left regular module $R$ injects into $D^{\,|D|}$ by $r\mapsto(rd)_{d\in D}$; the group acts on the left in both modules. Now take the ring quotient and one column. This proves the finite-flat condition for the actual resulting deformation and all its coefficient quotients. It also proves unramifiedness away from $Np$ and the two-inertia relation at $N$.

For completeness check the minimal line at $N$ over the commutative local coefficients just considered. Choose $s$ so that $\bar s-1$ has rank one. A column of $U=s-1$ is primitive, and $U^2=0$. In rank two it follows that $\operatorname{im}U=\ker U$ is the line generated by that column: use it as first basis vector, on which $U$ vanishes, and the other column must have primitive first component and zero second component by $U^2=0$. All $t-1$ for $t$ in inertia kill this line and map into it by the two-inertia relation. The line is the full common invariant submodule and is Frobenius stable. This is the original minimal semistable condition, with nontrivial residual extension.

The determinant condition admits a direct check. For every good $l\nmid Npq$ the Eichler–Shimura relation on $D$ gives
$$
                  F_l+lF_l^{-1}=T_l\ \in Z(R),                               \tag{2}
$$
where $F_l$ is an arithmetic Frobenius. Centrality follows from the rational Hecke action commuting with Galois; the equality itself puts the operator in $R$. In each quotient $M_2(S')$, (2) is scalar. Cayley–Hamilton says $F_l+(\det F_l)F_l^{-1}$ is scalar as well. If the residual $F_l$ is nonscalar, an off-diagonal entry of its inverse or the difference of its diagonal entries is a unit, forcing $\det F_l=l$ in $S'$. By Chebotarev in the finite extension carrying both this representation and the cyclotomic character modulo the coefficient characteristic, the determinant agrees with the cyclotomic character on every element of nonscalar reduction. For an element of scalar reduction multiply by one with nonscalar reduction; the product is nonscalar, giving the equality for the original element too. Thus we have verified the fixed determinant without imposing it on an arbitrary multiplicity module.

If $\bar S=S/pS$ had nonzero radical $\mathfrak r$, then $\mathfrak r/\mathfrak r^2\ne0$. The coefficient field $\mathbf F_p$ is central in $\bar S$. Any nonzero linear functional from this cotangent space to $\mathbf F_p$ therefore gives a surjection $S\to\mathbf F_p[\epsilon]/\epsilon^2$, even if $\bar S$ was noncommutative. The free two-column deformation over the dual numbers is minimal by the preceding checks, so the minimal theorem makes it conjugate to the constant scalar extension of $V$. The $\mathbf Z_p$-algebra generated by the latter Galois image is a conjugate of $M_2(\mathbf F_p)$, whereas the images of the group and the scalars generate the entire quotient $M_2(\mathbf F_p[\epsilon]/\epsilon^2)$ by construction. This contradiction gives $S/pS=\mathbf F_p$. Nakayama for the finite $\mathbf Z_p$-module $S$ now says that $1$ generates it, hence $S=\mathbf Z/p^d$ for some $d\le a$.

Apply the same free-column and determinant argument once more, this time with $S'=S$. Minimality identifies the representation in $M_2(\mathbf Z/p^d)$ with $E[p^d]$. The matrix units then give $D\simeq T_pE\otimes e_{11}D$, allowing all elementary divisors of $e_{11}D$. This gives (1), including the Hecke action by (2). The full matrix image identifies the intrinsic multiplicity group and the evaluation map as asserted. A Galois-equivariant surjection to $E[p^a]$ amounts to a surjection $X\to\mathbf Z/p^a$, which splits because $X$ is killed by $p^a$.

Thus all equivariant maps from $B[M]$ to $E[M]$ form exactly the dual of this finite multiplicity module. No semisimplicity over $\mathbf Z/p^a$ or freeness of the ambient Jacobian over its Hecke algebra has entered the proof. The theorem determines the representation carried by the quotient. It leaves the evaluation of the rational Cartan Heegner traces in that multiplicity space as an arithmetic problem.

**References.** Wiles, [Modular elliptic curves and Fermat's last theorem](https://www.wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf), Chapters 1–3, and Taylor–Wiles, *Ring-theoretic properties of certain Hecke algebras*. For the exact minimal functor and minimal Hecke algebra see Edixhoven, [Rational elliptic curves are modular](https://www.numdam.org/item/SB_1999-2000__42__161_0.pdf), Definition 3.3 and §§3–4. For comparison Boston–Lenstra–Ribet, [Quotients of group rings arising from two-dimensional representations](https://math.berkeley.edu/~ribet/Articles/blr.pdf), treats the field-coefficient characteristic-polynomial criterion. The faithful-column argument above verifies the required integral deformation conditions here.


## 补证：Every Cartan multiplicity coordinate lies in each primitive strict rational Selmer line

完整补证原稿见 [来源笔记](../notes/2026-12-09-every-cartan-multiplicity-coordinate-is-constrained-by-the-strict-rational-selmer-line.md)。以下保留全部证明正文。

# Every Cartan multiplicity coordinate is constrained by the strict rational Selmer line

Retain $E=389{\rm a}1$, the nonsplit Cartan abelian variety $B=B_q$, $M=p^a\mid(q+1,a_q(E))$, $R=\mathbf Z/M$, and the conductor-one Heegner trace $P_F\in B(\mathbf Q)\otimes\mathbf Z_{(p)}$ in [the original isogeny test](../notes/2026-12-09-a-finite-isogeny-on-the-nonsplit-cartan-jacobian-reading-the-original-one-prime-heegner-classes.md). Take $p$ sufficiently large, good ordinary or supersingular, with the fixed exclusions there and $p\nmid N(N^2-1)\operatorname{ord}_N(\Delta_E)$ for $N=389$. In particular the global $p$-adic image is full. The allowed imaginary quadratic $F$ has $N$ split, $q$ inert, discriminant prime to $Npq$ and units $\{\pm1\}$.

For **every** Galois-equivariant $\mu:B[M]\to E[M]$, set $c=\mu_*\delta_M(P_F)\in H^1(\mathbf Q,E[M])$. These maps are exactly the dual multiplicity coordinates from [the integral unramified block](../notes/2026-12-09-the-integral-mordell-weil-representation-on-the-entire-unramified-cartan-block.md). Write
$$
       S^0=\ker\{\operatorname{Sel}_M(E/\mathbf Q)
                                   \longrightarrow E(\mathbf Q_q)/M\}.
$$
For every $y\in S^0$ of order $M$ we prove
$$
                              c\in R y.                                     \tag{1}
$$
Thus any nonzero coordinate at any depth implies finiteness of the whole usual primary group. If that group is finite of exponent $p^e$, then all coordinates satisfy
$$
                         \operatorname{ord}(c)\mid p^{a-\min(a,e)}.         \tag{2}
$$
Use $e=0$ for the trivial group. Formula (2) only supplies the exponent as a common divisibility factor. It does not identify all these coordinates with the distinguished derivative times a unit, or give the half-length of a noncyclic symplectic quotient.

## Auxiliary primes carrying the original multiplicity map

Use the full Hecke algebra at level $N,q$. Let $e_{\mathfrak m}$ be its $p$-adic idempotent at the residual system of $E$; multiple characteristic-zero packets and nilpotents modulo $p^a$ are allowed. For good $l$, Eichler–Shimura gives $\mu T_l=a_l(E)\mu$ by applying $\mu$ to $F_l+lF_l^{-1}$. Thus $\mu$ factors through $e_{\mathfrak m}B[M]$. Choose an integral polynomial in global Hecke correspondences, denoted by $\Theta$, acting as this idempotent on $B[M]$: the integral algebra is dense in its $p$-adic completion. We allow auxiliary primes $l$ whose arithmetic Frobenius is a conjugate of complex conjugation in the joint extension given by $F$, $E[M]$, and $e_{\mathfrak m}B[M]$. Then $l$ is inert in $F$, $M\mid l+1$, and $T_l\Theta$ annihilates all of $B[M]$ because $F_l^2=1$ on this block. Hence $T_l\Theta/M$ is an integral endomorphism of $B$: an endomorphism killing the entire kernel of multiplication factors through multiplication. This uses no lift of $\mu$ to the next power of $p$ or to a morphism of abelian varieties.

Here is the marked choice of these auxiliary primes. Put $L=F(E[M],e_{\mathfrak m}B[M])$. Restriction $H^1(F,E[M])\to\operatorname{Hom}(G_L,E[M])$ is injective. The residual image over $F$ is full (the only possible quadratic intersection of the full division field is the quadratic cyclotomic field ramified at $p$). An element of $G_F$ reducing to $-I$ on $E[p]$ acts by $-1$ on each residual composition factor of the indicated Hecke block, which is a copy of $E[p]$. Raising to a sufficiently high odd $p$-power makes it exactly $-I$ on both finite modules. Its image is central in $\operatorname{Gal}(L/F)$ and its difference from one is invertible on $E[M]$, giving the assertion by Sah's lemma.

For a finite list of classes, the joint image of evaluation on $G_L$ is stable under the full matrix algebra on the two coordinates: the full $\operatorname{GL}_2(R)$ is the image over $F$ and generates $M_2(R)$ additively as an algebra. Thus this image is $R^2\otimes U$ for a submodule $U\subset R^k$. The annihilator of $U$ is exactly the relations among the $k$ classes by the restriction injection. Since $R$ is a finite self-dual principal ideal ring, $U$ is the full dual of their span inside $R^k$. For example this follows by putting $U$ in Smith form and taking the double annihilator. If the classes have definite conjugation signs, the square of a lift of $c_{\rm conj}g$ with $g\in G_L$ evaluates on the positive classes by $1+c_{\rm conj}$ and on the negative classes by $1-c_{\rm conj}$ acting on $E[M]$. Both projections have a unit factor two. The positive and negative submodules have no mutual relations. Chebotarev thus realizes any prescribed compatible scalar functionals on the two signs along their respective Frobenius eigenlines, while keeping the full Frobenius condition on $L$.

## The two derivative operations and local comparison

At conductor $n=1,l$, or $l l'$ prime to $Nqp$, take compatible CM points $x_n$ on the same Cartan modular curve with the same orientations. Write $U_n$ for their double-minus projected divisor classes before the ideal-class trace (suppress the common factor $1/4$). They lie in $B(F[n])\otimes\mathbf Z_{(p)}$. One may subtract a rational degree-one cusp cycle before applying $(1-w)(1-w_N)$ by averaging over the two involutions; its denominator is prime to $p$ and its projected class is zero. At an auxiliary inert $l\mid n$ the norm relation from conductor $n$ down to $n/l$ is $T_l U_{n/l}$. The reductions at $l$ satisfy $\widetilde U_n=F_l\widetilde U_{n/l}$ for compatible points and primes. Indeed the $l+1$ neighbors form one cyclic ring-class orbit. At inert $l$ the reduced CM elliptic curve is supersingular, the $l$-isogeny in the chosen edge reduces to relative Frobenius, and it carries every prime-to-$l$ level structure along it. Both involutions and all the Hecke operators used in $\Theta$ commute with this reduction (choose the auxiliary primes outside the finite support of $\Theta$). The modular norm and conjugation formulas are also those of Kohen–Pacetti, Propositions 3.3 and 3.4.

For a generator $\tau_l$ of the local ring-class kernel put $D_l=\sum_{i=0}^l i\tau_l^i$ and $D_n=\prod_{l\mid n}D_l$. Over $F[n]$ start with the Kummer class of $D_n\Theta U_n$. It has a descent over $F[1]$ with coefficients in $B[M]$ by using the actual correction
$$
 R_{l,n}=\frac{l+1}{M}D_{n/l}\Theta U_n-
                 \frac{T_l\Theta}{M}D_{n/l}U_{n/l},\qquad
 (\tau_l-1)D_n\Theta U_n=M R_{l,n}.                                      \tag{3}
$$
The norm of $R_{l,n}$ along $\tau_l$ is zero. If $n=ll'$, then $(\tau_{l'}-1)R_{l,n}=(\tau_l-1)R_{l',n}$: expanding gives the same four terms, with the two commuting Hecke operators and the factors $l+1,l'+1$. These identities equip the division torsor with a true action of the product of the cyclic groups and descend it. Push by $\mu$ and corestrict from $F[1]$ to $F$ to obtain $c_n\in H^1(F,E[M])$. Divisors localized at $p$ cause no ambiguity: one can clear all the finitely many denominators prime to $p$ first and invert the same common integer modulo $M$. At $n=1$ the result is the restriction of $c$, up to the common normalization unit.

The class $c_n$ has sign $(-1)^{\#\{l:l\mid n\}}$. Indeed the two old involutions contribute the combined sign plus, conjugation inverts the ring class action, and $D_l(\tau_l^{-1})\equiv-D_l(\tau_l)\bmod M$. The ideal-class trace removes translation by the old conjugating class, since the descended residue is invariant under the kernel. These assertions may be checked after restriction to $F[n]$: the generalized dihedral extension has no $E[p]$-invariants, so restriction with the target coefficients is injective. Away from $q$ and the primes dividing $n$ the classes are usual finite classes. At good primes away from $p$ use good reduction and unramified descent; at $p$ the ring class extension is unramified, the Kummer torsor of an integral point is finite flat, its translations in (3) are integral by properness, and $\mu$ extends on the finite flat kernels by Raynaud. Thus étale descent of the flat torsor and corestriction put the result in the usual finite group at $p$. At split $N$ the local cohomology of $E[M]$ vanishes for the fixed exclusions (Tate uniformization, self-duality and the local Euler characteristic formula). The argument below pairs at $q$ only with a strict class.


At each $l\mid n$, identify $E[M]$ in the good reduction and use an inertia lift inducing $\tau_l$. Its singular evaluation on the descended torsor is $-\mu(\widetilde R_{l,n})$: the inertia action on the reduction of an $M$-division point is trivial. The prime $(l)$ splits completely in $F[n/l]/F$, since it is the principal ideal of a rational scalar prime to $n/l$, so the remaining derivatives and the Picard corestriction can be compared prime by prime. If $V$ is an $M$-division of $\widetilde{D_{n/l}U_{n/l}}$, then
$$
 \widetilde R_{l,n}=\big((l+1)F_l-T_l\big)\Theta V
                 =l F_l^{-1}(F_l^2-1)\Theta V .
$$
Indeed each first expression uses the integral operators from (3), and the last equality is Eichler–Shimura. Independence of the division point also follows from $(F_l^2-1)\Theta B[M]=0$. This proves the finite-to-singular relation in the actual two successive auxiliary variables,
$$
       c_n^{\rm sing}(\tau_l)
               =-l F_l^{-1} c_{n/l}^{\rm fin}(F_l^2).                       \tag{4}
$$
The formula is in corresponding local markings, after the harmless common conductor-one normalization. A change of a cyclic generator changes the corresponding comparison by a unit. In particular (4) is an isomorphism of the relevant finite and singular lines, including their orders. At an auxiliary $l$, the $+$ and $-$ finite eigenspaces are the $+1$ and $-1$ lines of $F_l$ on $E[M]$. For a singular evaluation the two signs exchange: conjugation raises the tame generator to the $l$-th power and $l\equiv-1\bmod M$. Thus local Tate duality pairs the finite and singular lines of the same conjugation sign perfectly (finite with finite is zero). In particular an element of order $M$ in the finite line pairs nontrivially with any nonzero singular coordinate of that sign.

## Reciprocity and the common divisor

Restrict a primitive $y\in S^0$ to $F$, using the injection on $p$-cohomology and the positive conjugation sign. If $c\notin Ry$, a linear functional on $Rc+Ry$ vanishes on $y$ and is nonzero on $c$. This holds even if $c$ has nonmaximal order, by the separating duality over $R$. Choose $l$ with this functional as its marked evaluation. Then $y$ is locally zero, and (4) gives $c_l$ a nonzero singular coordinate at $l$. This negative class is therefore globally nonzero. Choose $l'\ne l$ with nonzero finite evaluation of $c_l$ and finite evaluation of order $M$ on $y$, which is possible since their signs differ. Pair the positive class $c_{ll'}$ and $y$ over $F$ by global Tate reciprocity. At $l'$ their pairing is nonzero by (4) and the perfect pairing just described. At $l$ the class $y$ is zero. At $q$ it is zero by strictness. At every remaining place both conditions are finite and self-annihilating, or the local group is zero. The single nonzero invariant contradicts reciprocity. Restriction to $F$ identifies the positive group with the group over $\mathbf Q$, proving (1).

The group $E(\mathbf Q_q)/M$ is cyclic of order $M$: on $E[M]$ the arithmetic Frobenius has characteristic polynomial $X^2-1$, and its two roots differ by a unit. A saturated pair in $E(\mathbf Q)$ therefore always gives a primitive strict $y$ at depth $a$, by Smith reduction of the one-row localization. In particular (1) puts $c$ in the actual rational Mordell–Weil line at that depth. If the primary Tate–Shafarevich group is infinite, its divisible subgroup has positive corank. The usual Selmer group then has a divisible subgroup of corank at least three. Its $M$-torsion lifts to a free $R^3$ in $\operatorname{Sel}_M$, since $E(\mathbf Q)[p]=0$. The one cyclic localization leaves two independent free basis directions in $S^0$. Their cyclic spans meet in zero, forcing $c=0$ at every depth.

Suppose instead that the primary group is finite of exponent $p^e$. The image of $S^0$ in $\Sha(E/\mathbf Q)[M]$ has cyclic cokernel. The latter group has paired elementary divisors by the perfect alternating Cassels–Tate pairing on the finite primary group. Its image from $S^0$ consequently contains an element of order $p^{\min(e,a)}$: project onto the two largest equal factors and use that a quotient by this image is cyclic. Lift such an element to $z\in S^0$. Choose a primitive strict rational Mordell–Weil class $y$ as above. Some $u\in R^\times$ makes $y+uz$ primitive, since at most one nonzero residue for $u$ can cancel $p^{a-1}y$. Now $c\in Ry\cap R(y+uz)$ by (1). Projecting an expression $c=b(y+uz)$ to $\Sha[M]$ gives $p^{\min(a,e)}\mid b$, proving (2).

For this conclusion the nonsplit Cartan map need not be the visibility epimorphism. Every multiplicity functional is tested on the original class-group trace with the same two auxiliary comparisons. If $p$ is ordinary in the fixed deep-prime alternating formula, the distinguished visibility coordinate with the auxiliary quadratic twist of rank one realizes the existing bound with half the length of the finite primary group. Thus, on ranging over choices of the maps and marks, the common valuation is at least the exponent valuation and at most that half-length whenever a sufficiently deep native unit minor is available. These bounds agree for a single pair of cyclic elementary divisors. The argument gives no upper bound on the number of exceptional study primes.

The geometric CM norm and reduction relations used here are the modular-curve relations in [Kohen–Pacetti](https://arxiv.org/abs/1403.7801); the two-prime argument uses local duality and the global sum of invariants in the usual Heegner Kolyvagin descent.

## 补证：The exact transverse Cartan Kummer image and the common full Sha half-length

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-transverse-cartan-kummer-image-and-the-full-common-half-length-for-all-multiplicity-coordinates.md)。以下保留全部证明正文。

# The transverse Cartan Kummer image and the full common half-length for all multiplicity coordinates

Use the notation of [the all-coordinate strict-line proof](../notes/2026-12-09-every-cartan-multiplicity-coordinate-is-constrained-by-the-strict-rational-selmer-line.md). In particular $E=389{\rm a}1$, $M=p^a\mid(q+1,a_q(E))$, $p$ is sufficiently large, and $B=B_q$ is the double-minus Cartan abelian variety. The map $\mu:B[M]\longrightarrow E[M]$ is any $G_{\mathbf Q}$-equivariant homomorphism. We show first that its entire local Kummer image at the quadratic unramified extension of $\mathbf Q_q$ is the transverse condition with coefficients in its image. We then compute the common half-length obstruction on every multiplicity coordinate of the actual conductor-one Heegner class-group trace. In particular none of the extra coordinates avoids the elementary divisors beyond the largest pair.

## The full local Kummer image

Let $L/\mathbf Q_q$ be unramified quadratic and let $\Phi$ denote an arithmetic Frobenius lift for $\mathbf Q_q$. The $p$-part of the local ring-class extension of conductor $q$ corresponds under local reciprocity for $L$ to the $p$-part of $\mathbf F_{q^2}^\times/\mathbf F_q^\times$ with rational scalars in $L^\times$ killed. In particular $\Phi^2$ maps trivially to this extension. Indeed transfer of the class of $\Phi$ from $G_{\mathbf Q_q}^{\rm ab}$ to $G_L^{\rm ab}$ is the class of $\Phi^2$ (take coset representatives $1,\Phi$), and transfer on the fields is the inclusion of $\mathbf Q_q^\times$. As $G_L$ acts trivially on $E[M]$, the transverse group consists exactly of the homomorphisms vanishing on $\Phi^2$ and supported on the $p$-part of tame inertia. The tame generator may have any value in $E[M]$, since $M\mid q+1$.

Put $V=T_pB$, and set $d=p^{v_p(q+1)}$. From [the full inertial-order computation](../notes/2026-12-09-the-exact-image-at-each-tame-inertial-order-in-the-nonsplit-cartan-isogeny.md), all the local conductor exponents are two, the determinants are cyclotomic, and wild inertia acts trivially. The prime-to-$p$ factor of tame inertia has finite image, since its image on the kernel of reduction of $\operatorname{GL}(V)$ is trivial after passing to an open subgroup. Its averaging idempotent splits the integral lattice as $V=V_1\oplus V_0$ over $G_{\mathbf Q_q}$. The summand $V_1$ of invariants has precisely the pure $p$-power inertial types; a ramified special type has nontrivial quadratic semisimple inertia and is excluded. There is no unramified type in $B$. Every $\mu$ kills $V_0/MV_0$. Write $\sigma$ for a generator of the $p$-primary tame action on $V_1$. Each rational two-dimensional constituent has inertia eigenvalues $\zeta,\zeta^{-1}$ of order dividing $d$ and greater than one. Frobenius interchanges these lines since $\zeta^q=\zeta^{-1}$. The trace of every Frobenius lift is zero on the constituent and its determinant is $q$. Thus on the whole *integral* $V_1$ one has
$$
      \Phi^2=-q,\qquad \sigma^d=1,\qquad
      1+\sigma+\cdots+\sigma^{d-1}=0 .
$$
There is no Jordan correction here: the characteristic-zero Tate representation is a direct sum of the attached modular representations and monodromy vanishes on all the indicated types.

The $p$-completion of $B(L)$ is its finite $p$-primary torsion subgroup (the formal open subgroup is pro-$q$). View this torsion as the invariants of $(V\otimes\mathbf Q_p)/V$. For its $V_1$ component, represent a point by $v\bmod V_1$. Its Kummer cocycle under $B[M]=V/MV$ is $g\mapsto (g-1)v\bmod M$; an $M$-division of the point is represented by $v/M$. Conversely, given any $u\in V_1$, put $v=(\sigma-1)^{-1}u$ in the rational Tate space. For $D(X)=\sum_{i=0}^{d-1}iX^i$ one has $D(\sigma)u=dv$. Therefore $(\Phi^2-1)v=-(q+1)v$ is integral. This makes $v\bmod V_1$ an $L$-rational torsion point: $\sigma$ and $\Phi^2$ suffice and the remaining inertia acts trivially. For every such point, and consequently for all the Kummer image after applying $\mu$,
$$
 \mu((\sigma-1)v)=\mu(u),\qquad
 \mu((\Phi^2-1)v)=-\frac{q+1}{d}D(1)\mu(u)=0 .
$$
Here $d\mid D(1)=d(d-1)/2$ because $p$ is odd. The element $\mu(u)$ runs over the entire image of $\mu$. Consequently
$$
     \mu_*\delta_M B(L)
        = H^1_{\rm tr}(L,\operatorname{im}\mu)
                   \ \subseteq H^1(L,E[M]).                               \tag{1}
$$
Complex conjugation on the global quadratic field, or the nontrivial local automorphism at its inert prime, acts on the tame generator by $q$. This also identifies both signed lines of (1), with the sign reversed on the inertia evaluation. No assumption that $\mu$ lifts to $B[p^{a+1}]$ enters (1).

## A finite family of classes over all squarefree auxiliary conductors

Fix the imaginary quadratic Heegner field $F$ as in the strict-line proof. Use any squarefree $n$ supported on its auxiliary primes: these have Frobenius conjugate to complex conjugation on $F(E[M],e_{\mathfrak m}B[M])$. Define the classes $c_n$ by the same Cartan CM points, the integral Hecke operator $\Theta$ and the operators $D_l$. Formula (3) of that proof gives the correction for every $l\mid n$, with the other derivatives retained. Each correction has norm zero and every pair of corrections satisfies the commuting relation, as seen by extracting the common product of the other $D_l$'s. The presentation of the direct product of cyclic groups by these power and commutativity relations gives the descent for arbitrary $n$. These ring class kernels are the direct product since $\mathcal O_F^\times=\{\pm1\}$ acts by rational units at every auxiliary prime. The same compatible choices of CM points can be made by the independent local lattice modifications at the primes dividing $n$.

At $q$, the ideal $(q)$ splits completely in the ring class fields of conductor $n$ over $F$, so restriction sees the actual Kummer classes of $B(L)$, and (1) applies. At $l\mid n$, restriction to the conductor-$l$ local ring-class extension kills the class: modulo the maximal ideal $D_l$ acts on the reduction of the good-reduction point as multiplication by $l(l+1)/2$, a multiple of $M$. The kernel of reduction is pro-$l$, so this point is divisible by $M$ over that local field. The other auxiliary conductors are split at $(l)$ and corestriction preserves the transverse condition. Hence $c_n$ is transverse at every prime dividing $qn$, finite elsewhere, with sign $(-1)^{\omega(n)}$. Write $H_k(n)$ for this Selmer group with coefficients $E[p^k]$, $1\le k\le a$. The classes reduce compatibly to $c_n^{(k)}\in H_k(n)$. This follows from the compatible Kummer cocycles after restriction to $F[n]$ and the injectivity of restriction for $E[p^k]$: its residual two-dimensional representation has no fixed vectors over the generalized dihedral class fields. The finite–singular relation between $n$ and $nl$ in the strict-line proof remains valid after each reduction. It is an isomorphism with a fixed invertible factor on evaluation; equivariance and orders are all that will be used.

## Freeness at each vertex at the given precision

Write $R_k=\mathbf Z/p^k$. At every vertex the self-dual finite Selmer formalism gives
$$
               H_k(n)\simeq R_k\oplus M_k(n)\oplus M_k(n).                 \tag{2}
$$
Here are the hypotheses and the parity. Use the usual local Kummer conditions over $F$ with transverse modifications at the inert primes $q$ and $l\mid n$. The residual representation is absolutely irreducible and the central scalar supplies the required restriction injection. Usual Kummer conditions are Cartesian under restriction of coefficients, including the finite flat condition at $p$; they are maximal isotropic for the local pairing. The transverse conditions are Cartesian since $p^a$ divides the local ring-class degree and Frobenius squared is the identity on $E[M]$. They are maximal isotropic (two characters both pulled back from the one cyclic transverse quotient have zero pairing, and that condition has half the local length). All conditions are invariant under conjugation, and the conjugate self-duality is obtained from the Weil pairing by pairing the second argument with its conjugate as in Howard. Thus Howard, Theorem 1.4.2 and Lemmas 1.5.1–1.5.3, apply at the finite levels, with $q$ already included among the modifications. The parity in (2) is odd: at the unmodified vertex the quadratic twist of $E$ by $F$ has root number $-1$, while $E$ has root number $+1$. Rational $p$-parity and the alternating Cassels–Tate pairing on the quotient by divisible elements identify the parity of the residual Selmer dimension with the parity of the two coranks added together. Each modification at an inert prime changes the residual dimension by an even integer, by Howard's two-sign local comparison. This argument allows the twist to have extra Selmer classes. See [Howard, §§1.3–1.6](https://arxiv.org/pdf/1202.6340) and [Dokchitser–Dokchitser, Theorem 1.4](https://arxiv.org/abs/math/0610290).

Here a free cyclic submodule containing $c_n^{(k)}$ can be exhibited without lifting the map $\mu$ or the transverse structure at $q$ to precision $2k-1$. By (2) there is an element $y\in H_k(n)$ of order $p^k$ and definite conjugation sign: at least one of the two signed components of any element of this order still has this order. Its span is a free direct summand, by the structure theorem over $R_k$. If $y$ has sign opposite to $c_n^{(k)}\ne0$, choose one additional prime $l$ whose finite evaluations are nonzero on $c_n^{(k)}$ and of full order on $y$. These prescriptions lie in opposite signs. The earlier Chebotarev argument works on this same restricted prime set, including at lower coefficient levels. Then $c_{nl}^{(k)}$ pairs nontrivially with $y$ at $l$, by finite–singular comparison. They pair to zero at $qn$ because both classes are transverse, and elsewhere by the finite conditions. Reciprocity gives a contradiction.

If $y$ has the same sign and $c_n^{(k)}\notin R_k y$, choose $l$ with zero finite evaluation on $y$ and nonzero evaluation on $c_n^{(k)}$. Then choose $l'$ with nonzero evaluation on $c_{nl}^{(k)}$ and full-order evaluation on $y$, now in opposite signs. The class $c_{nll'}^{(k)}$ has nonzero pairing with $y$ just at $l'$. At $qn$ both classes are transverse, and at $l$ the chosen $y$ is zero. This again contradicts reciprocity. Thus $c_n^{(k)}\in R_k y$ for a primitive $y$ at every $n,k$. This direct argument uses all the local conditions in (1).

## The common half-length

Put $\lambda_k(n)=\operatorname{length}M_k(n)$ and $S_k(n)=p^{\lambda_k(n)}H_k(n)$. We have
$$
                               c_n^{(k)}\in S_k(n).                         \tag{3}
$$
We give the argument since $\mu$ may exist just at depth $a$. It is the finite-length descent of Howard, Lemma 1.6.4, with the previous paragraph in place of a lift to $2k-1$. Use induction on the precision $k$. If $i=\lambda_k(n)<k$, the case $i=0$ is immediate. Otherwise the Cartesian comparison identifies $H_i(n)$ with $H_k(n)[p^i]$, and coefficient reduction with multiplication by $p^{k-i}$ under that identification. The paired summands have total half-length $i$ and are annihilated by $p^i$, hence $\lambda_i(n)=i$. Induction gives $c_n^{(i)}=0$. Consequently the order of $c_n^{(k)}$ divides $p^{k-i}$; on its proven free cyclic summand this means $p^i$-divisibility in $H_k(n)$.

It remains to handle $S_k(n)=0$. For fixed $k$, induct on the residual dimension $\rho(n)=\dim H_1(n)$, treating mixed signs before pure signs at equal dimension. The starting case $\rho(n)=1$ has $M_k(n)=0$. A hypothetical nonzero $c_n^{(k)}$ has an order-$p$ multiple giving a nonzero residual class in its sign. When both signs occur, choose an auxiliary prime $l$ detecting that class and one opposite-sign residual class. Howard, Lemma 1.5.3, gives $\rho(nl)=\rho(n)-2$, so (3) holds there by dimension induction or by the case $S_k(nl)\ne0$ already proved. But Howard, Proposition 1.5.9, gives $\operatorname{loc}_l S_k(nl)=0$ since $\operatorname{loc}_l S_k(n)=0$. This contradicts the finite–singular comparison. When only one sign occurs and $\rho(n)>1$, choose $l$ detecting the order-$p$ multiple. The two residual dimensions change by minus one and plus one, respectively. Both signs now occur at $nl$ with the same total dimension. The preceding case or the nonzero-stub case proves (3) there, and the identical localization contradiction proves (3) at $n$. These arguments require only the local isomorphism and order preservation of finite–singular comparison, so no adjustable scalar along a loop of auxiliary primes is used.

Let $h_a$ be one half the length of the $p^a$-torsion in the finite quotient of $\Sha(E/\mathbf Q)[p^\infty]$ by its divisible subgroup. When $\Sha(E/\mathbf Q)[p^\infty]$ is finite, its ordinary Selmer group at precision $a$ has length $2a+2h_a$ over $\mathbf Q$. Over $F$ the twist contributes at least $a$ more by its odd Selmer corank and residual irreducibility. The unmodified Selmer group over $F$ therefore has length at least $3a+2h_a$. The strict kernel of its localization at the inert prime $q$ loses at most $2a$, the length of the whole finite local group over the unramified quadratic field. It injects into $H_a(1)$. Equations (2) and (3) imply
$$
 \lambda_a(1)\ge h_a,\qquad
 c_1\in p^{h_a}H_a(1),\qquad
 \operatorname{ord}\bigl(\mu_*\delta_{p^a}(P_F)\bigr)
                         \mid p^{\max(0,a-h_a)}.                            \tag{4}
$$
If the primary group is infinite, all these conductor-one coordinates vanish by the earlier strict rational argument. The same conclusion follows from the extra divisible directions and (2)–(3).

For a fixed admissible ordinary study prime with finite primary group, take $a$ beyond the half-length $h$ of that group and beyond its exponent valuation. Formula (4) bounds every trace and every Cartan multiplicity map by $p^{a-h}$. The distinguished original coordinate in [the previously proved alternating formula](R1554-finite-layer-heegner-points-for-two-fixed-rank-two-curves.md) attains order $p^{a-h}$ at a suitably chosen deep $q$ and a fixed admissible rank-one twist with the prescribed markings and unit index. Thus the common factor over all maps, admissible fields and auxiliary primes has valuation exactly $h$ in the range of that original equality. The universal upper bound (4) itself applies at the good supersingular primes as well. Neither assertion bounds $h$ as the study prime varies or provides a first nonzero trace at infinitely many such primes.
