# A three-term descent to a fixed Mordell curve and the exact first ray conductor at the original coefficient

Let $M=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\zeta_3]$, and $A_d:y^2=x^3+d$ for $d\in\mathbf Q^\times$. Let $E/\mathbf Q$ be non-CM with original nonsplit Cartan-normalizer coefficient $p>37$, actual rotation field $M$, and a specified rational comparison $E[p]\simeq A_d[p]$. Then $p$ is inert in $M$. Put
$$
 n=p+1,\qquad c=-1728d^2/\Delta_E,\qquad B=A_c,\qquad
 D=\mathbf Q(\mathbf P A_1[p]),\qquad L_t=M(A_1[p],B[p^t]).
$$
Here $\Delta_E$ is the discriminant of the chosen rational equation. Write $\mathcal O_p=\mathcal O\otimes\mathbf Z_p$ and let $\chi:G_M\to\mu_n\subset\mathcal O_p^\times$ be the Teichmüller lift of $\lambda_{1,p}^{p-1}$, with $\lambda_{1,p}$ the CM character in the tangent embedding. Its fixed field over $M$ is $D$. Let $S$ consist of all rational denominator primes of $j(E)$.

**Theorem.** The specified comparison has the following consequences, for either root number and every number of prime divisors of $p+1$.

1. The actual equation satisfies $12\mid v_p(c)$. In particular $B$ has good supersingular reduction at $p$. If $\Delta_E=-3s^2$ and the same $A_d$ also gives the two-division comparison, the actual choice $[24d/s]=[z+\delta]$ in $\mathbf Q^\times/\mathbf Q^{\times3}$, $z=c_6(E)/(72s)$ and $\delta=\pm1$, satisfies $3\mid v_p(z+\delta)$. One sign has to satisfy this at every coefficient of a common composite comparison.
2. There is an explicit integral sum of three original marked neighbors on $B$, rational over $D$. Its $\chi$-component gives a class in the $p$-Selmer group of $B/D$ which vanishes at every place over $S$ and has nonzero first formal coefficient at $p$. The ground field $D$ is independent of $d,c,E$. The Selmer test for given $p,c,S$ is independent of the original neighbor points.
3. There are compatible division extensions $K_t/L_t$ with additive group $\mathcal O/p^t$, conjugation character $\eta_t=\lambda_{c,p^t}\chi^{-1}$ over $M$, totally ramified at **each** place above $p$, unramified elsewhere, and split at **each** place above $S$. The group at general $t$ is $(\mathbf Z/p^t)^2$. At $t=1$ the unique lower and upper ramification break is
$$
                       b=p^2-p+1.                                      \tag{1}
$$
Thus, with $L=L_1$ and $\mathfrak m=\prod_{w\mid p}\mathfrak p_w^{b+1}$, there is a $\operatorname{Gal}(L/M)$-equivariant surjection
$$
 {\operatorname{Cl}_{\mathfrak m}(L)\over
      p\operatorname{Cl}_{\mathfrak m}(L)+\langle[\mathfrak Q]:\mathfrak Q\mid q,\ q\in S\rangle}
        \longrightarrow (\mathcal O/p)(\eta_1)                          \tag{2}
$$
whose restriction to the individual $b$-th principal-unit group of **any** $w\mid p$ is onto. This is a simultaneous condition on a finite ray class group given just $c,p,S$. It tests a specific new layer of the ray class group even in the presence of an arbitrarily large ordinary class group. At all $t$, $K_t\cap M^{\mathrm{ab}}=L_t$.
4. For any fixed $\epsilon>0$, in the range $p>C_\epsilon(1+\prod_{q\ge5,\,6\nmid v_q c}q)^{1+\epsilon}$ the actual comparison requires the negative primitive root sign. In this range its whole tower $K_t$ is determined by $c,p$, independently of $E,d$ and of the individual sum in part 2, and all its true poles pass the splitting test for this one tower. Outside this range parts 1–3 still hold. The fields $K_t$ there are allowed to depend on the actual orbit.

