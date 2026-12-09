# An original Heegner trace at every strict place of its marked Selmer class

Work in the attained nonsplit-normalizer setting of [R2118](R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md). Let $E/\mathbf Q$ be the original non-CM curve, $P=p^a$ the attained level, and $L$ its actual rotation field. In this result $L=\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$, and $p>37$ is inert in $L$. Use the genuine rational marked point $R=(c_4,c_6)$ on the corresponding curve

$$
 \begin{array}{c|c|c}
 L&B&J=j(E)\\ \hline
 \mathbf Q(\sqrt{-3})&y^2=x^3-1728\Delta&x(R)^3/\Delta\\
 \mathbf Q(i)&y^2=x^3-d_Bx,\quad d_B=1728\Delta/c_4&
                         1728x(R)^2/d_B .
 \end{array}

$$
These are the [two original marks](R2119-inherited-contacts-and-simultaneous-kummer-extensions-for-two-rational-cm-marks.md), with $J\ne0,1728$. Suppose $R$ has infinite order, and put

$$
 t=\min\{a,v_p(\operatorname{content}_{B(\mathbf Q)/\mathrm{tors}}R)\},
 \qquad D=\operatorname{den}(J).

$$
The separate finite-denominator theorems already show $t=0$ for all sufficiently large actual $p$ when $J$ is integral, and more generally along any family with $\log D=o(p^2)$. No such primitivity is assumed in the statements below.

There is a specified finite comparison character $\varepsilon$ of order

$$
                    e\mid\gcd(12,p+1).

$$
Over its degree-$e$ field $F$, defined in §1, the original $E$ and its quadratic twist $E^{(L)}$ each have a class in their finite $P$-Selmer group of exact order $p^{a-t}$. Both classes are zero at every place above $D$, and also at every place above $p$ if $R\in P B(\mathbf Q_p)$. They are not claimed to be independent after restriction to $FL$.

If $e\le2$, let $\eta$ be the quadratic character extending $\varepsilon$ with $\eta(c)=1$ for the chosen complex conjugation. The comparison then gives classes over $\mathbf Q$ on the two actual twists

$$
                         C=E^\eta,\qquad C'=E^{\eta\chi_L}.             \tag{1}

$$
For either of these curves choose any imaginary quadratic field $H$, of fundamental discriminant different from $-3,-4$, in which every prime dividing its conductor splits. Let $y_H\in C(H)$ denote the conductor-one Heegner trace for a rational modular parametrization $X_0(N_C)\to C$ taking the cusp at infinity to the origin. Then

$$
                  p^t y_H\in P C(H_w)\qquad(w\mid D).                  \tag{2}

$$
The same conclusion holds for $w\mid p$ whenever $R\in P B(\mathbf Q_p)$. It does not require $y_H$ to be globally $p$-primitive. If $y_H$ is nontorsion and $\operatorname{rank}C(\mathbf Q)=0$, one also has

$$
        p^{a-t}\mid[C(H)/\mathrm{tors}:\mathbf Z\bar y_H].              \tag{3}

$$
More generally §3 proves a single global Kummer-line identity, hence an exact comparison at **every** place, including the original own-prime unit case. A local zero in (2) can be automatic; no detecting Heegner trace or local nonzero value is presumed.

## 1. The comparison on the original finite Selmer group

Write $\mathcal O=\mathcal O_L$. The original one-ray construction in R2118, §§1–3, gives an oriented rank-one $\mathcal O/P$-character $\lambda$ for $E[P]$ over $L$. If $\psi_0$ is the character of the good CM reference $y^2=x^3+1$ or $y^2=x^3-x$, that construction gives $\lambda/\psi_0$ of order dividing twelve, with the same orientation at the whole attained level. The character $\psi_B/\psi_0$ is the actual sextic or quartic twist character, also of order dividing twelve. Thus

$$
              \varepsilon=\lambda/\psi_B

$$
has order dividing twelve. Both determinants are cyclotomic; consequently $\varepsilon$ has norm one and $\varepsilon^c=\varepsilon^{-1}$. Its order divides $p+1$, and its value at the full level is the unique Teichmüller lift of its reduction.

