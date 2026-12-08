# The common squared prime-ideal character, and growth of the actual quartic support for an isolated prime

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。来源为 height_recover 冻结不可变 blob `dad4e0157b7af6d65bcc4ce0013cc2f0c0c300eb`（20929 字符）；root 全文复核，global 全文独审，kummer_recover 独审 §§1–2。本结论仅在下述明确假设和量词内有效，不宣告 Serre 统一性完成。


Let $E/\mathbf Q$ be non-CM, let $J=j(E)=A/B$ in lowest terms, $B>0$, and put $X=A-1728B$. Put
$$
 V_4(J)=\prod_{\substack{q\ge5\\v_q(J-1728)>0\ {\rm odd}}}q .
$$
Let $k$ be any attained nonsplit Cartan quotient field. Choose an arbitrary nonempty set of the original primes $p>37$ with this same quotient, and at each take an actual normalizer level $p^{h_p}$. Write $P=\prod p^{h_p}$; it need not be squarefree. We use the following hypothesis.
$$
 \text{At every rational place of potentially good reduction, the finite
 geometric inertia group of }E\text{ has order prime to three.}       \tag{H}
$$
If $E$ has even one actual prime $s>37$ with $s=1\bmod3$, (H) holds. No restriction on the field $K_s$ or on its membership in the chosen set is required. Away from $s$ this follows because the geometric inertia embeds into the determinant-one normalizer at $s$, of order $2(s+1)$. At $s$ the original curve is potentially supersingular and the fibre $j=0$ is ordinary there, so its automorphism group has order dividing four. This is the local argument from [R15, §§5–6](../results/R15-ramification-splitting-and-cube-numerator.md). In particular all the conclusions below apply with a **single** original $p=7\bmod12$ and its whole attained depth. No condition on a class group of a division field, on the number of poles, or on a common two-mark is assumed.

**Theorem.** Under (H), at every split true pole $q$ whose chosen prime $\mathfrak q\mid q$ is principal, choose any generator $\pi$ of $\mathfrak q$. There is a single sign $\varepsilon_q(\pi)$ such that
$$
       \pi^2=\varepsilon_q(\pi)\pmod{P\mathcal O_k}.                  \tag{1}
$$
It is determined by $(A/q)$ and one common quadratic character on the dyadic units, specified in §1. Write $\pi-\bar\pi=y\sqrt{\Delta_k}$ and $t=\pi+\bar\pi$, where $\Delta_k$ is the fundamental discriminant. A positive sign implies $P\mid y$, and a negative sign implies $P\mid t$. Thus
$$
                         q\ge P^2/4 .                               \tag{2}
$$
The conclusion applies in fields of arbitrary class number to principal primes, and the generator does not have to be $1$ modulo eight. At every principal split test prime $u\ge5$ with $4u<P$, the original $E$ is potentially good and the endomorphism algebra of any degree-one good reduction obtained as in §2 is $k$. If $k\ne\mathbf Q(i)$ the curve already has good reduction over $\mathbf Q_u$ after a quadratic twist, with trace $\pm\operatorname{Tr}\pi_u$. In particular its endomorphism conductor divides $|(\pi_u-\bar\pi_u)/\sqrt{\Delta_k}|$.

For the seven fields $k=\mathbf Q(\sqrt{-d})$, $d=7,8,11,19,43,67,163$ ($d=8$ means discriminant $-8$), there is a further unconditional alternative for an input satisfying (H). For every $\delta>0$ one has either

* a single rational maximal-order CM curve $A_0'$ with $E[m]\simeq A_0'[m]$ exactly for $m\mid N$, where $J$ has at least one pole and $N$ is the gcd of its actual pole orders, with all the conclusions of the seven-field theorem; or
* a nontrivial real quadratic field $F$, explicitly the real extension of the common square of the relative CM characters below, and the effective bounds
$$
        |\operatorname{disc}F|\gg_\delta P^{\,2\sqrt{\mathrm e}-\delta},
        \qquad V_4(J)\gg_\delta P^{\,2\sqrt{\mathrm e}-\delta}.        \tag{3}