The [rational Mordell-curve and root-number theorem](R2119-the-rational-mordell-curve-and-root-number-of-the-forced-eisenstein-primitive-orbit.md) identified this $c$ and the selected arithmetic multiplicity in characteristic zero. The [fixed $c=4$ division-field theorem](R2119-a-fixed-mordell-division-field-at-every-pole-of-the-common-discriminant-eisenstein-comparison.md) uses an additional, always available CM reference on $A_4$. Here the point over $D$ is constructed from the original $E$ for every $c$. No rank upper bound is used in (1)–(2).

## 1. Matching the actual inertia exponents

Fix $T=p^2-1$, a $T$-th root $\varpi$ of $p$ and the fundamental character $\omega_2(i)=\overline{i(\varpi)/\varpi}$ on absolute inertia at $p$. Let $\delta_E$ denote the minimal discriminant valuation of $E$. The divided formal parameter of [R294, (294.31)–(294.33)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) gives multiplication by $\omega_2^{1-\delta_E T/12}$ in its residual two-dimensional tangent coordinate. For $A_1$ the coordinate gives $\omega_2$ since it has good supersingular reduction. Transport from $A_d$ to $A_1$ by dividing the coordinates by the square and cube of $v=d^{1/6}$. The resulting finite factor on $A_d[p]$ is $\kappa_{d,6}^{-1}$, where $\kappa_{d,j}(g)=g(d^{1/j})/d^{1/j}$ over $M$. On inertia $\kappa_{d,6}=\omega_2^{v_p(d)T/6}$ in the same tangent embedding. Indeed the unit in $d=p^{v_p d}u$ has a sixth root in the maximal unramified extension. This specifies the sign even when $v_p d$ is negative.

On the twelfth power of one tame generator $i$ the two multiplications are by exactly the same element $\omega_2(i)^{12}\notin\mathbf F_p$. Any $\mathbf F_p$-linear intertwiner of the original modules therefore respects the common multiplication by $\mathbf F_{p^2}$. It cannot exchange the two tangent embeddings. Evaluating on $i$ itself gives equality of the two exponents modulo $T$, hence
$$
                     \delta_E\equiv 2v_pd\pmod {12}.
$$
An arbitrary rational change of model changes $v_p\Delta_E$ by a multiple of twelve. This proves the first assertion for the displayed $c$; its sixth-power class and the resulting good reduction are intrinsic. In particular the correction $(3/p)^{v_pc}/W_p(c)$ in the general root formula equals one on the actual input, even if $E$ and $A_d$ both have additive reduction.

For a common $2p$ comparison with $\Delta_E=-3s^2$, the two Cardano classes of [the joint support theorem](R2119-a-strict-joint-cubic-support-bound-and-three-class-number-tests-at-the-same-eisenstein-companion.md) give $c=(24d/s)^2$ and $[24d/s]=[z+\delta]$ modulo rational cubes. These are nonzero because $E$ is nonsingular and non-CM with $j(E)\ne0$. Thus $6\mid v_p(24d/s)$ and $3\mid v_p(z+\delta)$. In particular if coefficients $p_1,p_2$ of an alleged simultaneous comparison have $3\nmid v_{p_1}(z+1)$ and $3\nmid v_{p_2}(z-1)$, then this companion cannot give the two-division module. The [strict fourth-power positive-support bound](R2119-a-strict-fourth-power-positive-support-bound-or-the-same-eisenstein-companion-at-twice-the-original-level.md) then applies at its full comparison modulus under that theorem's hypotheses. A single $p$ can also eliminate one of the two candidates, independently of its root number.

## 2. Descending three marked points, including their first coefficient

Write $D_d=\mathbf Q(\mathbf P A_d[p])$. The actual marked points $Y_U$ attached to the $p+1$ lines of $E[p]$ lie on $B_0=A_{-1728/\Delta_E}$ over $D_d$. We use their Galois-equivariant indexing and the simultaneous first coefficient of the [coefficient-prime first-neighborhood theorem, §§1–4](R2119-a-faithful-rotation-character-at-the-coefficient-prime-of-every-original-curve.md). Identify the original lines with those of $A_d[p]$ by the comparison and then with those of $A_1[p]$ by the scaling through $v^6=d$. In the chosen orientation the common abstract group of multiplications on the lines is $C=(\mathcal O/p)^\times/\mathbf F_p^\times$, identified with $\mu_n$ by $x\mapsto\operatorname{Teich}(x^{p-1})$. Concretely $\operatorname{Gal}(D/M)=C$, by the full good supersingular inertia of $A_1[p]$ at $p$. The group on $D_d$ also realizes the full rotation group on the labels by the actual original comparison. Choose a starting line and write $u\in C$ for the resulting label. The residual $G_M$ character on these original labels is
$$
                     \theta_d=\chi\,\kappa_{d,3}.
