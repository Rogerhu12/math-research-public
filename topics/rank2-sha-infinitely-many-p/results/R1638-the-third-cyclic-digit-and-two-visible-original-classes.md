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


## 补证：Prescribed absolute and relative mixed lifting forms

完整补证原稿见 [来源笔记](../notes/2026-12-10-prescribing-the-absolute-and-relative-first-bocksteins-on-the-mixed-heegner-conductors.md)。以下保留全部证明正文。

# Prescribing absolute and relative first Bocksteins on mixed Heegner conductors

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $V=E[p]$, and the two-prime trace kernels of [the mixed calculation](../notes/2026-12-10-the-mixed-first-bockstein-on-the-two-cubic-heegner-classes-of-the-original-curve.md). Write $\epsilon$ for the character of $F/\mathbf Q$. The negative finite Selmer group over $F$ is generated by the Kummer class $T$ of a point on the twist. Its reduction is assumed nonzero at every auxiliary prime. All the constructions below hold for each sufficiently large fixed $p$. The densities obtained by Chebotarev may depend on $p$ and on the chosen initial primes.

Put $S=\operatorname{Sel}_p(E/\mathbf Q)$. Choose two linear forms $L,L'$ on $S$ whose restrictions to the rank-two Mordell–Weil group are independent, and put $S_*=\ker L\cap\ker L'$. One may choose any finite number of distinct initial primes $\ell_i$, indexed from $0$, with positive finite row $L$, followed by infinitely many choices of a new prime $\ell_j$ with row $L'$. Every prime is inert in both $F$ and the CM field $\mathbf Q(\sqrt{-3})$, has $p\parallel\ell+1$, and its degree-$p$ ring class extension splits at the places above $2,3,5,p$. All the pairs $(i,j)$ have the same positive switched Selmer group $S_*$.

For the pair $(i,j)$ write the mixed character as $\chi_j-a\chi_i$, using additive generators. Normalize the common negative test as specified below, and denote the obstruction on $S_*$ by $b_j^{ij}-a b_i^{ij}$. With a choice of place above the auxiliary primes, and orientations of their cyclic groups, one can simultaneously prescribe
$$
       b_i^{ij}\quad\text{for all }i,\qquad
       b_j^{ij}-b_j^{0j}\quad\text{for all }i\ne0                 \tag{1}
$$
as arbitrary linear forms on $S_*$. In particular if $\dim S_*\ge2$, take $p$ initial primes. There are infinitely many new primes $j$ such that for at least $p-1$ distinct pairs $(i,j)$ the two Bocksteins are independent. This controls all their nonzero slopes at the same study prime.

## Normalized negative classes

For any two distinct auxiliary primes write $u_{iv}$ for the negative switched Selmer class whose local singular coordinates are $+1$ at $i$ and $-1$ at $v$. The coordinate of a transverse class $s$ is the local Tate invariant of its pairing with $T$ in a fixed order. It identifies the negative transverse line with $\mathbf F_p$ since $T$ has nonzero finite coordinate. Reciprocity makes the sum of the two coordinates zero. Such a class exists and is unique even if the two positive rows are equal: only the negative-sign calculation is needed. Indeed the old finite group on this sign is the line $T$, its simultaneous strict group is zero, and in the direct sum of the two local hyperbolic planes the relaxed image is maximal isotropic. An element $f+t$ projecting nontrivially to the transverse plane satisfies $\langle f,t\rangle=0$; hence $f$ belongs to the old finite line, which can be subtracted. The transverse condition at either place is independent of the other prime, since that place splits in the other's ring class extension. Here its ideal in $F$ has a rational generator.

Require $u_{i0}$ to have zero finite localization at the new place $j$ for every $i\ne0$. When restricted to this place, the two classes $u_{ij},u_{0j}$ agree, since they are pure transverse with the same singular coordinate. The difference $u_{ij}-u_{0j}-u_{i0}$ has zero singular part everywhere and lies in the negative old finite group. Its value at $j$ is zero, whereas $T$ has nonzero value. This proves an equality of global classes
$$
                       u_{ij}-u_{0j}=u_{i0}.                       \tag{2}