$$

Here $\mathrm e=\exp(1)$, and the constants are uniform over the seven choices. The first alternative is exactly the case in which the common square character is trivial. The second includes arbitrary integral and nonintegral $J$. For an integral $J$, or for a nonintegral $J$ whose pole gcd has any prime factor which is not inert in $k$, only the second alternative is possible. In the integral case of a single actual $p=7\bmod12$, $J=C^3$ by R15 and (3) bounds directly the prime-to-six squarefree kernel of $|C^3-1728|$. There is no assumption of strict index-three coefficient inertia; in fact the $7\bmod12$ row has full coefficient inertia in the nonsplit Cartan.

Suppose also that there is an actual $s=1\bmod4$. Let $k'$ be its quotient, which by [R20](../results/R20-exact-quotient-field-and-small-unit-tests.md) is independent of which such prime is used. At an arbitrary nonempty collection of these primes take the product $S$ of their attained powers. If $k'\ne k$, then
$$
             |\operatorname{disc}k'|
                \gg_\delta \min(P,S)^{\,4\sqrt{\mathrm e}-\delta}.
                                                                         \tag{4}
$$
Here (H) is still required. It is automatic if any selected prime for $k$ is $7\bmod12$. The other prime may be $5\bmod12$, its quadratic field may have arbitrary class number, and the supports of the original numerator and denominator are unrestricted.

## 1. Principal reciprocity with the own-pole term and the actual coefficient places

Let $\lambda_m:G_k\to(\mathcal O_k/m)^\times$, $m=p^{h_p}$, be the actual rank-one Cartan character, in its Lubin–Tate orientation. Equivalently choose the appropriate embedding of $k$ into the unramified quadratic coefficient field at each $p$. Denote by $\chi_X$ the quadratic character of the rational square class $X$; restrict it to $G_k$. Consider
$$
                           \Gamma_m=\lambda_m^2\chi_X.
$$
At an odd place $v\nmid p$ of potentially good reduction the actual geometric inertia on $G_k$ is cyclic. It acts in the nonsplit mod-$p$ Cartan and faithfully on the good fibre. By (H) its orders are one, two, or four; the action on the full $m$ retains these orders. For an element of order four the square is $[-1]$ and its action on $E[2]$ is a transposition: if it were $1\bmod2$ its square on $T_2E$ would be $1\bmod4$, a contradiction. The scalar signs act trivially on $E[2]$. Thus the restriction of $\lambda_m^2$ is the sign of the original two-division character $\chi_{J-1728}$. This includes all odd residue characteristics different from $p$, with no tame assumption at three. Since $B$ is a unit here, $\chi_X=\chi_{J-1728}\chi_B$ agrees on inertia. At a true pole the attained normalizer kills the Tate unipotent at the entire $m$; a first nonzero upper entry divided by its exact power of $p$ would give a nonzero nilpotent in the reduced nonsplit Cartan algebra. Alternatively apply the [integral Tate criterion](../results/R35-prime-power-tate-criterion.md). The remaining quadratic splitting sign squares to one, and $X$ is a unit at the odd pole. Hence $\Gamma_m$ is unramified at every odd place away from $p$.

At the coefficient prime use the full inertia formula from [the full-depth principal-ideal theorem](../results/R2118-full-depth-inertia-and-principal-ideals.md). If $\delta_p=v_p(\Delta_{\min})$, its ratio to the matched Lubin–Tate character on inertia is the Teichmüller lift of $\omega_2^{-\delta_p(p^2-1)/12}$, or the simultaneously conjugate choice. The geometric inertia is tame of order $12/(12,\delta_p)$. Under (H) this divides four and $3\mid\delta_p$. The square of the ratio is the quadratic inertia character of $\chi_X$, since $p\nmid B$, $v_p(X)\equiv\delta_p\bmod2$ and, with $T_p=p^2-1$,
$$
          -2\delta_p T_p/12+\delta_p T_p/2=(\delta_p/3)T_p .
