# R1638 — Two visible original classes from the third cyclic digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-third-cyclic-digit-and-two-visible-classes-in-the-usual-tate-shafarevich-group.md)。以下保留全部证明正文。

# The third cyclic digit and two visible classes in the usual Tate–Shafarevich group

Keep the notation of [the two-prime divided trace](../notes/2026-12-10-the-divided-trace-in-every-mixed-cyclic-field-of-a-two-prime-heegner-conductor.md). Assume also that the two reduction maps on $V=E(\mathbf Q)/p$ are linearly independent after identifying their two one-dimensional target lines with $\mathbf F_p$. Every such identification gives the same independence criterion. Write $D_a=L^{\langle\sigma_1\sigma_2^a\rangle}$, $1\le a<p$, and $R_a=\mathrm{Tr}_{L/D_a}U$, with the actual conductor-$\ell_1\ell_2$ point $U$ centered so $cU=-U$. Put $\lambda_a=\sigma_2-\sigma_2^{-1}$ on its trace-zero lattice $A_a$.

Suppose the two one-prime classes vanish. Then $R_a\in\lambda_a^2A_a$. The point $W_a=R_a/\lambda_a^2$ has negative conjugation sign and defines a canonical class $\xi_a$ in the positive relative Weil–Châtelet kernel by taking the cyclic cocycle whose value at the image of $\sigma_2$ is $W_a$. We identify this positive group with the rational group via restriction across $F/\mathbf Q$. In fact
$$
 \xi_a\in\ker\bigl(\Sha(E/\mathbf Q)[p]\longrightarrow\Sha(E/D_a)[p]\bigr),
 \qquad
 \xi_a\ne0\ \Longleftrightarrow\
 D_3R_a\ne0\bmod p\ \Longleftrightarrow\ v_{\lambda_a}(R_a)=2.       \tag{1}
$$
There exist two classes $B_{21},B_{12}$ in the same **ordinary rational** $\Sha(E/\mathbf Q)[p]$, independent of $a$, for which
$$
                         -4\xi_a=a^2 B_{21}-a B_{12}.                \tag{2}
$$
If this pencil is nonzero there is at most one exceptional nonzero slope among the $p-1$ at which the third cyclic derivative vanishes. If $B_{21},B_{12}$ are independent, the $\xi_a$ give $p-1$ distinct lines in the ordinary residual group. These are tests for elements of the actual group, including when its divisible part is unknown.

## Positive classes on a twice ramified field

Let $M=E(D_a)\otimes\mathbf Z_p$. For this pair,
$$
       NM/pM^G=0,\qquad G=\mathrm{Gal}(D_a/F).
$$
Indeed the norm is zero in both ramified residue quotients modulo $p$. The positive part of $M^G/p$ injects into their product by the two independent rows on the two rational generators. The negative part injects by the assumed primitive reduction of the fixed generator of the twist by $-11$. All three dimensions of $M^G/p$ are thereby accounted for. Thus evaluation of cyclic cocycles identifies $A_a/\lambda_a A_a$ with the relative Weil–Châtelet kernel, with conjugation sign reversed. This uses no assumption about the Mordell–Weil rank in the new field.

The positive arithmetic part of that relative kernel localizes to zero everywhere. Away from the two ramified primes this is unramified good reduction or the fixed component-group bound. At each ramified prime the positive part of the local norm quotient is one-dimensional, and local duality on that sign is perfect. For an arithmetic positive global class, reciprocity against every member of $E(\mathbf Q)$ forces both local invariants to be zero separately, since the positive local norm rows are independent. It follows that
$$
 (A_a/\lambda_a A_a)^-\simeq
       \ker\bigl(\Sha(E/\mathbf Q)[p]\to\Sha(E/D_a)[p]\bigr).         \tag{3}
$$
For the reverse inclusion, any rational class in the indicated kernel restricts to a positive class over $F$ and is in the relative kernel there by inflation–restriction; the quadratic restriction and corestriction identify the positive parts since $p$ is odd. The negative arithmetic relative classes correspond to the positive geometric quotient and by the same argument with the primitive twist have dimension at most one (their two possible local values satisfy one nonzero linear relation, and the negative $\Sha[p]$ is zero).