$$
The classes $u_{i0}$ are independent of one another and of $T$, by their singular coordinates at the different $\ell_i$.

## One lift at each initial prime gives an absolute coefficient

Let $x\in S_*$. Switch the residual finite condition at the single initial prime $\ell_i$ to the transverse condition. On the negative side the switched group is zero: the old line already maps onto the finite coordinate, the local relaxed image is a maximal isotropic line, and the strict kernel is zero. On the positive side $x$ is strict there. The two-step cyclic extension with additive character $\chi_i$ consequently admits a global lift of $x$ in its usual uniformizer-square Selmer group. In detail, at $\ell_i$ use the zero lift of the zero local class, at the split old and $p$-adic places use the split finite lift, and at the remaining good places use unramified lifts. The equation $dY_i=-\chi_i\cup x$ has a global solution by $\Sha^2(F,V)=0$. The finite-local correction for a positive $x$ pairs only with the negative switched group, by conjugation and Poitou–Tate; it can therefore be made globally. Take the resulting cochain $Y_i$ linearly in $x$. In rational cochains $\chi_i$ takes values in $\epsilon$, $x$ in $V$, and $Y_i$ in $V\epsilon$. These conventions follow by projection onto the conjugation eigenspaces over $F$, or by using the exactly anti-invariant parameter $(\sigma_i-\sigma_i^{-1})/2$ to order two. Representatives can be chosen zero on complex conjugation. The cochain on $F$ then extends with the displayed twisted action on $\mathbf Q$: the extension term $\chi_i(c)$ is zero and the chosen cochains can be averaged under the involution. The local coefficient for the corresponding lift has no ambiguity from a switched negative global class.

At the new prime $j$ we have $\chi_i=0$, $x=0$ locally, and the unramified value of $Y_i$ is a finite local $V$-cocycle. At every other place this global lift is a finite lift for computing the $\chi_i$ summand in the mixed obstruction paired against $u_{ij}$. In particular at $\ell_i$ its difference from zero is transverse, so it pairs to zero there. At $j$ the required local choice for the mixed lift of $x$ is zero. The entire coefficient is therefore
$$
            b_i^{ij}(x)=
        \operatorname{inv}_j e\bigl(Y_i|_j\cup u_{ij}|_j\bigr).      \tag{3}
$$
Here $e$ is the Weil pairing; the choice of order for the coordinate of $s$ above can be taken to be $\operatorname{inv} e(T\cup s)$. In this convention (3) is the negative of the finite coefficient of $Y_i$ measured in units of $T$ at $j$. In particular its nonzero scale is fixed once the value of $T$ there is prescribed.

## Governing cochains for the differences

Choose rational cocycles for $x$ and for the negative classes $t=u_{i0}$, the latter with values in $V\epsilon$. Their cup under $e$ has values in $M=\mu_p\epsilon$. It has zero cohomology class: over $F$ one of the two cocycles is locally zero at the possible transverse places, and elsewhere the finite local groups are isotropic. Brauer reciprocity over $F$ and restriction of degree two give the assertion over $\mathbf Q$. Choose cochains bilinearly on the indicated two spaces such that
$$
                           d f_{x,t}=e(x\cup t).
$$
Take the finite set $\Sigma$ to contain the fixed old places, $p$, the initial auxiliary primes, and all ramification in the finitely many governing cochains, including the single-prime lifts. We will arrange that the new ring class field split above $\Sigma$.

The same global and local solutions for the $\chi_j$ term can be used in the pairs $(i,j)$ and $(0,j)$. In particular $x$ is strict at *all* the initial primes; use zero there for this term. Thus subtraction and (2) replace the test by $t=u_{i0}$. If $dy=-\chi_j\cup x$ for a global cochain, then $e(y\cup t)-\chi_j\cup f_{x,t}$ is a two-cocycle over $F$. Applying reciprocity to this cocycle gives
$$
        b_j^{ij}(x)-b_j^{0j}(x)
          = \operatorname{inv}_j(\chi_j\cup f_{x,u_{i0}}).           \tag{4}