$$
Therefore $\Gamma_m$ on the local units at $p$ is precisely the squared Lubin–Tate character at full level, including principal units. With arithmetic reciprocity this is $z\mapsto z^{-2}\bmod m$. The alternative embedding conjugates both factors; rational signs are unchanged.

At $v\mid2$ the original has no pole, as any pole is at least $2p-1$. On $G_{k_v}$ the true finite inertia is cyclic and has order at most four under (H). The sign $\lambda_m^2$ on an inertia element is negative precisely when that element acts on the good fibre with order four. This description is independent of $p$, of $h_p$, and of the choice between inverse geometric eigenvalues. The remaining factor $\chi_X$ is already fixed. Thus on the product of dyadic unit groups there is **one** character
$$
 \epsilon_2(z)=\prod_{v\mid2}\Gamma_m(\operatorname{art}_v z_v)
                  \ \in\{\pm1\}
$$
for all the selected levels. We retain it even when nontrivial. It factors through the residues modulo $8\mathcal O_k$ since $1+8\mathcal O_{k_v}$ consists of squares by Hensel's lemma. In particular, for any $\pi$ of a principal odd prime away from $P$, its dyadic value is a sign that can be calculated from the actual geometric action at two. Quadratic local reciprocity is independent of arithmetic versus geometric Frobenius convention on a sign.

Global reciprocity for the principal idèle $\pi$ now gives
$$
             \Gamma_m(\mathfrak q)=\pi^2\epsilon_2(\pi)
                                    \pmod{m\mathcal O_k},              \tag{5}
$$
where $\mathfrak q=(\pi)$ is the chosen degree-one prime away from $2P$. The unit contributions outside $2,p$ are trivial, the unique coefficient place is inert, and the complex place contributes nothing. Formula (5) is valid for potentially additive reduction as well, since it is the corrected character that is unramified at $\mathfrak q$. At a split true pole, the *whole decomposition group* on $E[m]$ consists of scalar signs. Indeed it is in the Cartan, its primitive Tate line has characters differing by the cyclotomic character, and a Cartan element having a primitive rational eigenline is scalar (identify its generator with a unit of the nonsplit unramified quadratic ring). This forces the cyclotomic character to be one there, so both diagonal characters equal the Tate splitting sign; it also proves $q=1\bmod m$. Thus evaluation of the nonunit at this very pole gives $\Gamma_m(\mathfrak q)=(X/q)=(A/q)$. Formula (1) follows for the entire $P$ by Chinese remaindering:
$$
                   \varepsilon_q(\pi)=(A/q)\epsilon_2(\pi).
$$
If the conjugate embedding has been chosen, conjugate (5); the conclusion (1) has the same rational right side. In particular $\pi\bar\pi=q\equiv1\bmod P$ and (1) imply $\pi\equiv\varepsilon_q(\pi)\bar\pi\bmod P$. Since each $p\mid P$ is inert and unramified, $\sqrt{\Delta_k}$ is a unit in its coefficient ring. Therefore either $P\mid y$ or $P\mid t$. Both integers are nonzero: a rational $\pi$ cannot have prime norm, and a trace-zero element of prime norm generates the ramified quadratic field $\mathbf Q(\sqrt{-q})$, contrary to splitting. The identity $4q=t^2+|\Delta_k|y^2$ proves (2), with the stronger $4q\ge|\Delta_k|P^2$ in the positive row.

The previous [signed sixth-power pole calculation](../notes/2026-12-08-the-signed-sixth-power-at-two-poles-for-every-original-cartan-field.md) proved the sixth-power principal condition on the radical of the selected levels for generators congruent to one at two, retaining the numerator sign. It did not assume (H). Here (H) permits the square itself, with one common dyadic character at all full depths and the consequent quadratic size bound even in the negative row. No residue-density assertion is needed.

