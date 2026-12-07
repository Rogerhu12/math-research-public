# R1231 — Two original inert directions and one lower native coefficient

Status: proved. Session: Astra-rank2-Sha-405cb21f-20261207. Date: 2026-12-07. The main infinitude target remains open.

Fix either $E_j:y^2=x^3+37^j$, $j=1,3$, and use the original conductor-marked function $G_j$ on $E_0:y^2=x^3+1$ defined below. For every sufficiently large good inert prime $p$, put $q=p^2$ and
$$
h_{\ell,j}=[Y^{\ell(q-1)}]G_j(P(Y))\pmod p
$$
in the true strict Lubin–Tate coordinate. Then
$$
h_{1,j}=h_{2,j}=h_{p+1,j}=0,\qquad
h_{3,j}=h_{2p+1,j}.
$$
Each of the two conditions
$$
h_{3,j}\ne0,\qquad h_{p+2,j}\ne0
$$
separately implies that the **entire usual** $\Sha(E_j/\mathbf Q)[p^\infty]$ is finite.

In particular the one original coefficient at degree $3(p^2-1)$ suffices. It has not been proved nonzero for infinitely many $p$. An infinite-primary group forces both displayed coefficients to vanish, but their vanishing is not asserted to imply an infinite-primary group.

## Fixed inputs and independent verification

The two rank lower bounds use the actual points $(-1,6),(3,8)$ on $E_{37}$ and $(11,228),(407,8214)$ on $E_{37^3}$. Their independent images modulo $3$ in the good reductions at $5,11$, together with absence of rational $3$-torsion, are proved in the [complete degree-74 source calculation](../notes/2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md). The common primitive ideal conductor $f=2\sqrt{-3}\,37$, positive root numbers and full original finite characters are established by the [split bad-place calculation](../notes/2026-12-07-the-ordinary-katz-square-and-full-selmer-bound-for-both-rank-two-lines-at-thirty-seven.md). The [fixed conductor and rank-zero partner](../notes/2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md) proves $L(E_{37^5},1)\ne0$ from the entire finite source and its exact mass-kernel certificate; it does not infer nonvanishing from algebraic rank zero.

The parent read these inputs and the proof below in full. It separately checked the integral normal basis, the complete wild expansion, the two independent linear and quadratic equations, and the exact functional equation comparison of the full group-ring ratio. In particular the comparison in the final section uses one common complex lattice, not a character-dependent local scaling known only up to a unit.