Apply (3) to $W_a$. Its sign is negative by construction. Formula (1) follows from $A_a\cap pM=pA_a$ and $\lambda^3 D_3/p$ being a unit on the trace-zero lattice, with $\lambda=\sigma_2-1$. Thus, if the usual residual group vanishes and the one-prime tests both vanish, all mixed traces have order at least three. More generally if the group in (3) vanishes, each nonzero negative trace in $A_a$ has odd $\lambda_a$-order: its first nonzero graded coefficient must come from a positive bottom class.

## Simultaneous descent of the cubic divided powers

Write $D_j^{(i)}=\sum_{k=0}^{p-1}\binom kj\sigma_i^k$. By the two-prime comparison, the lower class is zero in global cohomology, not just in a quotient of its localizations. Its restriction gives
$$
                 D_1^{(1)}D_1^{(2)}U=0 \quad\hbox{in }E(L)/p.       \tag{4}
$$
Tracing the full ring-class orbit to the selected degree-$p$ factors does not change the derived class modulo $p$: each exponent modulo $p$ is constant on its trace coset. The group-ring images of
$$
              D_2^{(1)}D_1^{(2)}U,\qquad D_1^{(1)}D_2^{(2)}U
$$
in $E(L)/p$ are fixed under both generators. Use $(\sigma_i-1)D_2^{(i)}=-\sigma_iD_1^{(i)}+\binom p2$ and $(\sigma_i-1)D_1^{(i)}=p-N_i$, with (4) and $N_iU=0$. Their Kummer classes have unique lifts to $H^1(F,E[p])$, since $E(L)[p]=0$. Denote the images in $H^1(F,E)[p]$ of these two lifts by $B_{21},B_{12}$ respectively.

In the quotient $G$, a monomial $\sigma_1^i\sigma_2^j$ maps to $\sigma_2^{j-ai}$. For $p>3$, reduction of the third divided power depends only on this exponent modulo $p$. Expanding $\binom{j-ai}{3}$, pure terms give zero by $N_iU=0$, the mixed quadratic correction is a multiple of (4), and the two cubic terms give exactly
$$
 D_3R_a
   =a^2D_2^{(1)}D_1^{(2)}U-aD_1^{(1)}D_2^{(2)}U
                             \quad\text{in } E(L)/p .                \tag{5}
$$
In detail the terms with both indices are $\binom{j}{2}(-ai)+j(a^2\binom i2+\tfrac12a(a+1)i)$. This identity uses the full trace and the actual group law on the mixed quotient.

The left side of (5) is invariant modulo $p$ already over $D_a$: on the norm-zero component $\lambda^3D_3/p\equiv(-\sigma_2)^2\bmod\lambda$, and $R_a=\lambda^2(1+\sigma_2^{-1})^2W_a$. Its descended Kummer class maps to the cyclic cocycle with value $-(\sigma_2-1)D_3R_a/p$ at $\sigma_2$. For the sign, choose a division point for $D_3R_a$ and subtract the unique $p$-division in $M$ of $(\sigma_2-1)D_3R_a$ in the descent formula; the first term is a coboundary in Weil–Châtelet cohomology. Evaluation on the quotient modulo $\lambda A_a$ consequently gives $-4W_a$, the factor $4$ coming from $(1+\sigma_2^{-1})^2$. This proves (2) over $F$ by uniqueness of Kummer descent. The left side is in the positive rational $\Sha[p]$ by (3). Two distinct nonzero values of $a$ give an invertible two-by-two system for $B_{21},B_{12}$. Hence both are in that same embedded rational group, proving the global assertion in (2). The zero count follows by dividing the right side by $a$.

In particular these third-order classes have a different arithmetic use from the nonzero first derivative, which forces the usual primary group to vanish. Formula (2) alone settles neither the existence of a nonzero member nor its image modulo the divisible part of the usual Tate–Shafarevich group.


