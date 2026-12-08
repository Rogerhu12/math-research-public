# Distinct actual Eisenstein cubic twists, the support on which they differ, and a compulsory nonprincipal prime

**状态：已证明。** 本文只处理同一原椭圆曲线已经达到的非分裂 Cartan 层数及其真正的二次商域，不以抽象局部角色的存在代替原表示。第5节的加深模数只用于实际对角角色与迹，不宣称在加深模数存在 Cartan 像。全体非 CM 椭圆曲线的绝对异常素数上界仍未完成。


Let $E/\mathbf Q$ be non-CM, with invariant $J$. Select finitely many attained nonsplit Cartan prime-power levels $m=p^h$, one per genuine coefficient prime $p>37$, whose actual quotient field is $M=\mathbf Q(\zeta_3)$. Put $B_*:y^2+y=x^3$, or $Y^2=X^3+16$ in short coordinates. Fix the CM action for which $[\zeta_3](X,Y)=(\zeta_3 X,Y)$ and the orientation of each rotation $\lambda_m$ matching the reference $\psi_m$ at the coefficient. Write
$$
 \nu_m=\lambda_m/\psi_m,\qquad \beta_m=\nu_m^4,\qquad \theta=\nu_m^6.
$$
These are characters of $G_M$. The values of the $\beta_m$ are canonically in $\mu_3\subset M$ and $\theta$ is one quadratic character independent of $m$. Group **actual levels** by equality of the entire character $\beta_m$ and let $P_i$ be the product of the powers in the $i$th nonempty group. The product over all groups is denoted by $P$. No bound on the number of levels in a group is assumed. The earlier [simultaneous rational twist theorem](../results/R2119-simultaneous-rational-twists-at-the-eisenstein-and-gaussian-cartan-primes.md) and [unit and angle theorem](../results/R2119-counting-the-actual-eisenstein-cubic-angles-and-testing-the-remaining-quartic-part.md) give $\nu_m^{12}=1$, including the actual coefficient prime. When $\theta=1$ the quadratic character $\nu_m^3$ is common and has a rational quadratic extension. Consequently every single group then supplies an isomorphism of full rational modules $E[P_i]\simeq B_i[P_i]$ for one rational sextic twist $B_i$ of $B_*$. The same quadratic twist works in all groups.

Let
$$
 U=\prod_{q\ge5,\ v_q J>0,\ 3\nmid v_q J}q.
$$
The primes in this product are called active. At an active prime, and at a fixed prime of $M$ above it, the two possible restrictions of $\beta_m$ to inertia are inverse, nontrivial cubic characters. This includes $q=p$ by the finite correction in [R294, (294.4)–(294.5)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md); the ratio to the good coefficient-place reference has the same cyclic tame kernel as the geometric inertia. Elsewhere outside six those characters are unramified, including at all true poles after taking the fourth power. These local statements, including the character on the other prime over a split $q$ by anticyclotomic conjugation, are proved in §1 of the unit and angle theorem. Put $U_{ij}$ equal to the product of the primes in $U$ at which the two chosen groups have different inertia restrictions.

**Distance and cumulative bound.** Define
$$
 \kappa=\begin{cases}(8/3)\exp(2/3),&\theta=1,\\
                      (4/3)\exp(2/3),&\text{otherwise}.
        \end{cases}
$$
For every $\epsilon>0$ there is an effective constant, independent of $E$, the levels and their number, such that two distinct groups satisfy
$$
           U_{ij}\gg_\epsilon \min(P_i,P_j)^{\kappa-\epsilon}.        \tag{1}
$$
For any $b\ge2$ of the groups, ordered $P_1\ge\cdots\ge P_b$, one has
$$
 \lfloor b^2/4\rfloor\log U'
 \ \ge\ (\kappa-\epsilon)\sum_{j=2}^b(j-1)\log P_j-O_\epsilon(b^2).    \tag{2}
$$
Here $U'$ can be taken to be $U$ or just the product of the union of the actual difference supports in the chosen groups. The larger of the two exponents applies, in particular, whenever any of the actual $M$-primes is $5\bmod12$. At every split $q$ there is the further explicit integer test in §2. One can omit from $U'$ all split $q$ smaller than $P_b^2/4$ in the first row, or smaller than $P_b/2$ in the second. Thus arbitrarily many such primes can make no contribution to (2); there is no condition on their product. With $\theta=1$, if the residual difference support, after these deletions, violates (1) for every pair of selected levels, then a single rational sextic twist gives the full rational module at their entire product.

