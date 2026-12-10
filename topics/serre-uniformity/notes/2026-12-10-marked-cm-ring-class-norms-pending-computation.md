# Two marked CM ring-class norms constrain the same original digit

**Status: proof draft; numerical table pending the public Actions run.** Session Astra-serre-272e3495-20261206, 2026-12-10 UTC. The local norm argument is written in full below. The finite table is not registered as a proved exclusion until the submitted exact integer script has run. This note does not assert a uniform exceptional-prime bound.

Let $E/\mathbf Q$ be non-CM, with actual nonsplit normalizer at $p>37$. Write $h\ge1$ for any level for which its image modulo $p^h$ normalizes a nonsplit étale quadratic algebra. Assume that $J=j(E)=1728+u^2$ with $u\in\mathbf Q$. Equivalently the sign on the three nonzero points of $E[2]$ is trivial. Either choice of sign of $u$ works; no rational 2-isogeny is assumed. All true poles can vary. A real quadratic sign field different from $\mathbf Q$ does not satisfy this hypothesis.

Choose an imaginary quadratic field $F$ of odd fundamental discriminant $D<-4$, class number one, and an inert $p\nmid (j_0-1728)$, where $j_0=j(\mathcal O_F)$. Let $H_a$ be the ring class field of conductor $p^a$, and $j_1=j(\mathbf Z+p\mathcal O_F)$. Take $s_0^2=j_0-1728$. On the degree-two cover of the $j$-line with coordinate $s^2=j-1728$, choose one of the markings over $j_0$ and transport it across each degree-$p$ isogeny. Let $s_1$ be the transported marking above the principal conductor-$p$ class. Put

$$
G_F(X)=N_{H_1/F}(X-s_1).

$$
Complex conjugation of coefficients is indicated by a bar. Then

$$
                 G_F(u)-\overline G_F(u)=0\pmod {p^{h+1}\mathcal O_{F,p}}.                 \tag{1}

$$
For each $u_0\in\mathbf F_p$ this condition specifies exactly one lift modulo $p^{h+1}$. For $u_0=0$ that lift is zero. In particular $p\mid u$ forces $v_p(J-1728)\ge2(h+1)$.

For $p=59,71,79,83,103,107$, the two comparisons in §4 disagree at every nonzero supersingular residue of the original sign coordinate. For those primes an exceptional input in the specified rational-square family therefore has $p\mid u$ and satisfies the stated contact inequality. This includes nonintegral invariants.

## 1. The comparison field and its sign

Use the classical main theorem of complex multiplication in the ring-class formulation: the proper invertible ideal classes act simply transitively on the CM invariants and Artin reciprocity identifies this action with the ring class Galois group. Its idelic quotient over $F$ is by $F^\times\widehat{\mathcal O}_{p^a}^{\,\times}$ at finite places. Standard sources are Cox, *Primes of the Form $x^2+ny^2$*, Chs. 2–3, and [Sutherland, MIT 18.783, lectures 17 and 21](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/pages/lecture-notes-and-worksheets/). In our class-number-one case this gives a unique prime over the inert $p$ and total ramification of degree $(p+1)p^{a-1}$. Indeed the whole group is supplied by the local units modulo the scalar units and $1+p^a\mathcal O_{F,p}$; the global units are already scalar. The extension $H_{h+1}/H_1$ is cyclic of order $p^h$, unramified away from $p$.

For an elliptic curve in characteristic zero with $j\ne0,1728$, the squareclass of $j-1728=c_6^2/\Delta$ is the sign field of its 2-torsion (equivalently the discriminant of the cubic). Thus the two signs are the orderings of the three nonzero points modulo even permutations. Over its ring class field all CM endomorphisms of a model are defined: the model has automorphisms $\{\pm1\}$, the action on the endomorphism algebra is trivial over the CM field by its faithful differential in characteristic zero. At 2 the odd-discriminant order is maximal étale, the Tate lattice is free of rank one over that order locally, and its residue-unit group is trivial or of order three. This proves $s_i\in H_i$, with $H_0=F$. In the complex principal lattice of odd discriminant, the real $j$-value is negative for these discriminants: take the basis with parameter $(1+\sqrt D)/2$; on the boundary vertical line above the order-three elliptic point $j$ is real negative, by the classical fundamental-domain parametrization. This applies also to conductor $p$. The principal square roots are purely imaginary. Thus $\overline{s_0}=-s_0$, $\overline{s_1}=-s_1$, and the two choices yield conjugate tests. Every degree-$p$ neighbor of the maximal order has conductor $p$, since $p$ is inert; its $p+1$ lines give the $p+1$ distinct classes. Transport of the *same* sign through the isogeny is Galois equivariant (the induced map on 2-torsion is an isomorphism). Hence the transported values are exactly the $H_1/F$ orbit of $s_1$. The reflection stabilizing $j_1$ negates $s_1$. Its stabilizer on the $j$-orbit has order two, so no reflection fixes $s_1$.