## 补证：The mixed lifting obstruction on the two third-order classes

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-mixed-first-bockstein-on-the-two-cubic-heegner-classes-of-the-original-curve.md)。以下保留全部证明正文。

# The mixed first Bockstein on the two cubic Heegner classes

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, $V=E[p]$, and use the independent positive reduction rows and primitive negative twist of [the cubic calculation](../notes/2026-12-10-the-third-cyclic-digit-and-two-visible-classes-in-the-usual-tate-shafarevich-group.md). Impose also splitting of the primes above $p,2,3,5$ in both degree-$p$ fields $D_i/F$. For fixed sufficiently large $p$ these extra splitting conditions can be imposed when choosing auxiliary primes by the Kummer–Chebotarev procedure below. There is no quantitative conductor bound in this additional choice.

Choose the additive characters $\chi_i:G_F\to\mathbf F_p$ dual to the two generators of $\mathrm{Gal}(D_1D_2/F)$. For $a\in\mathbf F_p^\times$ the character for the field $D_a=L^{\langle\sigma_1\sigma_2^a\rangle}$, with $\sigma_2$ as quotient generator, is $\chi_a=\chi_2-a\chi_1$. Use the trace kernel
$$
        H_a=\ker\bigl(\mathrm{Res}_{D_a/F} E\longrightarrow E\bigr)
$$
over $F$. Its uniformizer will be written $z=\sigma_2-1$. Its kernel is the diagonal $V$, and the reflection reverses the sign of $z$ on the associated graded. Thus the pairing for the first lift of a positive residual class tests the *negative* residual Selmer group. It is essential here that the auxiliary field differs from the CM field of the curve.

Put $S^+=\mathrm{Sel}_p(E/\mathbf Q)$, and let $S_0$ be the common kernel of its two finite localization rows. There is one common negative residual line $\mathbf F_p u$ for all $a\ne0$. After fixing $u\ne0$ there exist two linear forms $b_1,b_2$ on $S_0$ such that the obstruction to lifting a positive $x\in S_0$ from $H_a[z]$ to the usual Selmer group for $H_a[z^2]$ vanishes exactly when
$$
                             (b_2-a b_1)(x)=0.                        \tag{1}
$$
This is the linear dependence on the *actual* character of the extension, with the residual target and the test fixed for every slope.

When the one-prime Heegner classes both vanish, write $x_{21},x_{12}$ for the unique residual Kummer descents over $F$ of $D_2^{(1)}D_1^{(2)}U$ and $D_1^{(1)}D_2^{(2)}U$. They belong to $S_0$, whose map to the usual rational $\Sha[p]$ is injective by the independent rows on the rational Mordell–Weil group. Their images are the $B_{21},B_{12}$ of the cubic calculation. The forms on these actual classes satisfy
$$
       b_1(x_{21})=0,\qquad b_2(x_{12})=0,\qquad
                         b_2(x_{21})+b_1(x_{12})=0 .                 \tag{2}
$$
For example if $\dim S^+=4$ and $b_1,b_2$ are independent, the two cubic classes either both vanish or form a basis of the ordinary rational $\Sha[p]$. In the second case every nonzero slope gives a different visible line. The independence and nonvanishing in this example are hypotheses.

## The common residual condition

Away from $\ell_1,\ell_2$, the residual local condition over $F$ for $H_a[z]$ in its diagonal identification with $V$ is the usual finite one. At the split primes above $p$ the restriction of scalars is a product and an integral change of basis in the trace kernel gives the ordinary Kummer image of $E$; at a good unramified place of other residue characteristic the finite condition is unramified. The imposed splitting at the fixed bad primes removes the extension there. At each $\ell_i$ the degree-$p$ extension is totally ramified, with the **same** local field for all slopes, since $\ell_i$ splits in the other $D_j/F$. The $z$-Kummer condition is precisely the transverse plane. Indeed the norm-zero local group modulo $z$ is its residue group $E(\mathbf F_{\ell_i^2})[p]$: the formal kernel has multiplication by $p$ invertible, and norm on the residue points is $p$. All residue $p$-torsion has an actual norm-zero lift, by lifting on the prime-to-$\ell_i$ torsion. Restricting a $z$-Kummer class to the ramified field is the ordinary Kummer class of the first cyclic derivative, up to the fixed choice of cyclic orientation. Its reduction is zero since inertia fixes the residue and $\sum j=0\bmod p$. The two-dimensional image thus equals the transverse kernel of restriction.