**An integer for all levels, and an actual exclusion.** Suppose the geometric cubic inertia of $E$ over $M$ is trivial at two and three. One can test this intrinsically as follows. At two omit the active condition $v_2J>0,\,3\nmid v_2J$, and at three omit the conjunction $J-1728=-3h^2$ in $\mathbf Q_3$ and $(h-24)/(h+24)\notin\mathbf Q_3^{\times3}$. These are precisely the two conditions for triviality, by [the compulsory-unit theorem](../results/R2119-a-compulsory-cubic-inertia-value-for-the-actual-eisenstein-cartan-field.md). Suppose all primes in $U$ split in $M$. Set
$$
 e_q\in\{1,2\},\quad e_q\equiv v_qJ\pmod3,\qquad
 C_J=\prod_{q\mid U}q^{e_q},\qquad
 V=\{q\mid U:q\not\equiv1\bmod9\}.
$$
For every $q\mid U$ choose a generator $\pi_q$ of a prime of $M$ above $q$ and put
$$
 D_j(q)=\left|(\pi_q^j-\bar\pi_q^j)/\sqrt{-3}\right|,
       \qquad j=6\quad(\theta=1),\qquad j=12\quad(\theta\ne1).
$$
These are well-defined positive integers independent of the choices. If $C_J\not\equiv4\bmod9$, then the **entire** product satisfies
$$
                 P\mid\operatorname{lcm}_{q\in V}D_j(q).              \tag{3}
$$
Take the empty least common multiple to be one. Section 3 gives a sharper algorithm keeping each signed residue, not merely its nontriviality. There is no restriction on the sizes or number of active primes $1\bmod9$, on the true poles, or on the remaining quartic contacts.

In particular, suppose $7$ is an active prime, is the only member of $V$, and $e_7=1$. Then **every actual quotient field $k$ for every $p>37$ has $7$ split and both primes above $7$ nonprincipal**. This excludes all nine class-number-one fields at once. It applies on a nonempty original rational cube class with the local Cartan requirements at two and three actually compatible, as proved in §4. The condition addresses the original curve even if its other positive contacts, its denominator, and its apparent quartic contact support are large. It does not bound the class number of an unrestricted $k$.

## 1. A small prime detects a pair on the original curve

The quotient $\xi=\beta_i/\beta_j$ is a nontrivial anticyclotomic Hecke character of order three on $M$. At $q\mid U_{ij}$ the character has tame conductor exponent one at each prime over $q$, and outside $6U_{ij}$ it is unramified. The conductor norm therefore satisfies $N\mathfrak f_\xi\ll U_{ij}^2$ with an absolute constant: at two the cubic character is tame, and at the unique prime above three all cubics kill $1+(1-\zeta_3)^4\mathcal O_{M,3}$ by the local cube map. At a prime where the two original characters ramify in the same direction their quotient really is unramified. Apply [R229 Theorem 229.1](../results/R229-cubic-hecke-burgess-and-stronger-conductor-growth.md) to this quotient. Exclude just the conductor and all primes above six; their radical norm satisfies (229.2) with fixed exponent. For each $\delta>0$ this gives a split rational $q\ge5$ and a prime $\mathfrak q$ above it with
$$
 \xi(\mathfrak q)\ne1,\qquad q\ll_\delta
        U_{ij}^{\,3/(4\exp(2/3))+\delta}.                              \tag{4}
$$
In particular none of the selected coefficient primes equals $q$, since all are inert in $M$. We did not exclude any other bad primes of $E$ or of the individual cubic characters.

At a potential multiplicative prime both Cartan lines at $q$ preserve the primitive Tate line at the whole attained level. The unipotent is killed at that level by the actual Tate criterion. A generator of the Tate line is a unit in the regular module over the unramified quadratic order modulo $m$, so its stabilizing Cartan character is scalar on the whole module. Frobenius acts by a sign on the Tate quotient; hence $q=1\bmod m$ at every original $m$. In particular $q\ge P_iP_j+1$. This already gives $4\sqrt q\ge\min(P_i,P_j)$.

In the potentially good case choose **one** degree-one good Frobenius lift in the local $G_M$ of $E$. One can make a good-reduction extension totally ramified: quotient by the kernel of the finite geometric inertia, take the closed procyclic section generated by a lift of Frobenius in this quotient, and pull back its open image. The residue field remains $\mathbf F_q$, and Néron–Ogg–Shafarevich gives good reduction. Thus the original trace is one integer $a$ with $|a|\le2\sqrt q$. The same lift $g$ works in every coefficient, and the unramified quotient $\xi$ still has its specified nontrivial value. In particular $\omega_i=\beta_i(g)\ne\omega_j=\beta_j(g)$ in the fixed $\mu_3$, even if both cubic characters separately ramify. On the fixed reference the oriented Frobenius $\pi$ has norm $q$ and generates one of the two primes above $q$.

If $\theta=1$ the common quadratic factor takes a single sign $\kappa(g)$. For each of the two groups,
$$
                     a\equiv\kappa(g)\operatorname{Tr}(\omega_i\pi)
                     \pmod {P_i}.
