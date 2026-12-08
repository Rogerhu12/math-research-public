# The radical of the original pole unit in the full division field and the ordinary class detected by its own local units

Let $E/\mathbf Q$ be a non-CM original curve with an attained nonsplit-normalizer prime $p_0>37$, and put $T=\mathbf Q(E_{\rm tors})$. The field $T$ contains every root of unity by the Weil pairing and every quadratic field by the cyclotomic determinant. First we prove the following assertion without any reduction or pole hypotheses on the element $u$. For every quadratic field $F$, every $u\in F^\times$ of norm one, and every integer $n$ supported on primes $>37$,

$$
           u\in T^{\times n}\quad\Longleftrightarrow\quad u\in F^{\times n}.       \tag{1}

$$
A root in $F$ in (1) automatically has norm one since $n$ is odd.

Here is the application to an isolated original coefficient or any joint product of actual coefficients. Write $J=j(E)$ and let $P$ be a product of the chosen attained original powers $p^{h_p}$, with all $p>37$. Use the simultaneous original pole theorem at this same $P$. Assume

$$
     0<J<1728,\qquad H=\operatorname{den}J>1,\qquad v_2J\ge4,\quad v_3J\ge3 .

$$
Take $F=\mathbf Q(\sqrt{J(J-1728)})$ and one root $u$ of $u+u^{-1}=2-J/432$. The two roots are inverse and have norm one. The [ordinary signed pole class theorem](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md) supplies $(u)=\mathfrak b^P$ at **all** finite primes, the true class order $b=\operatorname{ord}_{C(F)}[\mathfrak b]\mid P$, and the exact largest divisor $m=P/b$ of $P$ for which $u$ has an $m$-th root in $F$. More explicitly the cyclic ideal obstruction to an $n$-th root for $n\mid P$ is $\mathfrak b^{P/n}$; if principal, the remaining unit can be absorbed since the imaginary quadratic field has at most six roots of unity. At a true pole $q\mid H$, the field $F$ splits, $q\nmid6P$, $P\mid q^2-1$, and at the distinguished negative-valuation place $u$ has class $[432]^{-1}$ in $\mathbf Q_q^\times/\mathbf Q_q^{\times P}$. These assertions include the actual Tate unit, and depend on the full original comparison at each power. The two small-place assumptions above are needed to avoid any additional valuation at 2 or 3.

For a place $v$ of $F$ over $p\mid P$, take the discrete valuation with $v_v(p)=e_v$ and residue degree $f_v$. Then $p$ is not a pole and $u$ is a unit. Put

$$
 t_p=\left\lfloor\frac{v_v(u^{p^{f_v}-1}-1)-1}{e_v}\right\rfloor,\qquad
       R=\prod_{p\mid P}p^{\min(h_p,t_p)} .
\tag{2}

$$
These integers do not depend on choosing either place above a split $p$. The following conclusions hold.

* The extension $T(u^{1/P})/T$ is cyclic of degree exactly $b$. At a place over the original $p\mid P$, its local degree is exactly $p^{h_p-\min(h_p,t_p)}$. At every other finite place its local degree is one. Consequently its largest subextension split at every finite place has degree $R/m$ and is $T(u^{1/R})$. In an algebraic base such as $T$, "split at the place" means membership of the chosen radical in the algebraic local division field there, whose residue field is already algebraically closed. The proof below works directly with algebraic unions over $\mathbf Q_p$.
* For every finite field $F(\mu_P)\subseteq L\subset T$ there is a surjection

$$
 C(L)\ \longrightarrow\ C(F)_{>37}\times \mathbf Z/(R/m).
\tag{3}

$$
The first coordinate is the ordinary ideal norm and primary projection. The second is the Artin map for the explicit ordinary everywhere unramified cyclic extension $L(u^{1/R})/L$. More generally the subextension from this radical can already be taken over $K=F(\mu_R)$. No restriction on $[L:F]$ or coprimality with $b$ is made.
* Let $K^+$ be the maximal real subfield of $K=F(\mu_R)$, allowing $R=1$. The maximal real subfield of $K(u^{1/R})$ is a cyclic **ordinary** unramified extension of $K^+$ of degree $R/m$. Each true $q\mid H$ has a prime in this same real field $K^+$ whose Frobenius on this cyclic quotient has order