$$
This identity uses $\lambda_{d,p}=\lambda_{1,p}\kappa_{d,6}^{-1}$ and $-(p-1)=2\bmod6$. The frame matching in §1 supplies the actual tangent orientation.

The isomorphism $\Psi:B_0\to B$ that multiplies the two coordinates by $v^4,v^6$ is defined over $M(v)$. Set $\widetilde Y_u=\Psi Y_u$. The automorphism $(x,y)\mapsto(s^2x,s^3y)$ of a Mordell curve acts by $s^{-1}$ on its tangent, and our $\mathcal O$ action is identified by that tangent. Thus, for $g\in G_M$,
$$
              g\widetilde Y_u=[\kappa_{d,3}(g)^{-1}]
                                  \widetilde Y_{\chi(g)\kappa_{d,3}(g)u}.
$$
All three roots of unity $\mu_3$ belong to $\mathcal O$. Form in the elliptic curve group
$$
       T_u=\sum_{a\in\mu_3}[a^{-1}]\widetilde Y_{au}.
       \qquad g T_u=T_{\chi(g)u},\qquad T_{au}=[a]T_u\quad(a\in\mu_3).       \tag{3}
$$
The first equality for the action follows by replacing $a$ by $a\kappa_{d,3}(g)$ inside the sum. In particular every $T_u$ is a point of $B(D)$, including when the projective fields $D_d,D$ differ. The labels and the CM units in this calculation both use the same residual embedding. There is no denominator in (3).

Fix an embedding at $p$. By §1, replacing $B$ by a rationally isomorphic good equation over $\mathbf Q_p$, its scaling to $A_1$ is obtainable over an unramified local extension. On this good curve all $\widetilde Y_u$ have the same reduction. After subtracting one lift $P_*$ of it, their formal parameters have valuation $1/n$ and divided residues $\lambda\bar u$, for one common $\lambda\ne0$. Indeed the scaling from the good discriminant-one curve in the cited theorem to the normalization of $\widetilde Y_u$ on $A_1$ is a single isomorphism of the fixed targets, independent of $u$. Its tangent is a common residue unit. The sixth-root choices therefore multiply the entire formula by one constant. The coefficient relation is on the full line set; it also compares labels in different inertia orbits of $E$. The endomorphisms in (3) sum to zero, so $P_*$ disappears exactly. The linear term in the formal group for $T_u$ is
$$
       \sum_{a\in\mu_3}\bar a^{-1}\lambda\,\bar a\,\bar u
                     =3\lambda\bar u.                                      \tag{4}
$$
The higher terms are of strictly greater valuation. Thus $T_u$ is formal of depth $1/n$ already over $D$ in a good model. The tame ramification index of $D$ at $p$ is $n$: projective inertia of $A_1[p]$ has the full order $n$, and $M/\mathbf Q$ is unramified at $p$.

Let $e=(1/n)\sum_{a\in C}\chi(a)^{-1}a\in\mathcal O_p[C]$, with $\chi(a)=a$ in the indicated torus notation. Choose compatible modulo $p^t$ integral lifts $E_t\in\mathcal O[C]$ of $e\bmod p^t$. They can have augmentation zero, by correcting one coefficient by a multiple of $p^t$. Fix $u_0$ and put $W_t=E_tT_{u_0}\in B(D)$. Equation (4) and orthogonality give it the same nonzero first coefficient $3\lambda\bar u_0$. The special fiber is supersingular, so a local $p$-preimage of a formal point is formal. Multiplication by $p$ on the maximal ideal takes values in its square. No $W_t$ is locally divisible by $p$ at this place. Also $B(D)[p]=0$, since nonzero formal $p$-torsion of a good unramified supersingular model has valuation $1/(p^2-1)$, absent from a field of index $n$. One obtains this valuation directly from the $[p]$ series, whose coefficients below degree $p^2$ are divisible by $p$ except for its unit coefficient at degree $p^2$; the linear term is $pT$.