In contrast the unmarked $J-j_1$ is fixed by that reflection, and its local Artin symbol in the odd cyclic relative group is its own inverse at the unique prime above $p$. It therefore vanishes for every rational $J$ even without an exceptional representation. The same argument applies individually to every conjugate. We use the sign coordinate to avoid this cancellation.

## 2. Every away-from-$p$ contribution

The valuations of $s_1$ are nonnegative everywhere. At a true pole $r$ the valuation of $u$ is half that of $J$; the latter is divisible by $p^h$. For completeness at $r\ne p$, on the Tate model inertia has a unipotent element with parameter a unit times $v_r(J)$ on the prime-to-$r$ Tate module. A nonidentity such element cannot normalize a nonsplit Cartan modulo $p^h$: it reduces to a scalar if divisible by $p$, hence belongs to the Cartan, and dividing its difference from the identity by the maximal power of $p$ would give a nonzero nilpotent in the residual étale algebra. At depth zero a nontrivial residual unipotent is excluded directly by the prime-to-$p$ residual normalizer order. A quadratic Tate twist does not change the argument. The own prime cannot be a pole, as the Tate cyclotomic line in the residual representation would have projective inertia containing order $p-1$, incompatible with the nonsplit normalizer on its fixed line (the point stabilizer has projective order two). Thus $u\in\mathbf Z_p$. All negative valuations of $u-s_1$ are multiples of $p^h$.

Let $w$ be a place of $H_1$ over $r\ne p$ dividing $u-s_1$ positively. Then the potentially good curves of invariants $J,j_1$ have isomorphic geometric reductions. If $r$ is inert in $F$, its ideal is generated by the rational integer $r$. If it ramifies, the square of the prime ideal is $(r)$. Their images in the ring class groups of $p$-power conductor have order dividing two. The relative Frobenius of $w$ in the $p$-group is trivial in either case.

Suppose $r$ splits in $F$, and let $\mathfrak r$ lie below $w$. Over a finite local extension of degree prime to $p$ we can take both good models and identify their reductions over the residue field: adjoining the 3-torsion when $r\ne3$, or the 5-torsion when $r=3$, gives semistability and hence good reduction, with degrees dividing products of $\#\mathrm{GL}_2(\mathbf F_3),\#\mathrm{GL}_2(\mathbf F_5)$; an isomorphism between the two geometric reductions is defined after a residue extension of degree prime to $p$ (Frobenius acts through an affine permutation of their at most 24 isomorphisms). The common fiber is ordinary by CM reduction. Its endomorphism algebra is $F$. At $p$ its integral order is exactly $R=\mathbf Z_p+p\mathcal O_{F,p}$: on the prime-to-$r$ Tate module the CM lattice is unchanged through good reduction, and its multiplier order in $F_p$ is $R$ by its original proper ideal lattice. The reduced order contains the original order. This proves the claimed equality at $p$ without requiring integral equality at $r$.

The residue-field Frobenius $\pi$ is an actual endomorphism of this common elliptic curve and belongs to $R$. Its characteristic polynomial modulo $p$ has a repeated root, since $R$ is scalar modulo $p$ inside the maximal field order. On the *elliptic* Tate lattice $R$ itself is generally nonsemisimple modulo $p$. However the original normalizer image is semisimple modulo $p$, forcing the Frobenius matrix to be scalar. The Frobenius thus lies in the inner étale algebra modulo $p^h$, because the outer coset does not reduce to a scalar. Write $\pi=a+b p\omega$ with $1,\omega$ a basis of the maximal order and $a,b\in\mathbf Z_p$. On the CM lattice multiplication by $p\omega$ is nonzero nilpotent modulo $p$. Its square is zero there by the quadratic equation for $\omega$; were the operator zero, $\omega$ would preserve the lattice, contrary to its multiplier order. If $v_p(b)<h$, saturation of the inner Cartan algebra (a direct summand, for example in its multiplication representation on a free rank-one module) shows that dividing $\pi-a$ by $p^{v_p(b)}$ gives a residual element of that field. This contradicts the nonzero nilpotent. Hence $\pi\in\mathbf Z_p+p^{h+1}\mathcal O_{F,p}$.