$$
The two integer traces differ. Equality would give equality up to conjugation of the two roots of the same trace and norm. Equality in the same orientation would give equal units, and equality in opposite orientations is impossible because the roots generate opposite prime ideals. At least one nonzero integer difference is divisible by its full $P_i$ and has absolute value at most $4\sqrt q$. This proves $\min(P_i,P_j)\le4\sqrt q$.

If $\theta$ is not identically one, consider its value at $g$. For $\theta(g)=1$ the squares of the congruences remove all possibly varying signs. The squared traces for the two distinct $\omega$ are unequal, since equality before or after negating one root would require equal units up to sign or equal conjugate prime ideals. Two elements of $\mu_3$ never differ by $-1$. At least one nonzero difference $a^2-\operatorname{Tr}(\omega_i\pi)^2$ has absolute value at most $4q$ and is divisible by its full $P_i$. For $\theta(g)=-1$ set $y_i=(\omega_i\pi-\overline{\omega_i\pi})/\sqrt{-3}\in\mathbf Z$. The actual trace relation gives $a^2=3y_i^2\bmod P_i$ because the remaining fourth-order scalar has square $-1$ and conjugate its negative. Here $y_i\ne0$ by the unequal primes, $3y_i^2\le4q$, and $3y_i^2$ cannot be a rational square. Again $P_i\le4q$. Combining with (4) and choosing $\delta$ sufficiently small proves (1).

Sum $\log U_{ij}$ over all unordered pairs in the chosen $b$ groups. At any rational prime there are just two inertia orientations. If $d_q$ groups take one orientation, its contribution is $d_q(b-d_q)\log q\le\lfloor b^2/4\rfloor\log q$. This proves (2) and keeps the different true sizes of the $P_i$. For example, if every group has $P_i\ge X$, the factor multiplying $(\kappa-\epsilon)\log X$ in the resulting lower bound for $\log U'$ is $\binom b2/\lfloor b^2/4\rfloor$. This factor tends to two, uniformly in the support size.

## 2. The full wrong group at a split active prime

We recall the single residual prime forward/reverse comparison of [the ordinary-contact note, §§1–2](../notes/2026-12-07-the-cubic-discrepancy-at-ordinary-contacts-and-the-actual-reversed-primes.md). We give a whole-group proof to retain $P_i$ and to normalize the rational cube class relative to $B_*$. For a rational $b$ let $\varkappa_b(g)=g(\sqrt[3]b)/\sqrt[3]b$ on $G_M$. Fix a place over $q\mid U$ split in $M$. All selected coefficients are distinct from $q$. The raw geometric inertia contains order three. After good reduction the curve of invariant zero over $\mathbf F_q$ has the action of $\mathcal O_M$, identified by putting the chosen $\zeta_3$ on the differential. It is ordinary. Frobenius $g$ on a degree-one good fibre acts by $\pi_E\in\mathcal O_M$; on the good reference it acts by $\pi_*$. Both elements generate the **same** prime above $q$ in this identification: determinant is $q$ and Frobenius has zero differential, so both are in the kernel of the same reduction embedding $\mathcal O_M\to\mathbf F_q$. Their quotient lies in $\mu_6$. To see that the CM action is integral in this argument, the order generated by the order-three automorphism is $\mathcal O_M$ itself; the ordinary endomorphism algebra is $M$. Inertia and this Frobenius commute on the good fibre. Changing the totally ramified good field can multiply $\pi_E$ by a geometric unit, which does not change the assertion about its ideal.

On $E[m]$ the order-three inertia element has nonscalar reduction and generates the unramified quadratic Cartan algebra over $\mathbf Z/m$. Equivalently the two possible identifications of its $\mathcal O_M/m$ action with the oriented Cartan scalars are the identity and conjugation. This holds over the whole unramified ring, since the two primitive roots of the separable cubic-unity polynomial lift uniquely. Therefore in the orientation on geometric endomorphisms fixed by the differential the two values of $\lambda_m(g)$ are exactly $\pi_E$ and $\bar\pi_E$ respectively. They can agree on this lift without agreeing on inertia; it is the order-three inertia that selects the label on the entire decomposition group.

In the forward choice, $\beta_m|_{I_q}=\varkappa_J|_{I_q}$. Here is the normalization. In a minimal short integral equation at $q\ge5$ let $\Delta$ be the discriminant and take $u$ of valuation $v_q\Delta/12$ in a good extension, choosing its unit factor after a finite unramified base change. The rescaling $(x,y)=(u^2x',u^3y')$ gives a good equation. On the special fibre the inertia action from this rescaling has multiplier $(g u/u)^{-1}$ on the invariant differential; on fourth powers this equals $\varkappa_\Delta^{-1}$. Both sides ignore units on inertia, because the residue characteristic is prime to three. Since $v_qJ=3v_q(c_4)-v_q\Delta$, this equals $\varkappa_J$ there. The reference is good at $q$. Equivalently, one can use the normalization $4\gamma/J$ in the ordinary-contact note: the fourth power on $y^2=x^3+t$ relative to $y^2=x^3+1$ is $\varkappa_t$ by scaling by a sixth root of $t$, and our reference has $t=16\equiv2$ modulo rational cubes. Both derivations give the same forward class. In the reverse choice $\beta_m|_{I_q}=\varkappa_J^{-1}|_{I_q}$. These are distinct at an active prime.