At each true pole $q\in S$, $q\ne p$ and each neighbor $E/U$ still has a pole. On $B$ one has $x(\widetilde Y_u)^3/c=-j(E/U)/1728$, by the marked eta equations. On a good model obtained by adjoining $c^{1/6}$ this places every $\widetilde Y_u$ in the formal group. Thus the same is true for $T_u$ and $W_t$ there. Division by $p^t$ is uniquely possible in this formal group because $q\ne p$. It descends as local divisibility of $W_t$ to every completion of $D$ above $q$. Indeed one may make the whole calculation over the Galois field $DD_dM(v,c^{1/6})$, of degree prime to $p$ over $M$, and trace a division point. The local degree is prime to $p$; multiplying the trace by an inverse of the degree modulo $p^t$ and subtracting a multiple of $W_t$ gives a $p^t$-preimage over the smaller completion. This argument permits bad reduction for the displayed $B$ at a pole and covers all true poles simultaneously.

## 3. Fixed Selmer data and local divisibility

The Kummer class of $W_1$ belongs to
$$
 V_S=e\ker\left(\operatorname{Sel}_p(B/D)\longrightarrow
           \bigoplus_{q\in S,\,w\mid q}H^1(D_w,B[p])\right).
$$
It lies in the idempotent component because $W_1=eT_{u_0}\bmod p$. All the local conditions away from $p$ displayed here have been paid on one actual point. At the single place $w_0$ of $D$ above $p$, use the good equation of $B$ over $\mathbf Q_p$ and let $F^iB(D_{w_0})$ denote the formal filtration indexed by the maximal ideal of $D_{w_0}$. Its ramification index is $n$. The integer $m=\#\widetilde B(k_{w_0})$ is prime to $p$, as the good supersingular special fiber has no geometric $p$-point. Every local Selmer value is in the local Kummer image. On this image the rule sending the class of a point $P$ to $m^{-1}$ times the class of $[m]P$ in $F^1/F^2$ is well-defined, because $[p]F^1\subset F^2$. Multiplication by $m^{-1}$ is taken in the residue field. Formula (4) says that the image of $V_S$ under this map is nonzero. Modulo a change of good parameter and uniformizer the test changes only by a unit. In particular zero first-coordinate image rules out the specified comparison. For computability of Selmer groups and local conditions over a number field see [Schaefer–Stoll, *How to do a $p$-descent on an elliptic curve*](https://www.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf). The assertion concerns finite tests; no feasible time bound is asserted.

For the tower put
$$
                K_t=L_t([p^t]^{-1}W_t).
$$
The notation adjoins all division points. The fields $L_t$ are abelian over $M$, by complex multiplication with all endomorphisms defined there; $D\subset L_t$. The order of $\operatorname{Gal}(L_1/M)$ is prime to $p$, since it embeds in a product of two copies of $(\mathcal O/p)^\times$. The $\mathcal O/p^t$-span of $W_t$ in $B(D)/p^t$ is free of rank one: (4) excludes local $p$-divisibility, $B(D)[p]=0$, and the completed free Mordell–Weil lattice is torsion-free over the DVR $\mathcal O_p$. The action on that span is via $\chi\bmod p^t$. Thus $K_t/M$ is Galois. Indeed a conjugate of $W_t$ differs from an integral CM multiple by $p^t$ times a $D$-point. In the translations of division points, a conjugation by $g\in G_M$ acts on the subgroup in $B[p^t]$ by
$$
               \eta_t(g)=\lambda_{c,p^t}(g)\chi(g)^{-1}\pmod {p^t}.       \tag{5}
$$
This follows by evaluating the Kummer pairing on $W_t$ after conjugation. In particular the source character enters inversely. The congruences $E_{t+1}\equiv E_t\bmod p^t$ give $K_{t+1}\supset K_t$.

