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