## 2. The same prime-ideal formula at every sufficiently small principal split prime

Let $u\ge5$ be split in $k$ with a degree-one principal ideal $(\pi_u)$, and assume $4u<P$. No selected coefficient prime can be $u$, since all are inert in $k$. It cannot be a true pole, since then $u\equiv1\bmod P$. Fix an arithmetic Frobenius lift $g$ at $u$. It can be evaluated on a good model over a totally ramified finite extension with unchanged residue field. More explicitly, quotient the local Galois group by the kernel of its prime-to-$u$ inertia action on a potentially good Tate module. The resulting extension of $\widehat{\mathbf Z}$ has finite inertia kernel. The closure of the subgroup generated by the prescribed lift is a section of $\widehat{\mathbf Z}$: the map from $\widehat{\mathbf Z}$ sending $1$ to that lift has a left inverse given by residue degree. Its preimage is an open subgroup with trivial remaining geometric inertia, hence a local good-reduction field by Néron–Ogg–Shafarevich, totally ramified with residue field $\mathbf F_u$. The integer trace $a$ of its good reduction satisfies $|a|\le2\sqrt u$ and reads this same $g$ in every chosen coefficient. Write $t=\pi_u+\bar\pi_u$, $\pi_u-\bar\pi_u=y\sqrt{\Delta_k}$ as before. From (5), the two squared eigenvalues reduce at **each** full prime power to
$$
       e\,\pi_u^2,\ e\,\bar\pi_u^2,\qquad
       e=\epsilon_2(\pi_u)\chi_X(g)\in\{\pm1\}.
$$
This is one sign for the specified lift, even when $\chi_X$ ramifies there. The determinant $u$ gives
$$
         a^2\equiv
            \begin{cases}
              t^2,& e=1,\\
              |\Delta_k|\,y^2,& e=-1
            \end{cases}\pmod P.                                     \tag{6}
$$
Both sides belong to $[0,4u]$, so (6) is equality in $\mathbf Z$. When $k\ne\mathbf Q(i)$, $|\Delta_k|$ is not a square and $y\ne0$, so only $a=\pm t$ is possible. If the geometric inertia at $u$ had an element of order four, it would have $\chi_X=-1$ there by §1; multiplying any $g$ by it would reverse the sign, again admitting a good lift and contradicting (6). Thus actual inertia consists of signs, removed by a local quadratic twist (at the odd prime a quadratic inertia character extends to the decomposition group). In the Gaussian case the negative row instead gives $a=\pm2y$ and the Frobenius is $\pm i\pi_u$ or its conjugate. In each case the Frobenius generates $k$, and the reduction is ordinary: in the positive case $t$ is nonzero of size at most $2\sqrt u<u$ for $u\ge5$; in the Gaussian negative case the same holds for $2y$. For $k\ne\mathbf Q(i)$, the index of $\mathbf Z[\pi_u]$ in $\mathcal O_k$ is $|y|$ by its discriminant, so the endomorphism conductor divides $|y|$. In particular when $|y|=1$ the reduction has maximal order. No claim of an integral full torsion comparison between $E$ and a global CM curve was used for this conclusion.

## 3. An effective alternative in seven fields, including a single $7\bmod12$ prime

In this section $k$ is among the seven stated fields, with units $\{\pm1\}$ and class number one. For the fixed rational maximal-order reference $A_0$, use its matched rank-one character $\psi_m$ and put $\nu_m=\lambda_m/\psi_m$. Its order divides $\gcd(12,p+1)$ at all attained levels by the full-depth theorem. Under (H) actually $\nu_m^4=1$ everywhere: it is unramified on raising to the fourth power at all potentially good places away from $p$, since the geometric group on $G_k$ has order dividing four and the reference contributes only signs. At a potentially multiplicative place the squared splitting sign already disappears. At $p$ use the exact finite correction of §1, of order dividing four, with the reference good. Thus $\nu_m^4$ is everywhere unramified on $k$ and class number one makes it trivial. Further, $\nu_m^2$ is one and the same quadratic character $\theta$ on $G_k$ for every chosen $p$ and level: on finite inertia it detects geometric order four, including the coefficient place using its tame group of order $12/(12,\delta_p)$; prime-to-coefficient inertia of $A_0$ acts through signs. The quotient of any two is unramified globally, so trivial. This is a comparison of actual characters at different coefficients, not of arbitrary primitive fourth roots.