We prove total ramification, using normalized absolute valuation $v(p)=1$. On unramified good models of $A_1,B$ both residual CM characters on inertia equal $\omega_2$. Thus $e(L_1/M_p)=T$ in any completion, the extension there is tame, and
$$
                     \eta_1|_{I_p}=\omega_2^{\,2-p}.
$$
Its image has order $T/3>p-1$, since $\gcd(p-2,T)=3$. Every local $p$-preimage $Q$ of $W_1$ is formal, and its good formal parameter has valuation $1/(np^2)$. For this last statement, the series $[p](X)$ over the unramified base has linear coefficient $p$, coefficients of degrees $1<i<p^2$ divisible by $p$, a unit in degree $p^2$, and all later coefficients integral. Terms involving $p$ have valuation greater than 1 on the formal group. Since $v(W_1)=1/n<1$, the sole contributing smallest term must be the $p^2$-th power. The denominator of $v(Q)$ forces the ramification index over $(L_1)_w$ to be at least $p^2$. Its degree there is at most $p^2$, by the order of $B[p]$. This proves full and totally ramified translations at $t=1$.

Fix compatible embeddings into a local algebraic closure of $M_p$ and write $l_t,k_t$ for the local fields. Commutators of $\operatorname{Gal}(k_1/M_p)$ with its translations exhaust $\operatorname{Gal}(k_1/l_1)$: use an inertia element for which $\eta_1-1$ is a unit in (5). Thus every subfield of $k_1$ abelian over $M_p$ lies in $l_1$. Both $l_t/M_p$ and the maximal unramified extension of $M_p$ are abelian. Their compositum has intersection with $k_1$ exactly $l_1$. Consequently, even over $l_tM_p^{\rm nr}$ the residual Kummer extension given by $W_t$ has all $p^2$ translations. Here $W_t-W_1$ is a $p$-multiple of a point over $D$. Multiplication by $p^{t-1}$ of the $p^t$-division points maps their inertia translations onto this full residual image. An additive subgroup of $(\mathcal O/p^t,+)$ surjecting after this reduction equals the whole group, by Nakayama over $\mathbf Z_p$. Since $l_tM_p^{\rm nr}$ is the maximal unramified extension of $l_t$, the original local inertia is all of $B[p^t]$. The argument works at each $w\mid p$; equivalently one can conjugate since the eigenpoint span is stable over $M$. It gives the full global group as well. Formula (5) and the same invertible commutator show $K_t\cap M^{\rm ab}=L_t$.

At any place of $L_t$ away from $p$, $B$ has good reduction. It has potential good reduction, inertia fixes $B[p]$ over $L_t$, and the torsion-free kernel $1+pM_2(\mathbf Z_p)$ has trivial intersection with the finite inertia image. Apply Néron–Ogg–Shafarevich. The division scheme at a point of the proper good model is finite étale. Thus $K_t/L_t$ is unramified. At all places above $S$ the actual local division from §2, together with the rationality of $B[p^t]$ over $L_t$, gives complete splitting. For general $t$ class field theory thus gives a quotient of $\operatorname{Cl}_{p^{t+1}\mathcal O_{L_t}}(L_t)$ by the pole prime classes onto $(\mathcal O/p^t)(\eta_t)$, with each $p$-local unit group surjecting. Indeed $1+p^{t+1}\mathcal O_w$ consists of $p^t$-powers by the $p$-adic logarithm and exponential. We next replace this rough modulus by the exact one for the residual level.

## 4. The exact residual break and the distinguished line in the ray class group

Fix $w\mid p$ of $L=L_1$, write $l=L_w$, and write $k$ for the local field $k_1$. Its absolute ramification index is $Tp^2$. In its integer-normalized valuation the good formal parameter $X$ of a $p$-division point $Q$ of $W_1$ has value $p-1$. For any nonidentity translation $\sigma$, $\sigma Q=Q+T_\sigma$ with $T_\sigma\in B[p]\setminus\{0\}$. Its parameter has integer valuation $p^2$. The power series of the good formal group $F(X,Y)$ satisfies $F(X,Y)-X=Y(1+\text{terms in }(X,Y))$. Hence
$$
              v_k(\sigma X-X)=p^2,\qquad
              v_k(\sigma X/X-1)=p^2-p+1=b.