For residue degree $f_w=[k(w):\mathbf F_r]$, and extension residue degree $e'$ prime to $p$, ordinarity gives $(\pi)=\mathfrak r^{f_we'}$ or its conjugate: $\pi\bar\pi=r^{f_we'}$ and exactly one of its two $r$-adic valuations is zero by ordinary slopes. The displayed $p$-congruence makes this ideal principal in the order of conductor $p^{h+1}$, since $\pi$ is a unit in that order at $p$. Thus Frobenius of $w$ raised to $e'$ is trivial, which proves triviality in the relative $p$-group. This argument includes $r=2,3$.

## 3. The one remaining local symbol

Apply global reciprocity to $u-s_1\ne0$. The sole $p$-adic place must have trivial relative symbol by §2. Norm compatibility down to $F_p=F\otimes\mathbf Q_p$ sends it to the symbol of $G_F(u)$ in $H_{h+1}/F$. By the idelic description, for a unit the kernel consists of $\mathbf Z_p^\times(1+p^{h+1}\mathcal O_{F,p})$.

Indeed $G_F(u)$ is a unit of *nonzero rational* residue. At $p$, the invariant $j_1$ reduces to $j_0\bmod p$: a degree-$p$ isogeny of potentially good models reduces after extension to a degree-$p$ isogeny of supersingular elliptic curves, which is the relative Frobenius up to isomorphism. The two residual square roots of $j_0-1728$ are the reductions of $\pm s_0$; both are nonzero and trace zero in $\mathbf F_{p^2}$. All conjugates of $s_1$ have the same reduction $w$ by total ramification. Hence

$$
G_F(X)\equiv(X-w)^{p+1}=(X^p+w)(X-w)\pmod p.

$$
At rational $u\bmod p$, this is $(u-w)(u+w)\in\mathbf F_p^\times$. Equivalently the local anti-invariant unit test first takes $(G_F(u)/\overline G_F(u))^{p+1}\equiv1\bmod p^{h+1}$ after removing the prime-to-$p$ part. Here the ratio already reduces to 1; the $p+1$ power is an automorphism on principal units, giving exactly (1). Thus no residue-root-of-unity ambiguity remains.

The difference with its conjugate is $-2w(X^p-X)\bmod p$, with nonzero constant derivative $2w$. Dividing by the anti-invariant unit $s_0$ gives a polynomial over $\mathbf Z_p$. Ordinary simple-root Hensel lifting gives exactly one class over each residue. Moreover the degree $p+1$ is even and $G_F(-X)=\overline G_F(X)$, so zero is an exact root. This proves the all-depth contact at zero.

## 4. Two comparisons at the same original point

The modular function $S(T)=E_6(q)/\eta(q)^{12}$, $T=q^{1/2}$, satisfies $S^2=j-1728$, $S=T^{-1}-492T+\cdots$. Under the standard generators of $\mathrm{SL}_2(\mathbf Z)$, its quadratic multiplier is the sign of reduction modulo 2 (the generators act by transpositions). It is the coordinate of the indicated two-sheeted cover. The $p+1$ representatives $\left(\begin{smallmatrix}p&0\\0&1\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}1&2i\\0&p\end{smallmatrix}\right)$ for $0\le i<p$ all reduce to the identity modulo 2. They therefore give precisely the transported sign at each neighbor. The monic polynomial $P_p(S,Y)$ with these neighbor values as roots has coefficients polynomial in $S$: the coefficients have no interior pole and the coordinate has a single cusp pole. Its $q$-expansion is integral by symmetric products (or the formal norm). It is symmetric in $S,Y$, by reversal with the dual isogeny, whose composition with the original is $[p]$, the identity on 2-torsion; equivalently the connected $p$-isogeny correspondence (transitivity follows from the full mod-$p$ image of the mod-2 sign subgroup) has two monic equations interchanged by reversal. Both leading normalizations agree from the diagonal leading coefficient $-S^pY^p$ in the cusp product. Thus $G_F(u)=P_p(s_0,u)=P_p(u,s_0)$, up to the harmless choice of conjugate.