$$
       d_{q,R}=\operatorname{ord}_{\mathbf F_q^\times/(\mathbf F_q^\times)^R}[432].
\tag{4}

$$
One can choose the primes and compute the values, not only the orders, by (9) below. In particular if a true $q$ witnesses $432$ non-$p$th-power and the original $u$ is locally $p$th-power at its own $p$, then $p$ divides the ordinary class number of the real field $F(\mu_p)^+$; an indicated prime over this same $q$ has an ideal class of order divisible by $p$. This conclusion at level $p$ needs only $p\mid P$, with no restrictions on other coefficients. Its contrapositive forces an explicit failure of the own-$p$ congruence if the relevant real class quotient is absent.

## 1. A restriction on one-dimensional normal sections

Fix a prime $r>37$. If a finite Galois $D/\mathbf Q$ in $T$ has an intermediate normal base $K_0/\mathbf Q$ and $D/K_0$ is cyclic of degree $r$, rational conjugation on $\operatorname{Gal}(D/K_0)$ gives a character $\alpha:G_{\mathbf Q}\to\mathbf F_r^\times$. We claim that $\alpha$ has order at most two. This claim permits ramification at arbitrary primes in $D/K_0$.

For completeness select finitely many original prime-power torsion coordinates at which $D$ and $K_0$ are defined. Let $U_i$ be the kernel on the first $i$ such coordinates, starting with $U_0=G_\mathbf Q$. Write $\theta:G_{K_0}\twoheadrightarrow\mathbf F_r$ for the additive character defining $D$. Take a step $i$ at which $\theta$ changes from nonzero on $U_{i-1}\cap G_{K_0}$ to zero on $U_i\cap G_{K_0}$. If the new coordinate is $\ell^a$, then

$$
 B=\rho_{\ell^a}(U_{i-1}\cap G_{K_0})\ \longrightarrow\ \mathbf F_r(\alpha)
\tag{5}

$$
is an onto additive homomorphism, equivariant for conjugation by $G_\mathbf Q$. The kernel on this source of the newly selected coordinate is exactly $U_i\cap G_{K_0}$. Both source groups defining $B$ are normal in $G_\mathbf Q$, so $B$ is normal in the original coordinate image. This does not replace a joint Galois image by a direct product.

We recall the local constituents also proved in [the full division and ordinary class tower theorem](../results/R2119-ordinary-class-towers-of-quadratic-fields-in-the-full-original-division-field.md). All prime divisors of $|\mathrm{GL}_2(\mathbf Z/\ell^a)|$ are $\le37$ for $\ell\le37$. Large original residual images are full or nonsplit normalizer, with a nonsplit rotation of projective order $>2$ in the latter. If $\ell\ne r$, the congruence kernel is pro-$\ell$ and (5) factors through a residual normal subgroup $\bar B$. In a full residual image such a normal subgroup is central or contains the perfect $\mathrm{SL}_2$, by simplicity of $\mathrm{PSL}_2$ and the scalar centralizer of $\mathrm{SL}_2$. The additive quotients in both cases have trivial conjugation action: in the second case they factor through determinant. In the nonsplit case $\bar B\cap C$ in the cyclic Cartan $C$ has index at most two in $\bar B$. As $r$ is odd an onto additive map is already onto on this subgroup. Rational conjugation there has order at most two, acting by identity or the $\ell$-power field involution. Therefore $\alpha^2=1$. Unlike the ordinary class tower assertion this step uses no unramified condition.