$$
Take integers $a,h$ with $a(p-1)+hp^2=1$. Then $a$ is a $p$-unit, and $\pi_k=X^a\pi_l^h$ is a uniformizer of $k$. Raising a $1$-unit of positive depth to the $a$-th power preserves its depth, also for negative $a$. It follows that $v_k(\sigma\pi_k-\pi_k)=b+1$ for every nonidentity $\sigma$. The extension is totally ramified, so the whole group is its $b$-th lower group and the next lower group is trivial. The single upper break equals the lower one. Local reciprocity maps $U_w^b=1+\mathfrak p_w^b$ onto all translations and kills $U_w^{b+1}$. This proves (1) and (2), including the individual surjectivity. It is necessary here to use the division point as well as the eigencharacter to find the **size** of the break; its residue modulo tame inertia alone would not determine it.

There is a finite criterion with one distinguished possible line even if the global Mordell–Weil rank is large. Let $G=\operatorname{Gal}(L/M)$, $R=\operatorname{Cl}_{\mathfrak m}(L)/p$, and take its $\mathbf F_p$-isotypic projection $R_\eta$ for the simple $\mathbf F_p[G]$-module $U=(\mathbf F_{p^2},\eta_1)$. The two conjugate characters over $\mathbf F_{p^2}$ specify a single simple module over $\mathbf F_p$. The group $G$ is abelian of order prime to $p$, and the image of $\eta_1$ contains a nonscalar by §3. Therefore the indicated simple algebra factor of $\mathbf F_p[G]$ is $\mathbf F_{p^2}$; throughout this paragraph dimensions and spans in $R_\eta$ use that field. Let
$$
 \mathcal D(c,p)=\operatorname{pr}_\eta
              \left(\sum_{w\mid p}\operatorname{im}(U_w^b\longrightarrow R)\right),
 \qquad
 P_S=\left\langle\operatorname{pr}_\eta[\mathfrak Q]:
                        \mathfrak Q\mid q,\ q\in S\right\rangle_{\mathbf F_{p^2}} .
$$
Then $\dim\mathcal D(c,p)\le1$, and a genuine comparison forces
$$
          \dim\mathcal D(c,p)=1,\qquad \mathcal D(c,p)\not\subset P_S.     \tag{6}
$$
These assertions refer to the original ray group prior to deleting the poles. Together they are equivalent to the existence of a quotient of this particular ray group of the form (2) with the indicated last local image. They do not assert the realization of a comparison from an arbitrary such quotient.

Here is the dimension calculation. Before imposing the global relations, the sum of the $U_w^b/U_w^{b+1}$ is induced from one decomposition group $G_w$ acting on the residue field $k_w=\mathbf F_{p^{2f}}$, with $f$ the residue degree over $M_p$. For an inertia generator, on dividing by a local uniformizer to the $b$-th power the multiplier is $\omega_2^b=\omega_2^{2-p}$. Locally the absolute ramification index is $T$, so a uniformizer has this fundamental character to exponent one before taking the $b$-th power. It follows that every $\mathbf F_p$-intertwiner with $U$ on inertia is already linear over $\mathbf F_{p^2}$ in the natural residue embedding. A residue Frobenius lift $g$ acts on $k_w$ as $x\mapsto a x^{p^2}$ for a residue unit $a$. Its $f$-th power lies in inertia. The equation $a x^{p^2}=\eta_1(g)x$ has a one-dimensional space of solutions over $\mathbf F_{p^2}$: the required norm identity is
$$
           N_{k_w/\mathbf F_{p^2}}(a)=\eta_1(g^f)=\eta_1(g)^f.
$$
The first equality is exactly the inertia action on the same graded piece and the last uses $\eta_1(g)\in\mathbf F_{p^2}^\times$. This proves the dimension by finite-field Hilbert 90. It computes $\operatorname{Hom}_{G_w}(U,k_w)$; since $p\nmid |G|$, semisimplicity also gives the multiplicity in the opposite Hom. Frobenius reciprocity now gives multiplicity one in the full induced group, including when $p$ has several primes in $L$. Taking its image in $R$ proves the bound. The quotient (2) proves (6). Conversely if (6) holds, linear algebra on $R_\eta/P_S$ supplies a quotient nonzero on the distinguished line. Every local image maps onto it: the images of the individual $w$ are conjugate, their full $G$-spans coincide, and their images in $U$ are stable under inertia at $w$ with nonscalar multiplier. Thus any nonzero such image equals $U$.