$$
Indeed at $\Sigma$ the character is zero and one may use the split local lift; outside $\Sigma,j$ the local expression is unramified. At $j$ the chosen local lift is zero. At this place $f_{x,t}$ is an unramified cocycle because both $x,t$ vanish there. Its value on the Frobenius over $F$ evaluates the right side up to one common nonzero factor by local Tate duality. The generator of $\chi_j$ can be oriented to fix this factor, retaining the fixed generators at the initial primes.

## A single Chebotarev choice

We give the independence argument since separating the pairs by different new primes would lose (1). Write $K_0=F\mathbf Q(E[p])$ and include the $p$th roots of generators of all prime ideals of $F$ over $\Sigma$ and their conjugates. Call the resulting field $K_1$. The generators exist because $F$ has class number one. Acting as complex conjugation on $K_1$ makes the square of Frobenius trivial there, so the chosen ideals split in the new degree-$p$ ring class field. This follows from the residue description of the ring class group: their generators are $p$th powers modulo the new inert prime. The base $K_0/\mathbf Q$ has degree prime to $p$. On $G_{K_0}$ the joint evaluations of $S$ and of the independent classes $T,u_{i0}$ fill the product of their respective spaces of linear maps to $V,V\epsilon$. To see this, restriction of cohomology is injective, each rational module is absolutely irreducible with scalar endomorphisms, and they are inequivalent: $F$ ramifies at $11$ while the division field is unramified there. The latter field contains the CM field, and its Cartan and conjugation give the absolute irreducibility of $V$. The image is a submodule of a semisimple isotypic direct sum; any missing copy would give a linear relation on the corresponding classes. This proves the assertion for ramified as well as finite global classes.

These evaluations remain free on $G_{K_1}$, and the independent $\chi_i$ can be prescribed there as well. In fact over $K_0$ the radical translations have scalar weight two, the $V$-translations weight one, the characters $\chi_i$ weight zero. Use a scalar $s$ in the CM division group fixing $F$ with $1,s,s^2$ all distinct. The joint characters $\chi_i$ are independent by their different ramified places; restriction to the prime-to-$p$ degree base is injective. The cyclotomic translation for $\mu_{p^2}$ also has weight zero, but its rational conjugation is trivial whereas the $\chi_i$ transform by $\epsilon$. Thus it remains independently prescribable. This gives $p\parallel\ell_j+1$ as well as the desired prime-to-$p$ conditions. The same argument with the previously constructed finite data chooses the initial primes with common row $L$ and with nonzero $T$-row.

On $G_{K_1}$ first choose $h$ such that $hc$ with $c$ complex conjugation has the required positive Frobenius row $L'$, a fixed nonzero value on the negative twist $T$, zero on all $u_{i0}$, and zero on the $\chi_i$. Choose evaluations in the fixed Frobenius lines of the indicated rational modules so that for $x\in S_*$ the rational cocycle itself vanishes at $hc$. Write $\gamma=hc$. Its square represents Frobenius over $F$. Multiplication by commutators of elements of $G_{K_1}$ preserves all the abelian translation evaluations just specified.

For a cochain $df=k\cup l$ the change on such a commutator, with an inessential common sign determined by the convention, is $-k(h_1)l(h_2)+k(h_2)l(h_1)$ with the prescribed coefficient pairing. This follows by applying the cochain identity on $G_{K_1}$ where the coefficient actions are trivial. For the $Y_i$ take $h_1$ with one $\chi_i$ value nonzero and *all* point and Selmer evaluations zero, and $h_2$ with its desired $x$-evaluation and all remaining evaluations zero. These commutators independently change the prescribed entries of $Y_i(\gamma)$ without changing any $f_{x,t}(\gamma)$. On passing to $\gamma^2$ the increments in the $c$-fixed line of $V\epsilon$ are doubled, so (3) realizes arbitrary functionals. For $f_{x,u_{i0}}$ take two translations supported on one chosen $x$ basis coordinate and one chosen $u_{i0}$ coordinate, both with all $\chi$ values zero. Perfection of $e$ gives any chosen entry without changing the $Y_i$. The coefficient $M$ is fixed by $c$, so the Frobenius over $F$ again doubles this increment. Formula (4) now realizes the remaining independent entries. Products of these commutators add the increments, since every degree-one cocycle is zero on each of them. Chebotarev in a finite common quotient, choosing a place above each prime, gives (1) on a positive-density set for each prescribed table.