For $\ell=r$, the same full-image residual argument applies, and a nonsplit residual image has order prime to $r$. If (5) does not factor through its residual group, select the largest $j\ge1$ where it is nonzero on $B_j=B\cap(1+r^j M_2)$. The leading matrices of $B_j/B_{j+1}$ form a stable subspace of $M_2(\mathbf F_r)$, with a nonzero linear quotient of character $\alpha$. Under full $\mathrm{GL}_2$ this module is the direct sum of the scalar line and the irreducible $\mathfrak{sl}_2$; the standard diagonal and unipotent matrices check irreducibility by separating and then joining the three elementary traceless directions. Under a nonsplit normalizer it is the sum of a scalar line, a multiplication-by-trace-zero line with the quadratic Cartan sign, and $W=\{x\mapsto b\bar x:b\in\mathbf F_{r^2}\}$. A rotation of projective order $>2$ multiplies $b$ by a norm-one element outside $\mathbf F_r$ and acts irreducibly on $W$. These decompositions are semisimple, including the displayed direct sum of simple modules in the full case. A line quotient of a stable subspace can only have the trivial or quadratic action. This proves the claim.

Suppose the norm-one $u\in F$ does not have an $r$-th root in $F$. It does not acquire one in $K_0=F(\mu_r)$ either: $[K_0:F]\mid r-1$, so taking norms and using Bézout proves this implication. Thus $D=K_0(u^{1/r})/K_0$ is cyclic of order $r$. It is normal over $\mathbf Q$, because $u$ is sent to itself or its inverse. With a chosen $r$-th root $x$, the identity $\sigma(x)=\zeta x^{\chi_F(\sigma)}$ and conjugation on $\mu_r$ give the action

$$
                 \alpha=\chi_{\mathrm{cyc},r}\chi_F .
\tag{6}

$$
For example if $\tau(x)=\xi x$, then $\sigma\tau\sigma^{-1}$ acts on $x$ by the multiplier $\sigma(\xi)^{\chi_F(\sigma)}$. Since $\alpha^2=\chi_{\mathrm{cyc},r}^2$ has order $(r-1)/2$, (5) excludes $D\subset T$. This proves (1) at a prime. If an $r^h$-th root exists in $T$, one first obtains an $r$-th root $v$ in $F$; it has norm one. Multiplying the chosen root in $T$ by a suitable $r^h$-th root of unity makes its $r^{h-1}$-th power equal $v$. Induction proves all prime powers. Combining coprime roots by Bézout proves (1). For $n\mid P$, the order of the class of $u$ modulo $T^{\times n}$ equals $n/\gcd(n,m)$. Equivalently the Galois group in Kummer theory over $T$ is cyclic of this order: if a degree-$s$ subgroup of $\mu_n$ acts on a fixed root, its $s$-th power lies in the base, giving an $(n/s)$-th root, and conversely such a root gives degree at most $s$. This proves the global degree $b$ and the degree $R/m$ once $m\mid R$.

## 2. No new root at an original coefficient place

Fix $p\mid P$ and a place $v\mid p$ of $F$. Use $T_w=\mathbf Q_p(E_{\rm tors})$ as an algebraic local field, the union of the finite local division fields in a fixed algebraic closure of $\mathbf Q_p$. It contains $F_v$, since the chosen rational quadratic field lies in $T$, and it contains all roots of unity, including $\mu_{P}$. Its residue field is an algebraic closure of $\mathbf F_p$ since roots of unity of order $p^j-1$ supply all unramified extensions. For **every** $a\in F_v^\times$ and $h\ge1$ one has

$$
                  a\in T_w^{\times p^h}\quad\Longleftrightarrow\quad
                  a\in F_v^{\times p^h}.                              \tag{7}

$$
There is no assertion of (7) at an arbitrary coefficient of good ordinary reduction. Here $p$ is genuinely nonsplit for the original curve. If an algebraic element in a finite extension of $T_w$ lies in the completion of $T_w$, Krasner's lemma over the henselian field (or approximation and Krasner over a finite subfield) puts it in $T_w$ already. It suffices to use the algebraic fields throughout.