If $\theta=1$ then each chosen $\nu_m$ takes values in signs. The [local criterion and seven-field exact theorem](../results/R2119-a-local-criterion-for-exact-unmarked-cm-torsion-and-complementary-original-primes.md) give the first alternative from even one of these primes. If $\theta\ne1$, it is invariant under conjugation and extends to a rational quadratic character by declaring its value at complex conjugation to be one; write $F$ for this real quadratic field. In particular $F\ne k$. At any odd $q\ge5$ unramified in $k$, $\theta$ is unramified unless the geometric inertia has order four, equivalently $q\mid V_4(J)$ by the tame minimal model computation. This includes any coefficient prime by its correction above. Since inertia on an unramified base extension is the original inertia, the same holds for the rational extension $F$. Rational quadratic fundamental discriminants have dyadic part at most eight. It follows that
$$
             |\operatorname{disc}F|\le 24|\Delta_k|\,V_4(J).           \tag{7}
$$

Take any rational prime $q\ge5$ prime to both discriminants with $\chi_k(q)=1$ and $\chi_F(q)=-1$. It satisfies $P\le4q$. Indeed assume $4q<P$. A generator $\pi_q$ exists by class number one, $q$ is different from the chosen coefficient primes, and $q$ cannot be a true pole by the split pole condition. Since $F$ is unramified, the geometric inertia over $\mathbf Q_q=k_{\mathfrak q}$ cannot contain order four; (H) therefore allows a local quadratic twist with good reduction. At each $m$ its squared Frobenius eigenvalues are $-\pi_q^2,-\bar\pi_q^2$, since $\theta(\mathfrak q)=-1$ and a local twisting sign squares away. Here the reference has good ordinary reduction and Frobenius $\pm\pi_q$ or its conjugate. Equation (6) gives the impossible integral equality $a^2=|\Delta_k|y^2$. This proves $P\le4q$ with no exceptions from positive contacts or true poles.

Use [R224, Theorem 224.1](../results/R224-smooth-ideal-detection-and-integral-j-conductor-growth.md) on this specified pair of quadratic fields, excluding $2,3$ and the finitely many bad reference primes. With $\alpha=1/(2\sqrt{\mathrm e})$, it gives such a $q\ll_{k,\eta}|\operatorname{disc}F|^{\alpha+\eta}$ for every $\eta>0$, effectively. Its excluded-integer hypothesis is met by taking a fixed integer depending only on $k$, bounded by $|\operatorname{disc}F|^{A_k}$ for a fixed $A_k$. Thus $P\ll_{k,\eta}|\operatorname{disc}F|^{\alpha+\eta}$. Invert, decrease $\eta$, and take the finite maximum over the seven fields. This and (7) prove (3). The earlier [R233, §§3–5](../results/R233-quadratic-difference-character-and-common-conductor-growth.md) estimates a quadratic angular character in its strict coefficient-inertia branch; its seven-field exponent there is $\sqrt{\mathrm e}$ using a single first layer and the general twelfth-root trace. Here the no-three-part hypothesis holds throughout the new $7\bmod12$ application, including its full coefficient inertia, and gives a two-dimensional squared trace over every chosen layer. R224's earlier $2\sqrt{\mathrm e}$ support application was for the Eisenstein field, integral $J$, and the specified cubic conductors. Neither restriction enters (3).

## 4. A second actual field and the same test prime