Both tests in (6) are explicitly finite from the given $p,c$ and the actual denominator support. For example, ordinary unramified $p$-classes alone have zero restriction on the indicated local units. If the deepest unit line is already killed by the global unit and $p$-power relations, no value of the denominator support can give a comparison. If it survives, *one* actual split pole whose projected prime classes span that line suffices to exclude the comparison at $p$, whatever the dimension of $R_\eta$. The same test applies to the span from an arbitrary number of actual poles. All prime ideals above the pole are taken, so no choice of a favorable Frobenius orientation is involved.

For clarity about the independence of the obstruction, if $\mathcal D(c,p)\ne0$ take a nonzero element $h$ on this line inside the full elementary ray group $R$. Take the modulus-stable elementary ray class field over $L$. It is Galois over $\mathbf Q$, and its relative group over $L$ is $R$. Each element in this $\eta_1$-component is a commutator over $M$, since some $g\in G$ has $\eta_1(g)-1$ invertible on that component. Thus $h$ can be lifted fixing any further prescribed finite abelian extension of $M$ (and its conjugate over $\mathbf Q$). Chebotarev supplies rational primes split in $L$ and those additional fields, having $h$ as the Frobenius of one prime over them in the elementary ray extension. Such a rational prime already has the correct split congruence $q=1\bmod p$ by the Weil pairing in $L$, and its projected class spans the forbidden line. This verifies that ordinary abelian splitting does not force the pole to pass (6). No prime supplied by this construction is claimed to be a pole of an original curve.

## 5. The range of a fixed division field

Write $\Lambda=e((B(D)/\mathrm{tors})\otimes\mathbf Z_p)$. Its coefficient ring is $\mathcal O_p$. The selected finite character on the point side over $M$ is now literally $\chi$. Its complex Hecke twists in the tangent CM type are $\phi_c\chi^{-b'}$ for $(b',n)=1$ and $b'=1\bmod3$. This follows either from (3) or by the Galois conjugacy calculation in the rational Mordell-curve theorem cited above. The character on $D$ is the same fixed $\chi$ used in that theorem's primitive average. The prime-to-$p$ conductor, root number and two CM orientations must be taken for this orbit. Section 1 here ensures good reduction of $B$ at $p$, so the square root of the conductor away from $p$ is comparable up to absolute constants to $1+\prod_{q\ge5,6\nmid v_qc}q$. The [unrestricted primitive-value and derivative theorem](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) as applied in that companion theorem gives zero multiplicity at positive sign, and multiplicity one at negative sign, above its effective threshold. The nonzero first coefficient (4) rules out zero. Hence $\Lambda$ is free of rank one in this range. This uses arithmetic multiplicity for the selected orbit only.

For each $t$, $W_t$ generates $\Lambda/p^t$. Fixing $c,p$ fixes $\Lambda$ and its reduction in $B(D)/p^t$; torsion is prime to $p$. Two generators differ by a CM unit modulo $p^t$ and a $p^t$-multiple in $B(D)$. Over $L_t$ they define exactly the same division field. Thus at multiplicity one the fields in part 3 are independent of the original equation and its comparator, once $c,p$ are fixed (isomorphic rational sixth-power models are transported through their rational scaling). If an actual comparison exists, one can find a generator without knowing it by enumerating $D$-points $P$ and testing divisibility of $E_1P$ by $p$ in $B(D)$ through the finite division polynomial. The search succeeds since the rank-one summand is primitive in the completed free group; $E_tP$ then works at every level. Testing the finite groups in (6) requires no Mordell–Weil enumeration and works outside the multiplicity-one range as well.

The residual exact conductor, the ray-line test and the three-point descent apply for arbitrary sextic targets $c$. Even when all these local and global tests pass, an isolated exceptional coefficient is not excluded by this theorem alone.