Suppose the whole group $i$ is reversed. If $\theta=1$, the identity $\nu_m(g)=\kappa(g)\beta_i(g)$ on all members of that group gives
$$
                \bar\pi_E\equiv \kappa(g)\beta_i(g)\pi_*
                                     \pmod {P_i\mathcal O_M}.
$$
The difference is nonzero, as the two sides before reduction generate distinct primes of $M$. Its norm is at most $4q$ and is divisible by $P_i^2$, so $P_i\le2\sqrt q$. Without assuming $\theta=1$, the identity $\nu_m^2=\theta\beta_m^{-1}$ gives
$$
                \bar\pi_E^2\equiv\theta(g)\beta_i(g)^{-1}\pi_*^2
                                     \pmod {P_i\mathcal O_M}.
$$
Again the difference is nonzero; it has norm at most $4q^2$. Thus $P_i\le2q$. In either case raising to the sixth power in the relevant congruence, using $\pi_E/\pi_*\in\mu_6$, also gives
$$
                 P_i\mid D_j(q),\qquad j=6\text{ or }12               \tag{5}
$$
as in the theorem. The quotient by $\sqrt{-3}$ is integral in $\mathbf Z$ (write $\pi_q^j=a+b\zeta_3$) and this division loses no prime above $37$. No nonzero power of $\pi_q$ is real because its ideal and its conjugate are different. An arbitrary generator differs from either $\pi_*$ or its conjugate by a unit killed by $j$. This verifies the effective and size deletions in (2): any differing pair must contain a reversed group, so a prime that cannot reverse either can be discarded. These assertions give the full-group version of the earlier single-prime criterion and retain its local information at the coefficient powers.

## 3. The signed equality at three in the absence of cubic geometric inertia at two and three

Every anticyclotomic cubic character of $G_M$ is a Kummer character $\varkappa_b$ for a rational $b$, unique modulo rational cubes. Indeed Kummer classes over $M$ are in $M^\times/M^{\times3}$. Conjugation on $\mu_3$ inverts, so the anticyclotomic action on the character gives invariance of its Kummer class under conjugation. Restriction on rational cube classes is injective by norm, and every invariant class is rational by taking its norm and inverting the exponent two modulo three. Apply this to $\beta_i$. At a prime outside three the inertia restriction is detected by the local valuation of $b$ modulo three: over a field of residue characteristic different from three any cubic Kummer extension of a unit is unramified. Conversely at ramification degree prime to three a nontriple valuation forces tame cubic ramification. This applies at every $q\ne3$; at two our reference is good and therefore $v_2b=0\bmod3$ when the raw geometric cubic inertia is trivial. At every positive active prime (now all split) §2 determines precisely the sign of its valuation. At all other primes outside $2,3$, including a coefficient, the ratio is unramified by the full character/inertia comparison above. In particular the unit numerator here does not mistakenly include poles with nontriple valuation.

At $3$, put $B_1:y^2=x^3+1$. Its two-torsion is rational over $M$. Its finite inertia over $M_3$ commutes with the fixed CM action and thus acts on the good fibre by a unit of $\mathcal O_M$ (the centralizer of $M$ in the rational ordinary or supersingular endomorphism algebra is $M$). Its reduction on $B_1[2]$ detects every nontrivial third-order unit. Hence its fourth power is trivial on inertia. The sixth-root twist to $y^2=x^3+16$ has fourth power $\varkappa_{16}=\varkappa_2$ by the scaling computation above. The assumed triviality of the original cubic inertia therefore gives $\beta_i|_{I_{M,3}}=\varkappa_2^{-1}|_{I_{M,3}}$. Thus $\varkappa_{2b}$ is unramified. This anticyclotomic cubic character is trivial on the *entire* local group: $M_3/\mathbf Q_3$ is ramified quadratic, its conjugation acts identically on the residue Galois group, and only the identity in $\mu_3$ equals its inverse. Consequently $2b$ is a cube in $M_3$ and hence in $\mathbf Q_3$ by the norm-degree-two argument. In particular $v_3b=0\bmod3$. In rational cube classes the remaining valuation data now determine $b$, including its sign since $-1$ is a cube.

For each group there is therefore a choice $\epsilon_i(q)\in\{1,-1\}$, equal to the actual orientation in §2, satisfying
$$
 \beta_i=\varkappa_{\prod_{q\mid U}q^{\epsilon_i(q)e_q}},\qquad
       \prod_{q\mid U}q^{\epsilon_i(q)e_q}=4\pmod 9,\qquad
 \epsilon_i(q)=-1\Longrightarrow P_i\mid D_j(q).                     \tag{6}