For each conjugation sign the local space at these two places is a direct sum of two hyperbolic planes for the symmetric Tate pairing on $H^1(F_v,V)$ induced by the alternating Weil pairing and cup product in degree one. The local finite and transverse lines are opposite isotropic lines, and opposite conjugation signs are orthogonal. In this four-dimensional space the image of the globally relaxed Selmer group is maximal isotropic, because elsewhere the finite conditions are self-dual and Poitou–Tate identifies its orthogonal complement with itself. For the positive sign it contains the full finite plane by independence of the rational rows. The switched positive Selmer group is consequently just $S_0$. For the negative sign the strict group is zero and the image meets the finite plane in the line generated by the reductions of $T$. Its projection to the transverse plane is the annihilator of that line, of dimension one. To see that this line occurs as a *pure transverse* class, write an element of the image as $f+t$ with $t\ne0$ transverse. Its isotropy gives $\langle f,t\rangle=0$, since $p$ is odd. Thus $f$ lies in the original finite line and can be subtracted. This gives exactly the fixed global negative line $\mathbf F_pu$, independently of the nonzero slope. In contrast, switching at a single retained prime with a primitive negative row removes the entire negative residual group.

## Linearity of the lifting obstruction

Over $F$ the trace kernel lattice is the augmentation ideal in the permutation group ring tensored with $T_pE$. This ideal is free of rank one over $\mathcal O=\mathbf Z_p[\zeta_p]$, with generator $\sigma_2-1$. Identifying $H_a[z]$ with the diagonal $V$ and using the same cyclic basis in $H_a[z^2]$ for every $a$, the two-step representation is the extension by the linear cocycle $\chi_a$. More explicitly, over $F$, $z$ is a coefficient scalar and the action on a pair with first coordinate the quotient is $(g x,g y+\chi_a(g)g x)$. The regular inverse convention replaces all $\chi_i$ by $-\chi_i$ at once. One can see the diagonal identification by noting that $z^{p-1}/p$ is a unit of $\mathcal O$; the basis correction from the augmentation ideal to the diagonal kernel depends only on the cyclic group and the fixed generator. For an exactly anti-invariant coefficient parameter one may use $(\sigma_2-\sigma_2^{-1})/2=z+O(z^2)$. Its linear coefficient is one, and conjugation negates it exactly. Thus the adjacent grades differ by a minus sign, with a common normalization for every slope. This is the twisted-sign version of [the two-step permutation calculation](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md).

Choose cocycle representatives for $x\in S_0$ linearly. Over $F$ each $x$ vanishes literally on the two chosen decomposition groups: its localization is zero and $V$ is locally trivial. For each $\chi_i$ choose global cochains $y_i$ solving $d y_i=-\chi_i\cup x$. There are local solutions everywhere (zero at the two strict places, zero in the split representation at $p$ and the old places, unramified elsewhere). Global solvability follows from $\Sha^2(F,V)=0$ by Poitou–Tate: its dual is $\Sha^1(F,V)$, which vanishes by restriction to the division field, Chebotarev there, and the central scalar in the residual CM image. Choose the solutions linearly in $x$. Likewise choose the local solutions linearly and with the stated zero values. At a split $p$-adic place the lift $(x,0)$ is finite by the product integral model.