Suppose $a$ has no $p$-th root in $F_v$. As above $K_0=F_v(\mu_p)$ has degree dividing $p-1$ over $F_v$, so $K_0(a^{1/p})/K_0$ has group $\mathbf F_p$ on which $G_{F_v}$ acts by the cyclotomic character, with no quadratic twist because $a$ is fixed. Suppose this field were in $T_w$. Choose finitely many torsion coordinates, ordering their prime-to-$p$ portion as **one** joint coordinate, followed by the $p$-power coordinate. Include finitely many coordinates defining $K_0$ if necessary. Apply the same adjacent-kernel argument, now in $G_{F_v}$ with normal subgroup $G_{K_0}$. None of the necessary conclusions rely on a global element with a chosen localization at other places.

On the joint prime-to-$p$ coordinate, inertia has order prime to $p$. Indeed $p>37$ is a genuine original coefficient, and $E$ acquires good reduction at $p$ after one tame extension with inertia degree dividing 12 (the finite good-reduction inertia bound $\le24$ also suffices). That same extension kills inertia on **every** prime-to-$p$ coordinate, by good reduction. In particular the finite joint inertia group is a quotient of the one group giving potential good reduction. If (5) used this coordinate, the intersection of its image $B$ with the normal inertia image would be killed in the $p$-quotient. The quotient of the entire local Galois image by inertia is cyclic, so conjugation on the resulting image of $B$ is trivial. But the cyclotomic character on $G_{F_v}$ has image of index at most two in $\mathbf F_p^\times$.

On the original $p$-coordinate the residual image is in the nonsplit normalizer, of order prime to $p$. A nonzero map must therefore come from a positive congruence grade as in §1, stable under $G_{F_v}$. By [R294, (294.5)–(294.6)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), rational inertia has image in the nonsplit Cartan of index at most three. The image of the inertia subgroup from $F_v$ consequently has index at most six there, as $[F_v:\mathbf Q_p]\le2$. Its intersection with the scalar subgroup $\mathbf F_p^\times$ has index at most six in that subgroup. Choose a scalar $cI$ in this intersection with $c^2\ne1$, possible since $(p-1)/6>2$. Some inertia element of $G_{F_v}$ maps to this matrix. It acts trivially by conjugation on every leading-matrix subquotient and acts by the nontrivial scalar $c^2$ on the proposed target, since the determinant is cyclotomic. This is a contradiction. It proves (7) for $h=1$, and the same roots-of-unity adjustment inductively proves (7) for all $h$ (no norm restriction is needed locally).

For the actual $u$, reduction followed by division by a prime-to-$p$ Teichmüller unit puts $u$ in $1+\mathfrak p_v$ up to an irrelevant $p^h$-th power. Since $e_v\le2<p-1$, $p$-adic logarithm and exponential are inverse isometries on $1+\mathfrak p_v$ and $\mathfrak p_v$. Multiplication by $p^h$ takes this latter ideal to $\mathfrak p_v^{1+he_v}$. Raising $u$ first to the prime-to-$p$ exponent $p^{f_v}-1$ has no effect on the principal unit depth. Thus $t_p$ in (2) is the largest exponent with $u\in F_v^{\times p^{t_p}}$. It is finite since $u$ has a nonzero pole globally, so cannot be a root of unity in this local embedding. Replacing $u$ by its inverse preserves the valuation, as does moving to the conjugate split place. A global $m$-th root exists already in $F$, hence $m\mid R$.

There is a rational test for the own-unit depth. Define the integer polynomials $D_0=2$, $D_1=X$, $D_{j+1}=X D_j-D_{j-1}$. Put $x=2-J/432$ and $s=p^2-1$. Then for $i\ge0$

$$
        t_p\ge i\quad\Longleftrightarrow\quad
        v_p\bigl(D_s(x)-2\bigr)\ \ge\ 2i+\left\lceil 2/e_v\right\rceil .
\tag{8}

$$
Indeed $D_s(x)-2=(u^s-1)^2/u^s$. The ratio $s/(p^{f_v}-1)$ is 1 or $p+1$, prime to $p$, so raising the residual-one unit to that power preserves its depth. Formula (8) follows after converting the rational valuation to the normalization $v_v$. It covers ramification of $p$ in $F$. No choice of Hensel root or square root of $J(J-1728)$ enters the test.