$$
The middle equality is an equality in $(\mathbf Z/9)^\times$ with negative exponents interpreted as inverses. Every factor is $1\bmod3$. A rational 3-adic unit is a cube precisely when it reduces to $\pm1\bmod9$; of the two possibilities for $2\prod q^{\epsilon e_q}$, its residue modulo three is $2$, hence it equals $-1\bmod9$. Dividing by two gives $4\bmod9$. If the unsigned product is not $4$, some visible prime must be reversed. Hence each $p^h$ divides the least common multiple in (3). The levels are pairwise coprime, so their whole product divides this same integer. In using (6) one can precompute both the possible signs and their signed products; in particular, if no signs satisfying both tests remain at a given $p$, its supposed Cartan quotient cannot be $M$.

## 4. A compulsory nonprincipal ideal for every possible original field

Suppose the hypotheses of (3) hold, $7$ is the sole visible prime and $e_7=1$. The unsigned product is $7\bmod9$ and (6) forces the reverse orientation at seven. If $M$ were the true field, §2 gives $p^h\le2\cdot7=14$, impossible. Now take *any* original nonsplit $p>37$, with true quotient $k$ initially unknown. The tame geometric inertia at seven contains an element of order three on $E[p]$, since $3\nmid v_7J>0$. This determinant-one rotation is interior (each determinant-one exterior element squares to $-1$). In particular $p=2\bmod3$. Its geometric Frobenius conjugation is trivial since $7=1\bmod3$; exterior elements invert norm-one rotations. Thus the decomposition group at seven is interior, and seven splits in $k$.

If one of the two primes above seven were principal, choose a generator $\alpha$ of norm seven. Its trace $t$ has $|t|\le5$ and is nonzero: trace zero with norm seven would give the ramified field $\mathbf Q(\sqrt{-7})$, contrary to splitting. For $|t|=1,4,5$ the discriminants $t^2-28=-27,-12,-3$ all give $k=M$, already excluded. The remaining $|t|=2,3$ are excluded directly by the [actual principal-ideal formula](../results/R2118-full-depth-inertia-and-principal-ideals.md). At seven pass to a totally ramified good extension; its degree-one ordinary invariant-zero Frobenius has norm seven in $M$. All such roots are unit multiples of either prime generator in $M$, and the two conjugate primes give the same trace of their twelfth powers. There exists one generator of trace one (solve $1-28=-27$). The principal formula for $(\alpha)$ makes the twelfth-power trace of $\alpha$ congruent at least modulo $p$ to this same integer. Indeed the twelfth-power inertia is trivial, and modulo $p$ the actual Cartan value equals one of the roots of the lifted Frobenius even when the residual Frobenius is scalar. Write $A_0(t)=2,A_1(t)=t$ and $A_n(t)=t A_{n-1}(t)-7A_{n-2}(t)$. The two integer differences are
$$
 A_{12}(2)-A_{12}(1)=139104=2^5 3^3\,7\,23,\qquad
 A_{12}(3)-A_{12}(1)=290304=2^9 3^4\,7 .
$$
In more detail $\alpha^{12}$ equals the actual twelfth power modulo $p$ on this principal ideal, and applying conjugation (or dividing $7^{12}$ by the same units) gives the corresponding congruence for $\bar\alpha^{12}$. Neither nonzero trace difference has a divisor $p>37$. This contradiction proves both oriented primes are nonprincipal. It did not require $\operatorname{Cl}(k)$ itself to be trivial or $p$ to avoid its order.

We verify that the condition in this example occurs with the genuine local demands of the Eisenstein field at the small primes. Merely taking a $3$-unit $J$ in $7\mathbf Q^3$ would fail: an Eisenstein quotient is ramified at three and requires the relevant geometric order-four inertia. Instead consider over $\mathbf Q_3$
$$
                  E_3:y^2=x^3+3x^2+6x,\qquad j(E_3)=1728/5 .
$$
After $t^4=3$ and $x=t^2x',y=t^3y'$, this has good special fibre $y'^2=x'^3-x'$ over $\mathbf F_3$. Its four points give trace zero and Frobenius $\Pi^2=-3$. Geometric inertia is cyclic of order four, acting faithfully on the good fibre by an automorphism $i_E$ with $i_E^2=-1$; there is no cubic inertia. A degree-one lift $g$ fixing $t$ acts on the good fibre by $\Pi$ and $\Pi i_E=-i_E\Pi$. An inertia generator $\tau:t\mapsto i_0t$ with $i_0^2=-1$ fixes $i_0$ in the unramified field. On $\sqrt{-3}=i_0 t^2$ both $\tau$ and $g$ act by the negative sign. Hence $\tau g$ fixes $M_3$, and its square on the Tate module is $(i_E\Pi)^2=-3$. For every $p>37$, $p=2\bmod3$, this polynomial gives the maximal unramified quadratic Cartan order over $\mathbf Z_p$ since $-3$ is a nonsquare unit. The element $\tau$ normalizes this Cartan by conjugation and sends its trace-zero generator to its negative. The local image is generated by $\tau,g$ (wild inertia acts trivially). Thus its normalizer quotient is exactly the local quadratic character of $M_3$, at every depth. The same applies in a sufficiently small neighbourhood of this local model. More explicitly, with $R=A^2/B$ one has $j(y^2=x^3+Ax^2+Bx)=256(R-3)^3/(R-4)$; its derivative at $R=3/2$ is nonzero. For all $J$ close enough to $1728/5$ solve locally for $R$ near $3/2$, use $A=3$ and $B=9/R$ close to six, and the displayed good reduction and its inertia and Frobenius calculations persist.