Under the hypothesis in (4), the local criterion's comparison with the other original field gives $\theta=\nu_m^6=\chi_{k'}|_{G_k}$: the first equality uses $\nu_m^4=1$, the second detects precisely the order-four geometric elements by the determinant-one normalizer at the prime $1\bmod4$ and checks both coefficients by their actual local formula. As $k'\ne k$, this character is nontrivial, and its unique real rational extension cuts out $F=kk'$ in the quadratic-squareclass sense (the real quadratic subfield of the compositum). In particular $|\operatorname{disc}F|\le |\Delta_k|\,|\operatorname{disc}k'|$. Use a prime $q\ge5$ from R224 as above. It splits in $k$ and is inert in $k'$.

If $q$ is a true pole, $\theta(\mathfrak q)=-1$, and the entire $E[m]$ at that split pole is scalar sign. Consequently $\pi_q^2\equiv-1\bmod m$ for all selected $m$, so $P\mid t$ and $q\ge P^2/4$. If $q$ is not a pole, $\theta$ being unramified makes a local good quadratic twist possible as in §3. Let its integer trace be $a$. For every chosen $s^{h_s}\mid S$ with $s\ne q$, a Frobenius lift is in the exterior normalizer coset since $q$ is inert in $k'$, and has trace zero modulo $s^{h_s}$. The local twisting sign preserves zero. If $q=s$ is itself selected, its potentially good fibre is supersingular and the good twist has $a=0$ as an integer (the degree-one supersingular trace in characteristic $q>37$ is zero). Thus $S\mid a$ in all cases. If $a\ne0$, $4q\ge S^2$ by Hasse. If $a=0$, read the *linear* character at every $m\mid P$. Its eigenvalues are $\nu_m(g)\pi_q$ and $\nu_m(g)^{-1}\bar\pi_q$, up to a common sign and simultaneous conjugation. Since $\nu_m(g)^2=-1$, vanishing of their sum implies $\pi_q-\bar\pi_q=0\bmod m$ and therefore $P\mid y$. This reads the whole exponent and not just $P\mid y^2$. Now $4q=t^2+|\Delta_k|y^2\ge|\Delta_k|P^2$. In either case, also allowing the pole case, $4q\ge\min(P,S)^2$. The same R224 bound inverted gives (4) uniformly over the seven choices of $k$. In particular (4) really concerns the source's other varying quadratic quotient, rather than a preselected character on an unrelated curve.

The radical $V_4(J)$ and the discriminant in the second-field case remain unrestricted for general $E$. The effective alternative and the principal split-prime constraints do not bound all original exceptional primes absolutely.

## 5. Primary inputs and audit boundary

The analytic detection result used here is the already registered R224, Theorem 224.1, not a new least-prime theorem. The root reread all of R224 and R233 and checked the two primary analytic inputs: [Pollack, Proposition 2.1](https://arxiv.org/html/1508.05035v2) gives the Norton–Burgess estimate, with its extra factor equal to one for quadratic characters; [Garcia–Lee, Theorem 1, (B1) and (B2)](https://arxiv.org/pdf/2007.10313) gives the unconditional effective fixed-field prime-ideal reciprocal sum with error at most $2\Upsilon_k/\log x$. The latter is expressly unconditional; no GRH or effective Siegel lower bound is inserted. In R224 the imaginary field is fixed, the varying two quadratic Dirichlet factors are nonprincipal, and the excluded integer is polynomially bounded in the varying discriminant. These are the exact hypotheses used in §§3–4 above.

The local audit checks the whole actual level at the coefficient prime, the common dyadic character, the self-pole principal-idele contribution, and the linear zero-trace divisibility in §4. In particular an equality only modulo the radical is not substituted for equality modulo $P$, and $P\mid y^2$ is not substituted for $P\mid y$. The source's absence of a three-part in geometric inertia is retained throughout; no division-field class-number assumption is added, and no assertion for an unrestricted quartic support is inferred.