By (7), the local degree of the $p^{h_p}$-radical is exactly $p^{h_p-\min(h_p,t_p)}$. All the other prime-power radicals at this place split over $T_w$: $u$ is a unit and the residue field is algebraically closed of characteristic $p$, so roots of all orders prime to $p$ lift by Hensel. At a different finite place with residue characteristic $\ell\nmid P$, every original valuation of $u$ is a multiple of $P$ by $(u)=\mathfrak b^P$. Strip off the corresponding power of a uniformizer in $F_v$. The remaining unit has a $P$-th root over the unramified local extension there, already contained in the original local division field by its roots of unity. This pays every true pole, as well as 2 and 3. The global Galois group is cyclic. For each $p\mid P$ its local subgroup has the computed $p$-part, and no other place has nontrivial local $p$-part except the places above $p$. The fixed field of all these local subgroups therefore has degree

$$
          b\Big/\prod_{p\mid P}p^{h_p-\min(h_p,t_p)}=R/m .

$$
All roots contributing to $T(u^{1/R})$ are split at their own coefficient, and split at the other places by the same argument. This proves its maximality. The local field at every finite place has algebraically closed residue field, so here a finite unramified algebraic local extension is trivial.

## 3. The same true pole in a real ordinary class quotient

Every finite field $K=F(\mu_R)\subseteq L\subset T$ has $[L(u^{1/R}):L]=R/m$. This follows by the lower bound from $T$ and the matching upper bound from the original $m$-th root in $F$. The extension is cyclic Kummer since $\mu_R\subset L$. It is ordinary unramified. For each prime-power subextension obtained by adjoining a $p^{\min(h_p,t_p)}$-th root, it splits at all $v\mid p$ by the definition of $t_p$, and away from $p$ all valuations are divisible by its exponent. Away from $p$ the remaining unit gives an unramified local extension by Hensel over an unramified extension containing the necessary roots of its reduction. This argument takes place over finite local fields and persists by base change. The extension over the imaginary field $F$ has no real places to test.

For disjointness in (3) use [the full ordinary class tower theorem](../results/R2119-ordinary-class-towers-of-quadratic-fields-in-the-full-original-division-field.md): over $T$ its ordinary field from $F$ has group $C(F)_{>37}$ with rational conjugation character $\chi_F$ on each primary quotient. The Kummer field over $T$ at a prime $p\mid R/m$ has cyclic group on which rational conjugation modulo $p$ is $\chi_{\mathrm{cyc},p}\chi_F$ by (6), also at positive depth since the fixed root transforms by a root of unity times its signed power. Any nontrivial intersection would give a common degree-$p$ quotient, impossible since the two characters differ on cyclotomic inertia somewhere in $G_\mathbf Q$. Both fields are normal over $\mathbf Q$; a common abelian primary quotient is conjugation-stable, and its cyclic order-$p$ quotient is canonical on the radical side. Thus the degree product over $T$ is the product of the separate degrees. Comparison of degrees over $L$ gives the same independence for every such finite $L$; composita are ordinary unramified, and Artin reciprocity gives (3). This actually works as soon as $F(\mu_R)\subseteq L$. To obtain the joint assertion where $R=1$, the radical is empty and the original ordinary class theorem applies directly.

For the real-field assertion set $D=K(u^{1/R})$. It is Galois over $\mathbf Q$ since rational conjugation sends $u$ to $u$ or $u^{-1}$. Write $A_D=\operatorname{Gal}(D/K)$ (cyclic of odd order). Ordinary complex conjugation $c$ acts trivially on $A_D$: both the inversion of $u$ and inversion on $\mu_R$ contribute a minus sign. The quotient $\operatorname{Gal}(K/\mathbf Q)$ is abelian. For any $g\in\operatorname{Gal}(D/\mathbf Q)$ we have $gcg^{-1}=ac$ for $a\in A_D$, so $1=(ac)^2=a^2$ forces $a=1$. Thus $c$ is central, $D^+=D^{\langle c\rangle}$ is totally real, and $D^+/K^+$ is cyclic of order $R/m$, with compositum $D=D^+K$. The finite ramification indices of $D/K^+$ divide two since $D/K$ is unramified. The indices for the odd-degree Galois extension $D^+/K^+$ consequently equal one everywhere. All infinite places split as the fields are totally real. This proves ordinary unramifiedness over the real field. The action on its mod-$p$ quotient is the even character $\chi_{\mathrm{cyc},p}\chi_F$ for each $p\mid R/m$, independent of a choice of complex embedding.