At two use $E_2:y^2+y=x^3+2x$. Its special fibre has three points and trace zero. Its discriminant is a unit, its invariant has valuation $15$, and there is no cubic inertia. Frobenius has characteristic polynomial $T^2+2$. For every $p>37$ take a unit of norm $-2$ in the unramified quadratic extension of $\mathbf Z_p$; the operator $z\mapsto u\bar z$ has this same characteristic polynomial. Both integral matrices are cyclic over $\mathbf Z_p$, since their reductions have separable quadratic characteristic polynomial and a cyclic vector lifts. They are therefore conjugate. This local normalizer model has nontrivial unramified quotient, precisely $M_2/\mathbf Q_2$, at all depths. The map $a\mapsto j(y^2+y=x^3+a x)=110592a^3/(27+64a^3)$ has nonzero derivative at $a=2$, so this same good special fibre occurs for every $J$ in a neighbourhood.

Finally $j(E_3)/7=27(64/35)$ is a cube in $\mathbf Q_3$ since its unit is $-1\bmod9$. And $j(E_2)/7$ is a cube in $\mathbf Q_2$ by its valuation and the fact that every dyadic unit is a cube. Both roots are integral in the respective fields. Choose by the rational integer Chinese remainder theorem infinitely many integers $c$ close to these roots at two and three, with $c=1\bmod7$. Then $J=7c^3$ has only the active prime seven outside six, both verified small-prime conditions hold, and all but finitely many such rational invariants are non-CM. All curves of each invariant are quadratic twists, which preserve projective normalizer quotients and are harmless to these local comparisons. The same active-support exclusion above was stated for all invariants meeting its valuation conditions, including ones outside this example.

The single residual forward/reverse comparison was established in the cited ordinary-contact note, including its special compensation arguments in the $v_2J=1\bmod3$ and positive square-denominator branches. The [two-division-field estimate](../results/R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md) compares the actual $E[2]$ field with that of one comparison curve on an earlier negative-square family. Formulae (1)–(2) compare instead different *actual original coefficient groups* for the same $E$, charging only the differing inertia restrictions. Formulae (3)–(6) use the original cubic inertia being trivial at both small primes with its reference correction and then control all attained levels, or an ordinary ideal in every possible original field. Unrestricted nonprincipal seven in a varying imaginary quadratic field remains possible.

## 5. The actual enlarged moduli, including when the detecting prime could be a pole

For each selected $m=p^h$ let $g_0$ be the greatest common divisor of all true pole orders, with $v_p(g_0)=+\infty$ when $J$ is integral. Put
$$
 m^+=p^{\min(2h,v_p(g_0))},\qquad P_i^+=\prod_{m\ {\rm in\ group}\ i}m^+,\qquad P^+=\prod_i P_i^+ .
$$
An attained $m$ divides every pole order, so $m\mid m^+\mid m^2$. All the numerical assertions (1)–(6) hold with $P_i^+,P^+$ in place of $P_i,P$. In (2) order the groups by their enlarged products. In particular for integral $J$ the pairwise lower bound has $\min(P_i,P_j)^{2\kappa-\epsilon}$, after adjusting $\epsilon$. The rational module isomorphisms in the introductory statements continue to be at the **attained** moduli. This section uses a character and the trace of the entire representation at $m^+$ without requiring a Cartan image there.

Indeed, on $G_M$ let $a_m$ be the actual diagonal character of [the doubled-character theorem](../results/R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md), reduced from $p^{2h}$ to $m^+$. It reduces to $\lambda_m$ and its trace and norm give the actual trace and determinant at the enlarged modulus. Its twelfth power is unramified away from $p$ at this modulus, including at every true pole because of their valuation multiples. At $p$ it is the twelfth Lubin–Tate power in our orientation. The oriented CM character $\psi_{m^+}$ exists at this modulus and has the same twelfth powers on all inertia. The quotient of these powers is globally trivial by $h_M=1$. Hence $a_m/\psi_{m^+}$ is the unique lift of $\nu_m$ into the twelfth roots of unity. It preserves the same $\theta$ and the same actual $\beta_i$. This is a statement about the full characters on $G_M$, not merely a congruence on a subgroup of inertia.