Let $H_0/L$ be cut out by $\ker\varepsilon$. Then $H_0/\mathbf Q$ is dihedral, with the chosen $c$ acting by inversion. Set $F=H_0^{\langle c\rangle}$. One has $[F:\mathbf Q]=e$ and $FL=H_0$. The chosen embedding of $F$ is real; no total-reality assertion is needed.

In rank-one frames, complex conjugation is coefficient conjugation followed by multiplication by a norm-one unit. Hilbert 90 over the unramified quadratic ring $\mathcal O/P$ permits adjustment of one frame so that an $\mathcal O/P$-linear map

$$
                            T:B[P]\longrightarrow E[P]

$$
commutes with $c$. One can see the lifting at every level by solving the trace-zero additive equation after the finite-field Hilbert 90 step; $p$ is odd. The quotient character on $G_L$ is still $\varepsilon$. Hence $T$ is $G_F$-equivariant. Precomposition by the actual CM endomorphism $\iota=\sqrt{-3}$ or $i$, a $p$-unit which is anti-invariant under $c$, gives the corresponding $G_F$-equivariant map to $E^{(L)}[P]$.

The rational Kummer class $\delta_P(R)$ has exact order $p^{a-t}$. There is no rational $p$-torsion on $B$; for these inert CM representations the projective inertia after bounded goodization already has order at least $(p+1)/6$. Restriction from $\mathbf Q$ to $F$ preserves the order, since its composite with corestriction is multiplication by $e$, prime to $p$. Applying either comparison preserves it as well.

We check the local Selmer conditions, including the true poles.

At a finite $q\nmid pD$, all curves in question are potentially good. A local extension of degree prime to $p$ makes them good: their finite geometric inertia has bounded order prime to $p>37$, and the congruence kernel $1+pM_2(\mathbf Z_p)$ has no finite torsion. Over that extension the usual finite local Kummer condition for the prime-to-$q$ kernel is the unramified condition, preserved by $T$. Its descent follows by restriction and corestriction in the local Weil–Châtelet group.

At a true pole $q\mid D$, the original pole theorem gives $q\ge2p-1$, so $q\nmid6p$. Goodize $B$ in degree prime to $p$. On the normalized fixed CM curve the abscissa of $R$ has negative valuation, because its cube, respectively square, is $J$ up to a unit. Thus $R$ belongs to the formal group. Multiplication by $P$ is an automorphism there, since $q\ne p$. The rational local Kummer class is zero by prime-to-$p$ descent. This is a strict zero condition even when the original $E$ has potentially multiplicative reduction.