## The liftable classes of the mixed quotients

Choose independent $\phi,\theta\in S_*^\vee$. Label the initial primes by $i\in\mathbf F_p$. Prescribe $b_i^{ij}=\phi$ and $b_j^{ij}-b_j^{0j}=i\theta$. At most one of the $p$ forms $b_j^{0j}+i\theta$ lies on the line spanned by $\phi$. For every other $i$ and every $a\ne0$ the obstruction $b_j^{ij}-a b_i^{ij}$ is nonzero. As a consequence when $\dim S=4$ the positive part of the liftable residual group has dimension one for each slope. The negative part is zero.

For the last assertion one needs duality at the second level. Over $F$, the dual of the trace kernel $H$ is the quotient of $\operatorname{Res}E$ by diagonal $E$. The map $\sigma-1$ induces an isomorphism of this quotient onto $H$: in split coordinates a tuple of sum zero has successive primitives unique modulo the diagonal. This isomorphism commutes with the cyclic action. The dual of $\sigma-1$ is $\sigma^{-1}-1$, which is an associate of $\sigma-1$. At its square use the isogeny Weil pairing, composing on the dual side with the inverse of the preceding isomorphism. It is perfect on $H[z^2]$, preserves the ordinary local Kummer annihilators and pairs the bottom $H[z]$ perfectly with the quotient identified by $z$ with $H[z]$. The descended residual pairing is a nonzero scalar multiple of the usual pairing on $V$, since $\operatorname{End}_{G_F}V=\mathbf F_p$. These assertions only require the $F$-linear identification. If the test $u_{ij}$ lifted to a global second-level Selmer class, its pairing with every obstruction in (1) would vanish: pair the chosen global lift of $x$ with the global lift of $u_{ij}$, sum by reciprocity, and subtract the pairings of the finite local lifts, which are zero at every place. The remaining sum is precisely the obstruction using the bottom-to-quotient residual pairing. Its nonzero value rules out the negative line.

In dimension four the $\mathbf Z_p[\zeta_p]$-corank of the full Selmer group of each of these mixed trace kernels is at most one. Indeed there is no rational $z$-torsion, and the divisible part contributes its corank many independent residual classes liftable to every order. Any nontorsion point on the mixed trace kernel would therefore also give finiteness of its full usual $p$-primary Tate–Shafarevich group. These conclusions concern the indicated auxiliary quotients. The cubic Heegner vectors of the preceding calculation, if their one-prime terms vanish, still have to occupy their allowed lines; (1) does not assert that they do.

## 补证：Many true mixed traces and the original residual group

完整补证原稿见 [来源笔记](../notes/2026-12-10-long-kummer-orbits-and-nonzero-heegner-traces-in-many-mixed-prime-degree-fields.md)。以下保留全部证明正文。

# Long Kummer orbits and nonzero Heegner traces in many mixed prime-degree fields