For a potentially good Frobenius at a split detecting prime the actual trace congruences in §1 therefore hold at $P_i^+$ already, without a distinct-root hypothesis. For the stronger, oriented eigenvalue calculation in §2, fix **one** degree-one good Frobenius $g$ at a split active prime $q$. Its action on the original Tate module, after the specialization identification, is $\pi_E$ and $\bar\pi_E$ on the two geometric eigenspaces. Pick a geometric inertia element $\tau$ of order three on the good fibre. For any one coefficient $p$, among $\tau^d g$, $d=0,1,2$, some has nonscalar residual action: the three values on the chosen Cartan line are different by distinct primitive cube-root factors, and at most one of them can be rational scalar. Its roots are consequently distinct mod $p$. By simple-root Hensel applied to the characteristic polynomial, the diagonal character $a_m(\tau^d g)$ is the corresponding *actual geometric eigenvalue* of $\tau^d g$ to precision $m^+$. Moreover $a_m(\tau)$ equals the correspondingly labelled geometric eigenvalue at the same full precision: it is a cube root since $a_m^{12}$ is unramified, its reduction has order three, and roots of unity of order dividing twelve lift uniquely. The reference is unramified at $q$. All the matrices involved on the geometric fibre commute, so dividing the eigenvalue for $\tau^d g$ by the $d$th power of the one for $\tau$ proves the asserted oriented eigenvalue comparison for the originally fixed $g$. This allows the auxiliary exponent $d$ to vary with $p$ without changing the common $g$ or the common value $\beta_i(g)$. It proves §2 with $P_i^+$, hence also (5), (6), all split-prime deletions and (3) with $P^+$.

To retain the full exponent in (1), the one remaining issue is a detecting potential multiplicative prime. Its actual split condition gives $q=1\bmod P_iP_j$, which alone need not give a bound by the square of the enlarged moduli. We prove the required version of the smooth ideal estimate, keeping its conductor cost unchanged. Let $L=\min(P_i^+,P_j^+)$ and $R=P_iP_j$. Then $R\ge L$. Define $s=2$ when $\theta=1$ and $s=1$ otherwise, so $\kappa=4s\exp(2/3)/3$. Suppose $H=U_{ij}\le L^{\kappa-\epsilon}$, shrinking $\epsilon$ to $0<\epsilon<\kappa$ as necessary. The conductor norm parameter $Q$ of R229 is $\ll H^2$. Fill the bad Euler factors at its conductor and the primes above six as in R229 (229.6), using no further deletions; write the resulting completely multiplicative cubic-valued function as $\widetilde\xi$. For $Q$ large let $X=Q^{3/8+\delta}$ and $y=X^{1/u}$, where $1<u<\exp(2/3)$ is close enough to its upper endpoint and then $\delta>0$ is small enough that
$$
                2(\kappa-\epsilon)(3/8+\delta)/u<s.
$$
As $L$ grows this ensures $y<L^2/16$ for $s=2$, and $y<L/4$ for $s=1$. In particular $\log(2y)=O_\epsilon(\log(2L))$. For every unfilled prime ideal of norm at most $y$ the value is one, apart from possibly the ideals over rational poles $q=1\bmod R$. Indeed every nontrivial unramified cubic value is at a split rational prime, and the actual enlarged trace congruences at potentials of good reduction have precisely the bounds of §1.

The total exponentially smoothed weight of ideals divisible by any of the possible exception ideals among those of norm at most $y$ is
$$
  \ll X\!\sum_{\substack{q\le y,\ q\ {\rm prime}\\q=1\bmod R}}\frac1q
        \ll X\,\frac{\log(2y)}R=o_\epsilon(X).
$$
For the first inequality each split $q$ contributes two ideals and the fixed-field sum of $\exp(-q N\mathfrak a/X)$ is $O(X/q)$ by the ideal count $A_M(z)\ll z$ and $q\le y<X$. For the second inequality sum over the integers $1+kR$ with $k\ge1$. Thus all but $o(X)$ of the weight of the $y$-smooth ideals have $\widetilde\xi=1$. All other values have real part at least $-1/2$. The proof of (229.10)–(229.13) now gives for their complete smoothed sum the lower bound
$$
  (\operatorname{Res}_{s'=1}\zeta_M(s'))X\,[1-(3/2)\log u]+o_\epsilon(X),
$$
which is positive of order $X$. In contrast the same filled Euler product and Burgess bound (229.8) give $\ll_\eta Q^{3/16+\eta}X^{1/2}=o(X)$ with $\eta<\delta/2$. All thresholds are effective for this fixed field. If $Q$ stays bounded, (4) supplies a bounded split detector; for $L$ greater than that bound it cannot be $1\bmod R$, and the good-trace comparison immediately bounds $L$. If $L$ is bounded, enlarge the constant in (1). This proves the enlarged numerical form of (1) for arbitrary pole support, and its sum (2) follows from the same binary inertia count. In particular the absence of an attained deeper Cartan layer cannot be inferred from, and is not used in, these bounds.