At $p$, the original pole theorem gives $p\nmid D$. The rotation field is unramified, and the ramification degree supplied by the finite character divides twelve. There is a common goodization of absolute ramification index dividing twelve and of relative degree prime to $p$. Indeed, at $p>3$ a short minimal equation with integral $j$ is goodized by scaling with valuation $v_p(\Delta_{\min})/12$; the inequalities $3v_p(A),2v_p(B')\ge v_p(\Delta_{\min})$ follow from integrality of $j$ and the discriminant identity. The needed unit roots can be obtained in a finite unramified extension of degree prime to $p$. Tame ramification degrees combine by their least common multiple, still dividing twelve.

Since $12<p-1$, Raynaud's generic-fibre full faithfulness extends $T$, its inverse, and the second comparison to the whole finite flat $P$-torsion schemes over this common good base. The usual local Kummer image equals the flat-cohomological image of the finite flat kernel; Lang's theorem and smooth lifting give the assertion for the good models. Restriction and corestriction descend the local condition to $F$. If $R\in P B(\mathbf Q_p)$, its image is strictly zero there. The archimedean local groups cause no issue for odd $p$.

For example, the already normalized local CM coordinates give the sufficient strict conditions

$$
 \begin{array}{c|c}
 \text{mark}&\text{sufficient own-prime condition}\\ \hline
 \text{either mark}&v_p(J-1728)>2a\\
 \text{Mordell mark}&v_p(J)>3a\\
 \text{Gaussian mark}&v_p(J)>4a .
 \end{array}

$$
Near the indicated prime-to-$p$ torsion section the parameter depths are respectively half, a third, and a quarter of these invariant depths. After division by $p^a$ they remain in the formal-logarithm isometry range. In the own-prime unit case one may use the actual local digit tests instead. None of these extra own-prime conditions is needed at a true pole.

Finally, if $e\le2$, inversion acts trivially on $\varepsilon$, so its extension $\eta$ with $\eta(c)=1$ exists over $G_{\mathbf Q}$. The same maps are now $G_{\mathbf Q}$-equivariant isomorphisms to the two curves in (1). The preceding local proof therefore gives the claimed rational Selmer classes, using one fixed comparison at all places.

## 2. Applying the actual basic Heegner trace

Fix either rational curve $C$ in (1), its comparison $T_C$, and its selected Selmer class $\xi$. Only containment in a nonsplit normalizer is needed. Indeed [R2118, §5.1](R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md) gives the original own-prime inertia exponent $p^j b$, where

$
 T_0=p^2-1,\qquad b=1-\delta T_0/12,\qquad
 \delta=v_p(\Delta_{\min}),\quad j=0\text{ or }1.

$
Because $24\mid T_0$, $b$ is odd; moreover $\gcd(b,T_0)\mid12$, so this greatest common divisor is $1$ or $3$. The actual residual image therefore contains a cyclic subgroup of the full Cartan of index at most three. Its order is divisible by eight, and $-I$ is a square in this subgroup.

Quadratic twisting preserves this image and its property. If the twisting character factors through the residual image, it kills $-I$, and multiplication by this character is an involutive automorphism of that image. If it does not factor through the image, both signs occur over its kernel; since $-I$ already belongs to the image, the image again stays the same.

We use [Matar–Nekovář, Theorem 0.3 and §0.11](https://www.numdam.org/item/10.5802/jtnb.1091.pdf#page=3), or the same statements in their [corrected version](https://arxiv.org/pdf/1808.09544). Their cohomological hypothesis holds here directly. The residual image over any quadratic $H$ has index at most two in this actual image, and contains the scalar $-I$, which is a square in that image. At every finite higher torsion level, an element lifting this scalar has order twice a power of $p$. Raising it to an odd $p$-power gives an involution $A$ reducing to $-I$. Since $A-I$ is invertible and $(A-I)(A+I)=0$, this involution is the exact central scalar $-I$. Sah's lemma therefore kills

$$
 H^1\big(H(C[p^{n_1+n_2}])/H,\ C[p^{n_1}]\big)
 \quad(n_1,n_2\ge0).

$$
The residual $G_{\mathbf Q}$-module is irreducible and $C(H)[p]=0$. In fact it is absolutely irreducible over each allowed $H$: here $H\ne L$, so its image still has an element outside the Cartan, while its intersection with the Cartan has index at most six in the full Cartan and has two distinct eigenlines which this element exchanges. This also checks the absolute-irreducibility issue in the [2021 correction](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1172.pdf#page=2). No full $\mathrm{GL}_2$ image or good reduction at $p$ is substituted into the theorem.

If $y_H$ is torsion, it has order prime to $p$, and (2) follows at once. Otherwise the theorem gives

$$
 C(H)\otimes\mathbf Z_p=\mathbf Z_p y_0,\qquad
 y_H\otimes1=p^m y_0,\qquad
 p^m\Sha(C/H)[p^\infty]=0,

$$
where $m$ is the $p$-valuation of the Heegner index. The restriction of $\xi$ to $H$ still has order $p^{a-t}$, since $[H:\mathbf Q]=2$.

At each strict place $w$, let $\lambda_w$ be the base-$p$ logarithm of the order of $y_0$ in $C(H_w)/P C(H_w)$. The simultaneous localization kernel in the cyclic group $C(H)/P C(H)$, of order $p^a$, has order $p^{a-\lambda}$, where $\lambda=\max_w\lambda_w$; take $\lambda=0$ for an empty set. Sha annihilation puts $p^m\operatorname{res}_H\xi$ in this kernel. Its order is $p^{\max(0,a-t-m)}$. Hence $\lambda\le m+t$, which is exactly (2) at every strict place.

If $C(\mathbf Q)$ has rank zero, its finite Selmer group injects into its Sha part because it has no rational $p$-torsion. Restriction preserves the exact order in Sha, again by restriction and corestriction. Sha annihilation then gives $m\ge a-t$, proving (3). The rank-zero premise follows, for example, when the nontorsion Heegner trace is anti-invariant and $C(H)$ has the rank one just established.

The assertion at a potentially multiplicative prime can be vacuous if the local $p$-quotient is zero. At a nonsplit multiplicative prime $q\equiv-1\bmod p$, the norm-one torus of order $q+1$ can instead detect a nonzero $p$-digit, while the component group has order at most two. No nonzero digit is asserted without point data.

## 3. One global scalar and the exact local orders

Keep the same $G_{\mathbf Q}$-equivariant comparison $T_C:B[P]\simeq C[P]$. If $y_H$ is nontorsion, there is one unit $u\in(\mathbf Z/P)^\times$ such that

$$
       p^m(T_C)_*\delta_P(R)=u\,p^t\delta_P(y_H)
                         \quad\text{in }H^1(H,C[P]).                  \tag{4}

$$
Indeed, Sha annihilation puts the left side in the cyclic Mordell–Weil image. Its exact order is $p^{\max(0,a-t-m)}$. The element on the right before multiplication by $u$ belongs to the same cyclic subgroup and has exactly that order. Equal-order elements of a cyclic $p$-group are unit multiples, including the case where both vanish.

For a point $Q$ in a finite local group modulo $P$, write $o_w(Q)$ for the base-$p$ logarithm of its order. Localization of (4) gives at every finite $w$

$$
              \max(0,o_w(R)-m)=\max(0,o_w(y_H)-t).                    \tag{5}

$$
Thus, at the first level with $t=m=0$, the original mark and the actual Heegner trace have the same local divisibility at every place, and their transported classes have the **same** unit ratio at all places. A single disagreement excludes the candidate. This applies even if $D=1$ and $J(J-1728)$ is an own-prime unit.

At good places away from $p$, the orders in (5) are read in the finite residue groups, whose formal subgroups are uniquely $P$-divisible. At $p$, these are the actual local groups. A quadratic extension of $\mathbf Q_p$ preserves the local order of the rational mark by prime-to-$p$ restriction and corestriction. The tests of (5) require no construction of $T_C$. If full local Kummer homomorphisms are available, (4) also requires the same transported line and the same scalar at different places.

Over $H(C[P])=H(B[P])$, the two Kummer cocycles are homomorphisms. Equation (4) gives the same kernel, and hence the same division extension for $p^mR$ and $p^t y_H$. This statement concerns the two original points, with the specified integer factors; no arbitrary unramified class or freely chosen comparison point replaces either one.

The passage to (2)–(5) uses $e\le2$. For $e>2$, §1 still gives the two specified finite Selmer classes over $F$, but this argument supplies no rational basic-Heegner theorem there. Even when $e\le2$, nonzero Selmer groups, positive rank, a globally divisible Heegner trace, or local zeros consistent with (4) can remain. The result is a genuine point-level exclusion test and not an absolute exceptional-prime bound.

## 4. A local determinant test on the two actual Heegner traces

Keep $e\le2$ and use the attained first layer $a=1$. Denote the two curves in (1) by $C,C'$. For independently chosen permitted Heegner fields $H_1,H_2$, let $Y_1\in C(H_1)$ and $Y_2\in C'(H_2)$ be their basic traces. Put $U=LH_1H_2$, and identify $C'_U=C_U$ by either quadratic-twist isomorphism; its sign does not affect the assertion.

Suppose at a finite place $w$ of $U$ that the images of $Y_1,Y_2$ in $C(U_w)/pC(U_w)$ are both nonzero and generate the same $\mathbf F_p$-line. Then

$$
                              R\in pB(\mathbf Q).                     \tag{6}

$$
Thus the verified collinear pair excludes the proposed original prime in every range where this genuine mark is already known primitive. At a common good place away from $p$, the computation takes place in the single finite group $C(\kappa_w)/pC(\kappa_w)$. The criterion also applies in the own-prime unit case and with $D=1$. It imposes no splitting requirement on $w$ and does not initially assume nontorsion or global primitivity of either Heegner point.

To prove it, suppose $R\notin pB(\mathbf Q)$, so $t=0$. A nonzero local Heegner value forces global $p$-indivisibility. It also forces infinite order, since $C(H_1)[p]=C'(H_2)[p]=0$, and prime-to-$p$ torsion is locally $p$-divisible. Thus $m_1=m_2=0$, and (4) applies to both points. The comparison maps over $U$, after the twist identification, are $T$ and $T\circ\iota$, up to rational scalar units. The induced endomorphism

$$
                            J_0=T\iota T^{-1}

$$
of $C[p]$ is $G_U$-equivariant and satisfies $J_0^2=-3$, respectively $J_0^2=-1$. Since $p$ is inert in $L$, this polynomial is irreducible over $\mathbf F_p$. It also annihilates the induced operator on $H^1(U_w,C[p])$. Every nonzero class $v$ and $J_0v$ are therefore linearly independent. Equation (4) and the injective local Kummer map identify the proposed two classes, up to nonzero scalars, with such a pair, a contradiction.

In some local decompositions the two anticyclotomic signs already force independence. The result only uses a pair whose nonzero collinear values have actually been established; it does not assert that such a detecting place always exists.

The order condition is itself a finite local test:

$$
 e\le2\quad\Longleftrightarrow\quad
       \varepsilon^2|_{I_v}=1\text{ at every finite place }v\text{ of }L. \tag{7}

$$
Indeed the reverse implication makes $\varepsilon^2$ an everywhere unramified abelian character of the imaginary quadratic field $L$, whose class number is one. Only places over $p$ or bad primes of $E$ or $B$ can contribute. The character is a Teichmüller lift, so the test is on the residual characters with the fixed orientation from §1. This test does not establish that its answer is always affirmative.

## 5. When nontorsion basic traces are available

If either rational curve in (1) has analytic rank zero or one, its nontorsion basic traces can be chosen over imaginary quadratic fields in which any prescribed finite set $S$, containing its conductor primes and $2,3$, splits.

Apply [Bump–Friedberg–Hoffstein, introduction, Theorem (i),(ii), pp. 543–544](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf#page=2). For analytic rank zero its sign is positive, and (i) supplies a negative fundamental discriminant with simple-zero twist. For analytic rank one its sign is negative, and (ii) supplies a negative fundamental discriminant with nonzero central twist. Both choices make every prime in $S$ split. Consequently $L(C/H,s)=L(C,s)L(C^H,s)$ has a simple zero at one. The [Gross–Zagier height formula, Chapter I, Theorem (6.3), or Chapter V, Theorem (2.1)](https://wstein.org/papers/bib/Gross-Zagier_Heegner_points_and_derivatives_of_Lseries.pdf#page=7) makes the actual basic trace nontorsion.

Splitting at $2,3$ excludes the two discriminants $-3,-4$. One can avoid any previously selected finite set of quadratic fields by adding, for each one, a prime inert in it to $S$. Thus separate choices for the two curves are available whenever their respective analytic-rank hypothesis holds. This establishes nontorsion, not $p$-indivisibility, a nonzero residue, or the collinearity in §4. Those latter conditions remain point-level tests.

## 6. Localizing the nonquadratic comparison character on the actual curve

Write $e=\operatorname{ord}(\varepsilon)$ as above. The following table computes the order of $\varepsilon^2(I_v)$ at $v\mid q$ of $L$, for $q\ge5,\ q\ne p$. Use a minimal equation at $q$, put $A=v_q(c_4)$ and let $\delta\in[0,11]$ represent $v_q(\Delta)\bmod12$. Changing the original rational equation shifts $v_q(\Delta)$ by a multiple of twelve and $A$ by a multiple of four. Set $b_2=2/\gcd(2,\delta-A)$. In the first row $d=-v_q J>0$.

| Original reduction | $L=\mathbf Q(\sqrt{-3})$ | $L=\mathbf Q(i)$ |
|---|---:|---:|
| Pole | $3/\gcd(3,d)$ | $2/\gcd(2,d)$ |
| Potentially good, $\delta=0,6$ | $1$ | $b_2$ |
| Potentially good, $\delta=3,9$ | $2$ | $2$ |
| Potentially good, $\delta=2,4,8,10$ | $1$ or $3$, as specified below | $3b_2$ |

These are all potentially good possibilities in this residue characteristic. In particular at a pole of depth prime to three in the Eisenstein case, or of odd depth in the Gaussian case, the order-$\le2$ rational Heegner comparison is unavailable. A potentially good place of discriminant valuation $3,9\bmod12$ has the same consequence for both types. The table in the Gaussian column involves only rational valuations and does not require a choice between cubic inertia characters.

Here is the proof. The field $L$ is unramified at $q$. At a potential multiplicative place the unipotent part of Tate inertia in $E[P]$ is trivial: the actual group is contained in the indicated normalizer and the Tate transvection is killed by the attained depth $P\mid d$. The remaining inertia is a scalar quadratic character. The good reference CM curve and its sextic or quartic twist show that the squared oriented character on $B$ has inertial order $3/\gcd(3,v_q\Delta)$ or $2/\gcd(2,v_q\Delta-v_qc_4)$, respectively. This holds because the twisting root is a sixth or fourth root of the coefficient, all units acquire such roots unramified, and both CM unit groups act faithfully on $p$-torsion. Since $v_q\Delta=3A+d$, these orders give the first row.

If the original reduction is potentially good, tame goodization has exact inertia order $n=12/\gcd(12,\delta)$. Indeed good reduction forces integral valuation of the discriminant scaling, and scaling the short equation after adjoining $q^{v_q\Delta/12}$ suffices: $3v_qc_4,2v_qc_6\ge v_q\Delta$. The faithful action on the good geometric special fiber has order dividing four or six, so the displayed list is exhaustive. Equivalently recover the same order on $E[P]$ by Néron–Ogg–Shafarevich and torsion-freeness of the kernel of reduction modulo $p$ on the $p$-adic Tate module. The two inertia eigencharacters are inverse, the determinant is unramified, and the squared oriented character has order $n/\gcd(2,n)$.

For $\delta=3,9$, the order-four inertia on the special fiber forces its invariant to be $1728$ in residue characteristic $q$; in particular $v_qJ=0$, hence $3A=v_q\Delta$. The two CM squared characters are both trivial, and the original squared character has order two. For $\delta=2,4,8,10$ the latter has order three. Its comparison with a Gaussian character of order at most two has exact order $3b_2$. In the Eisenstein case both squared characters have order three; their ratio is trivial when they agree on a tame generator and has order three otherwise. This is a residual test on two genuine characters in the single oriented Cartan of §1. One cannot choose new orientations independently at the different primes. For $\delta=0,6$, the original squared character is already trivial, completing the table.

At an own unit $p\nmid J(J-1728)$, interpret the condition as $v_pJ=v_p(J-1728)=0$. Then $v_p\Delta=6h,\ v_pc_4=2h,\ v_pc_6=3h$; both rational CM models have good reduction after rational integral rescaling. The original $E$ is at most a quadratic twist of a good supersingular curve. Modulo $p$ the good supersingular inertia characters are the two conjugate fundamental characters $\omega_2,\omega_2^p$; the quadratic goodization adds at most a scalar quadratic twist. The reversed comparison on inertia has order at least $(p+1)/2>12$. The orientation of §1, whose comparison has order at most twelve, therefore gives a character of order at most two on inertia. Its square is unramified at $p$, also at all attained powers since the finite comparison is its Teichmüller lift.

The finite test of §4 is now explicit away from $2,3$ (and from $p$ off the unit branch). In the Gaussian own-unit case one tests the two small places and reads all other answers from the Gaussian column. In the Eisenstein own-unit case the remaining cubic alternatives require only the residual tame generator test just given. An ordinary rational quadratic twist of $E$ does not change the square of the oriented comparison character. On the own-unit branch the reversed comparison cannot produce a quadratic isomorphism either, by the same fundamental-character calculation. This identifies precisely the local obstruction to applying the two rational-twist argument to the original marked $B$. It imposes no exclusion of a proposed original prime merely from $e>2$.