Here is the complete table. In the first column of digits $D=-d_1$, and in the second $D=-d_2$. We list $0<u_0\le (p-1)/2$ with $1728+u_0^2$ supersingular; negative residues follow by oddness. Each entry is the digit $t\bmod p$ for $u=u_0+pt\bmod p^2$.

| $p$ | $d_1,d_2$ | $u_0$ | digits from $d_1$ | digits from $d_2$ |
|---:|---|---|---|---|
|59|7,19|23|27|43|
|71|19,43|4,8,33|7,2,25|65,7,14|
|79|11,19|5,30|20,54|13,23|
|83|7,11|27|79|64|
|103|7,19|35,47|100,100|9,11|
|107|11,19|22|80|58|

For the enumeration, for $j\notin\{0,1728\}$ sum the quadratic character of $x^3+3kx+2k$ over $\mathbf F_p$, with $k=j/(1728-j)$; trace zero equals supersingularity for these primes. The two stack invariants use the usual inertness tests modulo 3 and 4. The original reduction must be potentially supersingular: after potential good reduction a potentially ordinary curve has projective inertial order at least $(p-1)/\gcd(12,p-1)>2$ inside a split Borel for $p>37$ (pass to a good extension with ramification dividing 12, then use the connected-étale lines). This is impossible in a nonsplit normalizer. In particular the enumeration did not discard any allowable nonzero original residue.

The comparison discriminants $d=7,11,19,43$ have $j_0=(-15)^3,(-32)^3,(-96)^3,(-960)^3$, respectively. Integer reproducibility details follow. They use only truncated power series with a proven truncation bound, independent of any floating-point evaluation of a singular modulus.

If $F_u(T)=T(S(T)-u)$, set $\ell_n=[T^n](-TF'_u/F_u)$. In the norm product over $T^{1/p}\zeta_p^i$, the unit factor $\sum c_nT^n$ has $c_0=1,\ nc_n=-\sum_{i=1}^n\ell_{pi}c_{n-i}$, by taking logarithmic derivatives. Multiplication by the remaining factor gives the principal part and constant of $P_p(S(T),u)$ as those of $(T^{-p}-u)T^{-1}\sum c_nT^n$. Terms above $c_{p+1}$ cannot enter. For any $z$, $[T^n](-TF'_z/F_z)$ as a polynomial in $z$ has expansion $T^{-n}+O(T)$ upon substitution $z=S(T)$ (the Faber identity, obtained by expanding the logarithmic derivative of $T(S(T)-z)$, or extracting the principal parts of the simple pole in the second Laurent variable). Thus these polynomials and the constant polynomial recover uniquely $P_p(z,u)$ from its principal part and constant. At $z=s_0$, store coordinates $a_n+b_n s_0$ using $s_0^2=j_0-1728$. The odd coordinate of $P_p(s_0,X)$ reduces to $X^p-X$: the unmarked Kronecker factor with the indicated sign transport is $(X^p-s_0)(X-s_0^p)$; directly on formal $T$-series, in characteristic $p$ the $p$ nonhorizontal terms in $Y$ multiply to $Y^p-S(T)$ and the remaining term is $Y-S(T)^p$. Its derivative is $-1$. Consequently the digit is the odd coordinate evaluated at $u_0$, divided by $p$, modulo $p$. Arithmetic modulo $p^3$ suffices because the only division by $p$ in the series recurrence occurs once, at $n=p$, and the output polynomial needs only precision $p^2$.

The following verifier uses integer arithmetic throughout.

The complete executable verifier is [marked_cm_original_digit_20261210.py](../scripts/marked_cm_original_digit_20261210.py). Its public workflow is `serre-marked-cm-original-digit-272e.yml`, with the six primes separately selected and no persisted output data.

The test is limited to the rational sign marking. The zero marked residue remains for every listed prime, and the argument establishes neither a contradiction for all (p) nor an unbounded exceptional family.