## 6. The same arithmetic test allowing all the other true cubic contacts

The restriction in §3 that every active prime split is unnecessary for the following form. It also admits cubic inertia at the small places. Keep $e_q$ as above. At every inert active $q$, define $\epsilon_i(q)=\pm1$ by $\beta_i|_{I_{M,q}}=\varkappa_J^{\epsilon_i(q)}|_{I_{M,q}}$. Both are nontrivial tame cubic characters of the same procyclic tame inertia quotient, so these are the only two possibilities, including at the coefficient using its finite character. On a split active $q$ use the forward/reverse sign of §2. All calculations in this paragraph can be made in the three-element group $(\mathbf Z/9)^\times/\{\pm1\}$.

At two set $a_2=0$ in $\mathbf Z/3$ if the raw geometric cubic inertia is trivial and allow $a_2=\pm1$ otherwise. Define $c_3=1$ when the geometric cubic inertia at three is trivial, and take $c_3=(h-24)/(h+24)$ in the active Cardano case of §3. Only its line matters, and write $u_3=3^{-v_3(c_3)}c_3$. Then every actual group admits a choice $\sigma=\pm1$, with
$$
 b=2^{a_2}3^{a_3}\prod_{q\mid U}q^{\epsilon_i(q)e_q}
                     \quad\bmod\mathbf Q^{\times3},\qquad
 a_3=\sigma v_3(c_3)\pmod3,
$$
$$
       [2^{1+a_2}]\prod_{q\mid U}[q]^{\epsilon_i(q)e_q}
                   =[u_3]^\sigma
         \quad\text{in }(\mathbf Z/9)^\times/\{\pm1\},\qquad
       \epsilon_i(q)=-1,\ q\ {\rm split}\ \Longrightarrow\
                               P_i^+\mid D_j(q).                       \tag{7}
$$
Here $\beta_i=\varkappa_b$. At two the reference is good and the extension $M_2/\mathbf Q_2$ is unramified, so precisely the displayed valuations modulo three can occur. At three the original raw fourth-power character on inertia has trivial cubic part in the inactive case. In the active case it has the same kernel on inertia as the faithful cubic character on the original $E[2]$ over $M_3$, computed by Cardano in the compulsory-unit theorem. Indeed the finite geometric inertia over $M_3$ is cyclic in the actual Cartan, orders of the geometric automorphisms are preserved on prime-to-three coefficient torsion, and the order-three subgroup acts faithfully on $E[2]$. Its cubic quotient has just two oriented faithful characters. The Cardano field is $M_3(\sqrt[3]{c_3})$, so this character is $\varkappa_{c_3}^\sigma$ on inertia for one choice of $\sigma$. Dividing by the reference inertia factor already computed in §3 shows that $\varkappa_{2b}/\varkappa_{c_3}^\sigma$ is unramified. It is anticyclotomic, so is trivial on the entire local group by the ramified quadratic argument in §3. Taking the rational cube class and splitting off its valuation proves (7). It is a necessary test: admissibility of abstract signs in (7) does not assert that they are all realized by curves.

For example suppose the two small geometric cubic inertias are trivial. It now suffices in (3) and in the whole-field seven result that **each visible prime**, defined by $q\not\equiv\pm1\bmod9$, be split. Keep $C_J$ as in §3, and replace its condition by $[C_J]\ne[4]$ in $(\mathbf Z/9)^\times/\{\pm1\}$. All inert active primes congruent to $-1\bmod9$ are permitted without restriction, just as the split active primes $1\bmod9$ were. They disappear in (7) in either orientation. If the only visible prime is seven and $e_7=1$, the same conclusions about the entire $P^+$ and the nonprincipal ideals in every possible $k$ hold.


## 核验与输入范围

原稿 blob `b3a39002ce03f5ff2b4f59b5d6e9ca23d698ef00`，root 全文审读；height 独立审读 §§2–6、kummer 独立审读 §§1、5。核验保留同一个良约化 Frobenius lift；在加深模数上，只有有向特征根比较才使用三阶惯性与单根 Hensel，普通迹比较直接使用实际对角角色的迹和范数。探测到的真极点按 $q\equiv1\pmod{P_iP_j}$ 保留为稀疏例外，未把它加入变化的 Hecke 导子。七处整数差用 $A_n=tA_{n-1}-7A_{n-2}$ 精确递推，其因式分解如正文；二、三处兼容例分别给出真实良约化模型与三处四阶惯性，不采用三进单位 $J$ 的无效例子。分析输入为文中链接的 R229，其固定域 Burgess 输入和效力已于整模数迹定理中逐项核验。