For $a\ne0$, $y_2-a y_1$ and the matching combination of the local solutions give the global and local lifts in the two-step representation. The differences are local $V$-cocycles. Changing a global solution does not change their pairings summed against any global residual Selmer class, by reciprocity. At non-strict good places the chosen unramified lifts are finite, and at the two strict places the zero lifts are finite. The possible correction in the bottom copy at every place is exactly the residual $z$-Kummer condition, since the intersection with the bottom is the kernel of the map to $H^1(F_v,H_a)$. Poitou–Tate therefore tests the correction against precisely the switched residual group. The reflection sends $\chi_a$ to $-\chi_a$; for positive $x$ the resulting obstruction functional is supported on the opposite sign (or choose the cochains with these signs by averaging). Thus it suffices to pair with $u$. Defining $b_i(x)$ by the sum of the local pairings of $y_i-y_{i,v}$ with this *same* $u$ proves (1). Neither $b_i$ by itself is asserted to be the obstruction in a single-prime field with its different residual local condition.

If desired, the condition that $D_i/F$ split at the specified old and study places is compatible with the primitive negative row and independent positive rows. As $F$ has class number one, take generators of the corresponding ideals and adjoin their $p$th roots, together with the conjugates, to $FK(E[p])$. Frobenius acting as complex conjugation on this field makes their residues $p$th powers at the inert auxiliary prime and hence their images in the degree-$p$ ring class group trivial. The Kummer image for the independent rational points and the primitive negative twist is unchanged on passing to the indicated Kummer field: a central scalar $t\ne1$ acts on their translations by $t$, on the added Kummer translations by $t^2$, and fixes $FK$. Use independent positive and nonzero negative evaluations, as in the simultaneous localization argument. The condition $p\parallel\ell_i+1$ can also be prescribed by choosing determinant $-1\bmod p$ and distinct from $-1\bmod p^2$: over the above field the cyclotomic $p^2$-character is independent of the added radicals unless $\mu_p$ is already a generator in their Kummer span, which is impossible by the same scalar action (trivial conjugation on the cyclotomic translation, nontrivial $t^2$ on the radicals). The original division field here is only $FK(E[p])$, whose Galois group has order prime to $p$ for all sufficiently large $p$. Choosing $t$ with $1,t,t^2$ distinct handles the joint choices. Chebotarev then gives the desired pairs for each fixed $p$.

## Applying the obstruction to the original points

For $W\in A_a$, the $z$-Kummer class of the Mordell–Weil point $W\in H_a(F)\otimes\mathbf Z_p$ restricts to the usual Kummer class of $D_1W$ on $E$ over $D_a$, up to the common cyclic orientation. Indeed $z D_1 W=pW$. In split product coordinates write $w_j=\sigma_2^j W$ with $\sum w_j=0$ and use the cyclic orientation $y_{j+1}-y_j=w_j$. The trace-zero condition $\sum y_j=0$ then gives $p y_0=-\sum_j(p-1-j)w_j=\sum_j j w_j=D_1 W$. Galois differences of this coordinate give the diagonal residual Kummer class. The computation extends to the completed lattice by linearity. The residual Kummer class therefore admits its lifts through all the $z^j$-Selmer groups, by taking the Kummer classes of the same point. For $W_a=R_a/(\sigma_2-\sigma_2^{-1})^2$ the ratio between $D_3R_a$ and $D_1W_a$ on the norm-zero lattice is a coefficient-ring unit reducing to $4$. Its difference from $4$ is divisible by $z$, and $zD_1=p$ on this lattice, so they give the same residual Kummer class after this scalar. Consequently the descended class
$$
                          x_a=a^2x_{21}-a x_{12}
$$
is in the positive $z$-Kummer image of the actual Mordell–Weil group. Its sign can also be checked from the sign of $W_a$ and the sign reversal of the adjacent cyclic grades. Two distinct slopes give $x_{21},x_{12}\in S_0$ by linearity. Applying (1) to $x_a$ for all nonzero $a$ gives a polynomial of degree at most three vanishing at $p-1$ points. Its coefficients give (2). Finally if $S_0$ has dimension two and the functionals are independent, use them as the two dual coordinates in (2). The two vectors in these coordinates are $(0,d)$ and $(-d,0)$ for one scalar $d$. The Kummer sequence and independent rational rows identify $S_0$ with $\Sha(E/\mathbf Q)[p]$ in this dimension. This proves the asserted dichotomy. Controlling the two functionals as the primes vary and proving a nonzero cubic coefficient are separate requirements.