Let $E:y^2=x^3+225$, let $F=\mathbf Q(\sqrt{-11})$, and use the CM points on the fixed nonsplit-at-two modular curve of [the single-orbit construction](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Write $S=\operatorname{Sel}_p(E/\mathbf Q)$, $V=E[p]$. Retain the shifted prime pairs $(\ell_i,p)$ of [the nonzero middle derivative](../notes/2026-12-10-a-nonzero-middle-cyclic-derivative-and-the-simultaneous-lattice-of-the-prime-order-heegner-traces.md), with nonzero positive Mordell–Weil localization row and locally primitive negative-twist generator $T$ at $\ell_i$. There are two distinct such initial conductors for each of infinitely many distinct $p$: by [the many-conductors estimate](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md) each retained fiber has a power-growing number, still after the exceptional deletions in the two Heegner estimates. Take the fixed progression ensuring inertness in $F$ and in $\mathbf Q(\sqrt{-3})$. The exclusions from the nonzero horizontal coefficient and the fixed twist reduction are $o(X/\log X)$ for $\ell_i\le X$. Denote the two initial primes by $i=0,1$.

Write $D_i/F$ for the degree-$p$ ring class field of conductor $\ell_i$, $R_i\in E(D_i)$ for the actual traced Heegner point, and $b_i$ for its order in the uniformizer of the norm-zero Mordell–Weil lattice. Thus $b_i<(p-1)/2$. For a new auxiliary prime $\ell_j$ with $p\parallel\ell_j+1$ write $U_{ij}\in E(D_iD_j)$ for the full prime-to-$p$ trace of the conductor-$\ell_i\ell_j$ point. For each $a\in\mathbf F_p^\times$ let $R_{ij,a}$ be its trace to the cyclic degree-$p$ field fixed by $\sigma_i\sigma_j^a$. The two coordinate norms vanish.

Let $b_{ij,a}$ be the uniformizer order of the actual mixed trace in its own norm-zero lattice, taking value $\infty$ for a torsion point. There are infinitely many choices of $\ell_j$ for which, simultaneously at both initial primes,
$$
       \#\{a\in\mathbf F_p^\times:0\le b_{ij,a}\le b_i+3\}
                                 \ \ge\ p-3-b_i.                       \tag{1}
$$
We can do this together with the first Bockstein prescriptions below. In particular, if $\dim S=4$, then for at least one of the two pairs and for *every* nontorsion slope in (1), the degree-$p$ trace kernel $H_a/F$ has Mordell–Weil rank one over $\mathcal O=\mathbf Z_p[\zeta_p]$ on its completed lattice and
$$
       \Sha(H_a/F)[p^\infty]\simeq(\mathcal O/(1-\zeta_p))^2 .      \tag{2}
$$
For the same pair the map from the original rational $\Sha(E/\mathbf Q)[p]$ to $\Sha(E/D_iD_j)[p]$ is zero. This identifies an actual common bicyclic field killing the entire original residual group. It does not bound the length of the divisible subgroup before restriction. The estimates here give no size bound on the new prime $j$ as $p$ varies.

## The low-order conditions at the given initial primes

We explain two details for using [the absolute and relative Bocksteins](../notes/2026-12-10-prescribing-the-absolute-and-relative-first-bocksteins-on-the-mixed-heegner-conductors.md) with the given, rather than freely prescribed, initial primes. Their residual positive rows $L_i$ can differ. Choose a new row $L'$ independent on the rational Mordell–Weil group of each $L_i$. There are at most two forbidden lines in its two-dimensional dual. Extend to $S$ linearly. Write $S_i=\ker L_i\cap\ker L'$ and $S_*=\ker L_0\cap\ker L_1\cap\ker L'$. If $\dim S=4$, each $S_i$ has dimension two, and $S_*$ contains a nonzero $x_*$. In the proof of the prescription theorem choose the single-prime lifts $Y_i(x)$ on the entire $S_i$ for the absolute row $b_i^{ij}$; use $S_*$ for the relative row $b_j^{1j}-b_j^{0j}$. The governing-cochain calculation is unchanged: the commutator with a single nonzero $\chi_i$ selects just this $i$, and the $x$-evaluation can be prescribed on $S_i$ by extending linearly to $S$. Choose both absolute rows nonzero on $S_i$ and zero at $x_*$. Give the difference of the other two rows value one at $x_*$. For at least one of $i=0,1$ the two rows on $S_i$ are then independent, including when the three original rows were independent on the full $S$.

The fixed initial fields are unramified at $p$, and need not split there. For each cyclic trace kernel the local abelian scheme has good reduction at $p$: over the unramified splitting ring it is the sum-zero product of copies of the good elliptic scheme. Its finite flat uniformizer kernel is the diagonal $E[p]$, by this same faithfully flat descent. Thus the residual finite condition is the flat cohomology of $E[p]$ over the ring of integers, by properness and the vanishing of first cohomology there for an abelian scheme (Lang's theorem on the residue field and Hensel lifting). The finite condition lifts to the second-level Kummer image by using the same local points. In the absolute coefficient computation we choose the *new* field split at $p$. Its term in the two-step representation is locally zero. The local extension attached to $\chi_j-a\chi_i$ for $a\ne0$ is the one attached to $\chi_i$ with generator scaled by $-a$. The cyclic permutation of embeddings realizes this as an isomorphism of unramified integral trace kernels, inducing the corresponding linear change on the two-step extension. Using the parameter $(\sigma-\sigma^{-1})/2$, the substitution of an exponent $b$ has linear term $b$ and no quadratic term in that parameter. Equivalently, in the permutation lattice with augmentation generator this same change of embedding is an integral unit times the change of basis; after normalization on the top, its action on the bottom is multiplication by $b$. Any change of section by a scalar multiple of the residual cocycle is finite. Hence the scaled $\chi_i$ finite lift and the split $\chi_j$ lift give the required local choices for (3) and (4) of the prescription theorem. At the fixed bad places the residual local $H^1(F_v,V)$ vanishes for all sufficiently large $p$: the fixed-field rational torsion is bounded at $v\nmid p$, and local duality and the Euler characteristic give the assertion for $V$. The two-step cohomology there consequently vanishes as well. All other local and global arguments apply to the fixed initial fields. In particular the new field may be required to split at all places in the finite set of the governing cochains, including all places above $p$, $11$, and the old conductors.

## The cyclic Kummer module

Use the full norm-zero lattice $A_i=\ker N_i$ on $M_i=E(D_i)\otimes\mathbf Z_p$. There is no $p$-torsion, and $A_i\cap pM_i=pA_i$ by the norm equation and torsion-freeness. The submodule $W_i$ generated by the conjugates of $R_i$ in $E(D_i)/p$ is consequently a single module
$$
           W_i\simeq\mathbf F_p[z_i]/(z_i^{t_i}),\qquad
                   z_i=\sigma_i-1,\qquad t_i=p-1-b_i .             \tag{3}
$$
Indeed $A_i$ is a free module over the local cyclotomic integer ring, $p$ has uniformizer order $p-1$, and $R_i$ has precisely the indicated content. We use the conjugation-centered choice of $R_i$; translation by the initial cyclic group does not change the submodule or any assertion (1).

Let $K_0=F\mathbf Q(E[p])$ and $B=K_0D_0D_1$. On $G_B$ the Kummer translations of $W_i$ fill $\operatorname{Hom}_{\mathbf F_p}(W_i,V)$. First work over $D_i$. Its residual division field has Galois image equal to that over $F$, because $K_0/F$ has degree prime to $p$. The latter image is absolutely irreducible with scalar endomorphisms, since $F$ is disjoint from the CM division field (it ramifies at $11$). Restriction on first cohomology to $K_0D_i$ is injective. Kummer injectivity and the isotypic module argument give all the asserted evaluations there. Passage to $B$ does not shrink them. The additional cyclic extension is acted on trivially by scalar automorphisms over $F$, while $V$ has scalar weight one; the division and ring class fields over $F$ are linearly disjoint. We only need this surjectivity for each $i$ separately.

All the previously prescribed low-order data lie in a finite extension whose Galois group over $K_0$ is nilpotent of class at most two. Indeed degree-one cocycles restrict to homomorphisms on $G_{K_0}$. The cochains $dY_i=-\chi_i\cup x$ and $df_{x,t}=e(x\cup t)$ have central commutators there by the displayed coboundary identities. Their joint extension therefore has this class bound. The radicals of generators imposed for splitting above the finite set, and the cyclotomic $p^2$ extension, are abelian over $K_0$; adjoining them preserves this bound. In particular all triple commutators in $G_{K_0}$ are invisible to the low-order prescriptions.

Take $s_i\in G_{K_0}$ acting as $\sigma_i$ on $D_i$ and trivially on the other initial field, and $h\in G_B$. On Kummer translations for $W_i$ the commutator $[s_i,h]$ acts by the difference of the contragredient cyclic action and identity, since $s_i$ fixes $V$. Thus
$$
               [s_i,[s_i,h]]
         \quad\text{ranges, on }W_i,\text{ over }
          (\sigma_i-1)^2\operatorname{Hom}(W_i,V).                 \tag{4}
$$
This follows directly by conjugating the action on division points: any affine translation in a lift of $s_i$ cancels in its commutator with a translation. On the other $W_{1-i}$ the same commutator acts trivially, because $s_i$ fixes its point classes and $V$. The space on the right of (4) evaluates surjectively on
$$
                        P_i=(\sigma_i-\sigma_i^{-1})^{t_i-3}R_i .
$$
Indeed after applying the dual of $(\sigma_i-1)^2$ this amounts to evaluating on a unit multiple of $z_i^{t_i-1}R_i$, nonzero by (3). Here $t_i\ge3$ on all large retained pairs.

Start with the rational Frobenius $\gamma$ in the prescription theorem, chosen to act on each $D_i$ as the fixed reflection, on $E[p]$ as complex conjugation, and as required on all low-order data. Multiplying $\gamma$ by the elements (4) does not change any such data. Its square is Frobenius over $F$ and fixes the initial $D_i$ and $V$. On $P_i$ the increment in its Kummer evaluation is $v+\eta_i c(v)$, where $v$ is the arbitrary translation value at $P_i$, $c$ acts on $V$ as complex conjugation, and $\eta_i=\pm1$ is the sign of $P_i$ under the reflection. This follows by expanding $(k\gamma)^2=k(\gamma k\gamma^{-1})\gamma^2$. The point $P_i$ has a definite sign because the generator in its definition is anti-invariant. Each sign occurs on a one-dimensional subspace of $V$, and $2$ is a unit. Hence we can make both evaluations nonzero, adjusting the two initial fields independently. Chebotarev in the combined finite extension realizes these conditions on infinitely many rational primes $j$. At the chosen place above each such prime the points have good reduction and trivial residual torsion action over $F$. Their nonzero unramified Kummer evaluations give nonzero classes of the actual reductions of $P_0,P_1$ modulo $p$.

## Lower bound for the support of the full mixed Heegner point

Let $\mathcal A_i$ be the nonzero slopes in the characteristic-zero cyclic decomposition of $U_{ij}$, and put $s=|\mathcal A_i|$. The two coordinate norms are zero. Over $\mathbf Q$, a component on a nonaxis line is detected by the cyclic trace to the corresponding degree-$p$ field, since the trace is $p$ on the invariants. Therefore
$$
               \prod_{a\in\mathcal A_i}(\sigma_i\sigma_j^a-1)U_{ij}=0
                              \quad\text{modulo torsion}.           \tag{5}
$$
There is no $p$-torsion in $E(D_iD_j)$, by disjointness from its prime-to-$p$-degree residual division field over $F$. We may reduce (5) modulo $p$ at the chosen place over $\ell_j$. The point $U_{ij}$ and all its $\sigma_i$ translates reduce to $g_j\operatorname{Fr}_{\ell_j}R_i$ and its corresponding translates of the lower neighbor, as in [the two-prime reduction](../notes/2026-12-10-the-divided-trace-in-every-mixed-cyclic-field-of-a-two-prime-heegner-conductor.md). A fixed translate in the compatibility of the marking is harmless since we can use every translate of (5). The element $\sigma_j$ acts as inertia. The factor $g_j=(\ell_j+1)/p$ is a unit, and Frobenius induces an automorphism on the finite group of residue points. We deduce
$$
             \operatorname{red}_j(z_i^s\sigma_i^kR_i)=0
                  \quad\bmod p\qquad\text{for every integer }k.    \tag{6}
$$
Here we used the translates of the global identity separately: the place itself need not be fixed by $\sigma_i$. If $s\le t_i-3$, the polynomial $(\sigma_i-\sigma_i^{-1})^{t_i-3}$ belongs to the group-ring ideal $(z_i^s)$. Equation (6) would force the chosen nonzero reduction of $P_i$ to vanish. Thus $s\ge t_i-2$. The same reduction controls the uniformizer orders of the individual global traces. Work in the integral $p$-adic Mordell–Weil lattice of $D_iD_j$. The coordinate norm relations give the exact equality
$$
                    pU_{ij}=\sum_{a\in\mathbf F_p^\times}R_{ij,a}.
$$
Indeed it holds on every rational cyclic component and the lattice is torsion-free. Fix $1\le k\le t_i-3$. If at most $k$ slopes have order $b_{ij,a}<p-k$, choose a set $\mathcal B$ of $k$ slopes containing all of them. Write $P=\prod_{a\in\mathcal B}(\sigma_i\sigma_j^a-1)$. On a selected component $P=0$. On any other nonaxis component each factor acts, in its own cyclic ring, by an associate of the uniformizer, since the two directions are different modulo $p$. Thus on such a component $P R_{ij,a}/p$ is integral and has order at least one: $b_{ij,a}+k-(p-1)\ge1$. A point in the uniformizer times its own cyclic lattice reduces to zero at $j$, where the cyclic action is entirely through inertia. The equality for $pU_{ij}$ now gives $\operatorname{red}_j(PU_{ij})=0$ modulo $p$, as well as the same assertion on every $\sigma_i$-translate. Using inertia again gives (6) with $k$ in place of $s$, an impossibility. There are consequently at least $k+1$ slopes with $b_{ij,a}<p-k$. At $k=t_i-3$ this is precisely (1). In particular the upper bound for the actual index does not grow with the new conductor.

## Finite groups and capitulation in the dimension-four case

For the pair whose two forms on $S_i$ are independent, every slope has nonzero obstruction, and the residual Selmer group of its trace kernel has two positive dimensions and one negative. Exactly one positive dimension and zero negative dimensions can lift to second order by the second-level duality of the prescription theorem. On each slope in (1) the actual point gives a nontorsion $\mathcal O$-line. Since $H_a(F)[z]=0$, the $z^h$-Selmer groups identify with the $z^h$-torsion of the full Selmer group. Its divisible part contributes one liftable residual dimension per unit of $\mathcal O$-corank, so the corank and Mordell–Weil rank are exactly one. The finite part contributes two independent residual classes; neither can arise by multiplication by $z$ from another finite class of order $z^2$, because the divisible line already fills the sole liftable dimension. The Kummer exact sequence now gives (2). Under conjugation the finite group has one dimension of either sign, as the Kummer line is positive.

For clarity, take a primitive generator of the completed norm-zero Mordell–Weil lattice for such a slope. Its $z$-Kummer line in $H^1(F,V)$ lies in $S_i$ and equals the kernel of $b_j^{ij}-a b_i^{ij}$ there. Its image in the original rational $\Sha[p]$ is nonzero, since $S_i$ meets the rational Mordell–Weil subspace trivially. Over $D_a$ this class is the Kummer class on $E$ of the ordinary first derivative of that generator, by the cyclic coordinate formula in the mixed calculation. Its image in $\Sha(E/D_a)[p]$ is consequently zero. For two different slopes the kernel lines in $S_i$ are distinct, by independence of the forms; they stay distinct in the original residual group because $S_i$ identifies with that group. For all the large retained $p$, (1) gives at least two such slopes. They are subfields of the same $D_iD_j$, so restriction there kills the two-dimensional original group. This argument uses primitive generators of the proved rank-one lattices; it requires no assertion that the Heegner points themselves generate them.