Fix now a true $q$ and choose any prime $\mathfrak Q$ of $K$ over the distinguished negative-valuation place $\mathfrak q$ of $F$. Its residue degree is $f=\operatorname{ord}_R(q)\in\{1,2\}$, with the convention $f=1$ if $R=1$. Indeed $F$ splits at $q$, $q\nmid R$ and $q^2=1\bmod P$. The complex conjugation $c$ exchanges the two places of $F$, so it is outside the decomposition group at $\mathfrak Q$. The place $\mathfrak Q^+$ below in $K^+$ has the same residue field; transport of its Artin map to $D/K$ is therefore its actual Frobenius, without an extra power. Identify the cyclic group with multipliers of an $R$-th root of $u$ in $\mu_R$. Then

$$
 \frac{\operatorname{Frob}_{\mathfrak Q^+}(u^{1/R})}{u^{1/R}}\pmod{\mathfrak Q}
              =432^{-(q^f-1)/R}\pmod{\mathfrak Q} .                   \tag{9}

$$
Here Frobenius denotes its unique transport to the extension $D/K$ fixing $K$. Locally $u=(432)^{-1}z^P$ at $\mathfrak q$ for some $z\in F_{\mathfrak q}$, by the actual original Tate unit assertion. Cancel $z^{P/R}$ before reducing. The chosen Frobenius acts on the remaining unit root by the $q^f$-power on the residue, which gives (9). Roots of unity of order $R$ reduce injectively at $q$. The order here is the order of $[432]$ in $\mathbf F_{q^f}^\times/(\mathbf F_{q^f}^\times)^R$, equal to the order computed over $\mathbf F_q$ because $f=1$ or $2$ and $R$ is odd (norm of a scalar is its $f$-th power). This proves (4). It is the same cyclic class character for all actual poles and all retained prime-power coordinates: any signed principal product of the chosen ideals $\mathfrak Q^+$ has the corresponding product of the multipliers (9) equal to one in $\mu_R$ after the respective reductions are lifted. The conjugate positive-valuation place of $F$ has the inverse local class; no joint complete splitting of both places of a rational prime is assumed.

At a single $p\mid b$ put $s=v_p(m)$, so $s<h_p$. If (8) holds with $i=s+1$, let $z\in F$ satisfy $z^{p^s}=u$. It is norm one and is globally not a $p$-th power. Its ideal valuations are all divisible by $p^{h_p-s}$, and it is locally a $p$-th power at its own $p$ by (2) and the local unit calculation. Apply the ordinary and real-field argument to $z^{1/p}$ to obtain an unramified real cyclic $p$-extension already over $F(\mu_p)^+$. If moreover a true $q$ has nontrivial class of $432$ modulo $p$-th powers, then $s=0$ by the negative-valuation local formula, and its ideal has nontrivial Frobenius in that particular extension by (9) at $R=p$. Conversely absence of such a quotient, including absence of the specified even eigenspace in the ordinary class group at $p$, forces failure of (8) at $i=s+1$ when $p\mid b$. At several levels (2) gives the exact loss and (9) retains the common original poles. The real class group is allowed to have this eigenspace; its absolute vanishing is not a consequence of the calculation.

## 接续状态

本文的实数域普通类群商允许非平凡；其存在本身未矛盾。没有使用 Vandiver 型消失断言，也没有从无限挠点域的局部裂分直接省略有限底域的未分歧核验。全体非 CM 原曲线的绝对一致性仍未完成。