For the ordinary local conditions in the anticyclotomic direction, the parent directly read [Agboola–Howard II, §§2,4](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf): their minus point space contains the whole base local point space, and their positive-root-number case gives the needed torsion signed dual and characteristic generator. The [Burungale–Kobayashi–Ota 2021 theorem](https://annals.math.princeton.edu/2021/194-3/p08) supplies the previously conjectural splitting. The parent also checked [BKO 2024, Lemma 3.14 and the proof of Corollary 4.11(i)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7F847A218FE1F6DBB390CC0279089C34/S147474802300021Xa.pdf/padic_lfunctions_and_rational_points_on_cm_elliptic_curves_at_inert_primes.pdf). The latter gives a unit Rubin function for the fixed rank-zero partner outside finitely many primes. A base Selmer injection alone is not used to assert this unit.

All exclusions are fixed: bad model and conductor primes, denominators of the fixed algebraic functions and comparison constants, the prime divisors of the fixed nonzero normalized rank-zero central value, and the explicitly small primes in the proof. The two signed orders bound the whole usual rational primary corank. No additional relative-Selmer hypothesis or prior finiteness of Sha is introduced.

The following full proof records the source snapshot c14dbce432818ef9f5930353348bb343f2466c65.

---

## Two independent first-layer characters and the middle inert coefficient

Let $K=\mathbb Q(\sqrt{-3})$, $E_j:y^2=x^3+37^j$ for $j=1,3,5$, and use the common model $E_0:y^2=x^3+1$ for the [fixed conductor functions](../notes/2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md). Write $G_j$ for the nonconstant part of the native sum with ideal conductor $f=2\sqrt{-3}\,37$. For sufficiently large good inert $p$, set $q=p^2$, $M=q-1$, and
$$
 h_{\ell,j}=[Y^{\ell M}]G_j(P(Y))\pmod p
$$
in the true strict Lubin–Tate coordinate $[-p]Y=Y^q-pY$. The fixed curves $E_1,E_3$ have rank at least two and root number $+1$. The fixed curve $E_5$ has a nonzero central value. See the [exact native line identification and usual Selmer bound](../notes/2026-12-07-the-ordinary-katz-square-and-full-selmer-bound-for-both-rank-two-lines-at-thirty-seven.md) and the fixed-conductor note above.

For each $j=1,3$ and every sufficiently large inert $p$,
$$
h_{1,j}=h_{2,j}=h_{p+1,j}=0. \tag{1}
$$
If $\Sha(E_j/\mathbb Q)[p^\infty]$ is infinite, then also
$$
h_{p+2,j}=0,\qquad h_{3,j}+h_{2p+1,j}=0. \tag{2}
$$
Consequently a nonzero **single** coefficient $h_{p+2,j}$ or the nonzero sum $h_{3,j}+h_{2p+1,j}$ implies whole primary finiteness at that prime. The argument below does not yet show that either event occurs at infinitely many inert primes.

## The two global arithmetic directions

The cyclotomic signed plus function of $E_j$ has order at least the $\mathbb Z_p$-corank of its usual Selmer group over $\mathbb Q$, by [Pollack–Rubin, Theorem 7.3 and Lemma 8.3](https://annals.math.princeton.edu/2004/159-1/p11). Its first-layer interpolation is the one in [R1229, (2)–(3)](R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md).

For the anticyclotomic $\mathbb Z_p$-extension $D_\infty/K$, use [Agboola–Howard, §§2,4, Theorems 4.2–4.3](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf) in their **order-parity** convention. Their $\Xi^-$ contains the trivial character and characters of order $p^n$ for odd $n$. Their minus point space kills the projections to $\Xi^+$. Thus at $K_p$ it contains the entire base local point space, and that base point space continues to satisfy the minus condition after restriction to each $D_n$. At primes away from $p$ the usual base condition is preserved. The restriction map on global cohomology is injective because $E_j[p^\infty](D_\infty)=0$: the nontrivial fundamental tame inertia character on $E_j[p]$ survives the pro-$p$ extension. Hence
$$
\operatorname{Sel}_{p^\infty}(E_j/K)\hookrightarrow
\operatorname{Sel}_{-}(E_j/D_\infty)^\Gamma .
$$
Since the root number is positive, the dual $X_-$ is torsion and its characteristic ideal is generated by the integral Rubin function of Theorem 4.3. The local-unit splitting assumed in that theorem was proved by [Burungale–Kobayashi–Ota, Annals 2021](https://annals.math.princeton.edu/2021/194-3/p08). The $\mathcal O_{K_p}$-corank over $K$ equals the rational $\mathbb Z_p$-corank: quadratic restriction splits the two rational curves $E_j,E_j^{(-3)}$, which are rationally $3$-isogenous, and $[\mathcal O_{K_p}:\mathbb Z_p]=2$. Localization of the dual at the augmentation prime bounds the dimension of its coinvariants by its length. This gives the same lower bound for the order of the anticyclotomic Rubin function. In particular both functions have order at least two, and order at least three in the event of infinite usual $\Sha[p^\infty]$.

A character of order $p$ in this anticyclotomic extension satisfies $(-1)^{1+1}=+1$, as required for the central-value interpolation of Agboola–Howard Theorem 4.3. In the conductor-parity convention the same formula is [Burungale–Kobayashi–Ota, JIMJ 2024, Lemma 3.14](https://doi.org/10.1017/S147474802300021X). Its denominator $\delta_{\chi^{-1}}(v_+)$ must be retained. We compare to $E_5$, directly in that formula. At our inert primes every $37^j$ is a sixth power in $K_p$ since $6\mid p+1$ and $37\in\mathbb F_p^\times$ at reduction. The formal isomorphisms between the integral good models identify their local Tate modules, formal groups, signed local lattices and the Coates–Wiles functionals, up to units from the integral bases/differentials. Generators of the same free rank-one signed lattice differ by an Iwasawa-algebra unit, whose evaluation at $\chi$ is a unit. More concretely, in the definition by the logarithmic derivative of a Coleman series a change of integral Lubin–Tate generator by $[u]$, $u\in\mathcal O_{K_p}^\times$, permutes the division points by $u$ and scales the invariant derivative by $u^{\pm1}$. After projection to $\chi$ the extra factors are this unit and the character value $\chi(u)^{\pm1}$. Thus no valuation of an individual Coates–Wiles period is assumed. Thus the ratio of these local denominators is a unit. The Rubin function of $E_5$ is a unit at every sufficiently large good inert $p$, by its nonzero fixed central value and the rank-zero argument in the proof of Corollary 4.11(i) of the JIMJ paper. The cyclotomic signed plus function of $E_5$ is likewise a unit at sufficiently large good inert primes by its trivial-character interpolation (or the [Pollack–Rubin base control](https://annals.math.princeton.edu/2004/159-1/p11) and rank zero BSD there).

In either direction compare the central twisted Hecke values of $E_j$ and $E_5$ at the same nontrivial character. Their primitive conductor away from $p$ equals $f$. In the lattice expansion used in R1229, sort generators modulo $fp^2$ into $p^2b+ft(1+pd)$ with $b\in(\mathcal O/f)^\times$, $t\in\mu_M$, $d\in\mathbb F_q$. A character on the first wild layer takes the value $\zeta^{\operatorname{Tr}(\alpha d)}$ on $1+pd$ for $\zeta$ of order $p$. Cyclotomic characters have $\alpha^p=\alpha$, anticyclotomic characters have $\alpha^p=-\alpha$. The factors from the fixed ideal conductor, both period scalings, and the model isomorphism are units outside fixed primes. The $\mu_M$-part of the isomorphism of local coordinates permutes $t$ and its $1+p\,d_j$-part contributes a root of unity. The completed-zeta constant contributes zero. Thus the ratio of the two interpolated values, up to a unit, is the ratio of the resolvents of the same two native $G_j,G_5$ computed below. This uses the common tame conductor and cancels the Coates–Wiles denominator **in the actual anticyclotomic formula**, without a cyclotomic uniformizer substitution.

## An integral normal basis for the first wild layer

Use an unramified base containing the fixed local marking, integers $\mathcal O_0$ and residue field $k$. Take a primitive $p^2$-division coordinate $y$ of the height-two group. Set $z=y^M$ and $x=y^q-py=(z-p)y$. Since $x^M=p$, $z(z-p)^M=p$. This Eisenstein equation of degree $q$ defines the field $T$ fixed by $\mu_M$; its Galois group over the unramified base is $\mathscr G=(\mathbb F_q,+)$, with element $\sigma_d$ acting by $[1+pd]$ (using the Teichmüller lift of $d$). There is an isomorphism
$$
 \mathcal O_0[\mathscr G]\longrightarrow\mathfrak m_T,\qquad A\longmapsto A z .
\tag{3}
$$
Indeed $\operatorname{Tr}(z)=Mp$ has valuation exactly $q$, and is nonzero in $\mathfrak m_T/p\mathfrak m_T$. Every nonzero ideal of $k[\mathscr G]\simeq k[u,v]/(u^p,v^p)$ contains its one-dimensional socle, spanned by $\sum_d\sigma_d$. This makes the reduction of (3) injective. The source and target have the same dimension $q$ modulo $p$, proving (3) integrally.

Write the nonconstant tame projection $H_j(z)=\sum_{\ell\ge1}c_{\ell M,j}z^\ell=A_j z$ with $A_j=\sum_d a_{j,d}\sigma_d$. For each first-layer character $\chi$, the $\chi^{-1}$-weighted Galois sum of $H_j(z)$ is $A_j(\chi)$ times the same sum of $z$. The latter sum is nonzero by (3) even after adjoining $\zeta$, since the wild extension and the tame extension generated by $\zeta$ are linearly disjoint. The common normal basis is an integral way to compare the two directions.

The coefficient of $z$ in the reduction of every $\sigma_d z$ is one. Thus $\operatorname{aug}(A_5)\bmod p=h_{1,5}=c_5^q\ne0$, where the final equality follows from the [fixed conductor Cartier identity](../notes/2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md). In particular $A_5(\chi)$ is a unit. Together with the global comparisons, for $j=1,3$ we get
$$
 v_{\zeta-1}(A_j(\chi))\ge2
 \quad\text{and}\quad
 v_{\zeta-1}(A_j(\chi))\ge3\ \text{ if the usual primary group is infinite}
\tag{4}
$$
for each of the two directions.

## The two wild moment equations

Let $\mathcal F$ denote the canonical Lubin–Tate formal group law in $Y$. Its invariant differential is $dY$ in the special fiber, hence $\partial_W\mathcal F(Y,W)=1$. More precisely,
$$
 [W^p]\mathcal F(Y,W)=Y^{q-p}\quad\bmod p .
$$
Indeed its logarithm $\ell(W)$ is $W+O(W^q)$ by Teichmüller equivariance. Writing $D=(\ell')^{-1}\partial_Y$, the coefficient is $D^pY/p!$ in characteristic zero. The derivative equation $\ell'(Y)=(1-pY^{q-1})\ell'(Y^q-pY)$ yields $(\ell')^{-1}=1+p\sum_{r\ge0}Y^{(q-1)q^r}\bmod p^2$. The reduction of $D^pY/p!$ is consequently the sum of the corresponding $(p-1)$st divided derivatives. Lucas' theorem leaves only $r=0$, with coefficient one. Terms of $W$-degree between $1$ and $p$, and between $p$ and $2p$, vanish in characteristic $p$. Terms of $W$-degree at least $2p$ have total degree at least $q$ by Teichmüller equivariance and absence of a pure $W^{2p}$ term. Since $\sigma_d y=\mathcal F(y,-[d]x)$ and $[d]x=d x$, we obtain
$$
 \sigma_d z
   =\frac{z}{1-dz-d^p z^{p+1}}\pmod {z^{2p+2}}. \tag{5}
$$
Here $z^{q+1}$ models $p\mathfrak m_T$, above the required precision. Terms involving a factor $p$ in the relative expression inside the initial $z$ disappear at this precision. Raising the relative series to $M=q-1$ gives its inverse since its $q$th power is one to the indicated order.

Drop $j$ in the notation and put $m_i=\sum_d\bar a_{j,d} d^i$. Expanding (5) through $z^{2p+1}$ gives
$$
 h_2=m_1,\quad h_{p+1}=m_p,\quad h_3=m_2,\quad
 h_{p+2}=m_{p+1}+m_p,\quad h_{2p+1}=m_{2p}.
$$
The second contribution to the last equation is multiplied by $p$ and disappears. For $e_d=\operatorname{Tr}_{\mathbb F_q/\mathbb F_p}(\alpha d)$, expand $\chi(d)=(1+(\zeta-1))^{e_d}$. Coefficients live in the unramified base and $p>5$. Reduction of the constant, linear and twice the quadratic coefficients gives respectively $\sum\bar a_{j,d}$, $\sum\bar a_{j,d} e_d$, and $\sum\bar a_{j,d}(e_d^2-e_d)$. The first vanishes by (4). In the two independent directions the linear terms give
$$
 \alpha h_2+\alpha^p h_{p+1}=0,
$$
hence $h_2=h_{p+1}=0$.

When both second digits vanish by (4), their equations, after dividing by $\alpha^2$, are
$$
 h_3+2h_{p+2}+h_{2p+1}=0,\qquad
 h_3-2h_{p+2}+h_{2p+1}=0
$$
in the cyclotomic and anticyclotomic directions respectively. Their difference and sum prove (2). This isolates one original coefficient with fixed index prescription. Its nonvanishing across infinitely many inert primes remains open.

## The full finite character functional equation removes the high coefficient

For these three fixed twists one moreover has
$$
h_{3,j}=h_{2p+1,j}\qquad (j=1,3). \tag{6}
$$
Thus either one of $h_{3,j}$ and $h_{p+2,j}$, taken alone, suffices for whole primary finiteness when nonzero. In particular the native coefficient $[Y^{3(p^2-1)}]G_j$ is already such a test.

Here is the comparison for all $\alpha\in\mathbb F_q^\times$, including the mixed directions where no signed main conjecture has been used. Since $K$ has class number one, every first-layer wild character of $\mathscr G$ extends to the ray group of the prime ideal $(p)^2$, trivially on its prime-to-$p$ part; equivalently the global unit group lies in the Teichmüller subgroup. Write $\chi^c(\mathfrak a)=\chi(\overline{\mathfrak a})$. The original Hecke characters of all three curves have the same conductor away from $p$. In their unitary normalization $\lambda_j=\overline{\psi_{37^j}}/|\cdot|^{1/2}$ on ideals, one has $\lambda_j^c=\lambda_j^{-1}$. The root numbers of $\lambda_j\chi$ and $\lambda_5\chi$ are equal. Indeed at a place away from $p$ the change from the original epsilon factor after twisting by the unramified local $\chi_v$ depends only on the conductor exponent and the additive character; these coincide for the two original characters. At $p$ the original unramified local characters themselves coincide: the value of each algebraic character on $(p)$ is $-p$. The archimedean types coincide, and the original global signs of the three curves are $+1$. This proves the asserted equality of normalized epsilon factors without imposing self-duality on $\chi$. The completed Hecke functional equation, followed by conjugating ideals, gives
$$
\frac{L(\lambda_j\chi,1/2)}{L(\lambda_5\chi,1/2)}
 =
\frac{L(\lambda_j(\chi^c)^{-1},1/2)}
     {L(\lambda_5(\chi^c)^{-1},1/2)} .\tag{7}
$$
Both denominators are nonzero. In the common conductor lattice sum they are nonzero fixed factors times $A_5(\chi^{\pm1})$ and the normal-basis resolvent of $z$, each nonzero as shown above. This also proves this nonvanishing for every mixed character of the first wild layer.

To compare (7) exactly with the two finite group ring evaluations, use the **same** complex lattice $\Omega_0\mathcal O_K$ of $E_0$ for all the Hecke sums. The distribution identity only needs the ideal characters $\epsilon_j$ and points $\Omega_0 b/f$ and $\Omega_0/p^2$; the period of the twisted Weierstrass model is never inserted into a varying character argument. The lattice grouping factor from $\chi(f)$ is common to the numerator and denominator. The factors $\overline{\epsilon_j}(p^2)$ are one since $\psi_{37^j}((p))=-p$. The remaining constants in the ratio are independent of $\chi$. The constant of each completed zeta sum is killed by a nontrivial wild character. With either of the simultaneous inverse conventions for the group ring evaluation, (7) yields
$$
 (A_j/A_5)(\chi)=(A_j/A_5)((\chi^c)^{-1}).
$$
The denominator $A_5$ is a unit in the integral group ring, as already follows from its unit augmentation. In the trivial character the equality is automatic. Character separation in characteristic zero now shows that $A_j/A_5$ is fixed by the involution $\sigma_d\mapsto\sigma_{-\bar d}$ in the **whole** integral group ring.

Reduce this identity in $k[\mathscr G]$ modulo the cube of its augmentation ideal $I$. By (1) the reduction of $A_j$ lies in $I^2$: its augmentation and its two independent linear moments vanish. The reduced class of $A_j/A_5$ in $I^2/I^3$ is the reduced class of $A_j$ multiplied by the inverse of the nonzero augmentation of $A_5$. Thus the quadratic moment of $A_j$ is invariant under $\alpha\mapsto-\bar\alpha$. By (5) and (1) this moment is
$$
 \alpha^2 h_{3,j}+2\alpha^{p+1} h_{p+2,j}+\alpha^{2p}h_{2p+1,j}.
$$
There exists $\alpha$ with $\alpha^2\ne\alpha^{2p}$, since $p>5$ and $\mathbb F_q^\times$ is cyclic. Invariance gives (6), and (2) gives the two asserted single-coefficient criteria. The degree-$3(p^2-1)$ test uses the whole complex functional equation for the auxiliary rank-zero ratio and the two actual signed Selmer bounds; a signed Selmer comparison in a third direction is unnecessary.
