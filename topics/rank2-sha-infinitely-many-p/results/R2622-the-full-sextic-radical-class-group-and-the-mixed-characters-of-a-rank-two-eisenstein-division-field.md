# R2622 — The full sextic radical class group and the mixed characters of a rank-two Eisenstein division field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-sextic-radical-class-group-and-the-mixed-characters-of-a-rank-two-eisenstein-division-field.md)。以下保留全部证明正文。

# The full sextic radical class group and the mixed characters of a rank-two Eisenstein division field

Let $K=\mathbf Q(\sqrt{-3})$, let $0<c<1$, and let $p$ vary over all sufficiently large rational primes. Outside a set of prime density zero, the field
$$
    M_p=K\bigl(\sqrt[6]p,\ \sqrt[6]q:\ q\text{ prime},\ q\le c\log\log p\bigr)
$$
and all its intermediate number fields have **zero entire $p$-ideal class group**. The same holds simultaneously for any collection of positive rational radicands for which the total auxiliary prime support product, apart from fixed factors, is $\le(\log p)^{1-\varepsilon}$ with fixed $\varepsilon>0$. With $2,3$ included this is the maximal exponent-six anticyclotomic abelian extension of $K$ unramified outside the marked primes. The corresponding relative-density-one statement holds at either ordinary or supersingular primes of the rank-two $E:y^2=x^3+225$.

At ordinary $p$, take the quotient of the true residual division field obtained from the two individual order-six Teichmüller characters, and optionally adjoin all the small rational square roots with cutoff $c'\log\log p$, $c'<1/2$, together with any fixed multiquadratic field. For each auxiliary quadratic character, all nineteen distinct nontrivial axial, diagonal or antidiagonal entries vanish at the bottom. In particular the full unmarked two-axis subgroup with exponent dividing three, and the one with exponent dividing two, both have zero $p$-class group. The other sixteen possibilities all have order six before auxiliary twisting. They form four orbits under inversion and interchange of the two axes. Each such orbit contributes nothing or a single conjugate pair of groups of order $p$. Thus in the unmarked two-axis field the full $p$-class group is elementary abelian of even rank at most eight; the same bound applies separately to each marked summand. On an explicit positive-density subset, at least twenty-three of the thirty-five nontrivial unmarked positions vanish integrally on every wild division layer, and each remaining position has at most one generator over the wild group ring.

[R2602](R2602-the-whole-study-primary-ideal-class-group-vanishes-in-a-growing-quartic-radical-field-for-density-one-primes.md) treats fourth roots over the Gaussian field; its single imaginary quadratic subfield and rank-one reflection regulator do not describe a sextic reflection field. Here the sextic field has two proper subfields whose class groups must be removed, and its relative unit must be shown to have a genuinely growing height. We use [R2606](R2606-strict-primitive-class-number-bounds-in-the-original-split-and-inert-cm-division-fields.md) for one-sided primitive bounds and [R2618](R2618-a-square-root-logarithmic-saving-and-whole-cyclotomic-class-groups-over-growing-multiquadratic-fields.md) for the growing cyclotomic components.

## A cubic or sextic character over the Eisenstein field

For any positive integer $A$ on the permitted support put $P=\operatorname{rad}(A)$. Exponents in $A$ may be reduced modulo six. A primitive order-$d$ character of the resulting radical group, for $d=3$ or $6$, cuts out $N=K(t)$ with $t=\sqrt[d]A$ chosen positive, of degree $d$ over $K$. In fact the field of a Kummer character is the field of the corresponding single root. For reduced order three use a cubic root. Rational prime radicands are independent modulo sixth powers over $K$: a square root of a positive rational, if in $K$, is rational, and any cube root in $K$ of a positive rational gives its positive real cube root in $K$ after multiplication by a power of $\zeta_3$. This also proves the claimed degree count for the full radical field. Write $\xi$ for a faithful character. In both cases $N/\mathbf Q$ is dihedral, with complex conjugation $s$ acting by inversion on rotations. The irreducible representation $\rho_d=\operatorname{Ind}_K^{\mathbf Q}\xi$ has dimension two and is rational, since there are exactly two primitive characters of order $d$ and they are inverse to one another. Its Artin conductor is
$$
                       |\Delta_K|\,N\mathfrak f_\xi\ll P^2.                     \tag{1}
$$
At odd marked primes away from $2,3$ with nonzero local exponent modulo $d$, the Hecke conductor has tame exponent one at every prime of $K$ above the rational prime. All possibilities at $2,3$ have uniformly bounded conductor since the local Kummer quotient for fixed $d$ is finite. In particular $p$ in the support modulo $d$ makes the conductor in (1) divisible by $p^2$.

For an order-three character its reflection field can be taken to be $F_3=\mathbf Q(\sqrt[3]A)$, with one real and one pair of complex embeddings. It has prime degree three, so every generator of its rank-one free unit group generates the field. By bounding the discriminant of an integral unit generator by the archimedean sizes of its conjugates, its regulator satisfies $R_{F_3}\gg\log p$ whenever $p$ ramifies. The identity $\zeta_{F_3}/\zeta_{\mathbf Q}=L_K(s,\xi)$ and conductor-discriminant give
$$
                          h_{F_3}\ll P |L_K(1,\xi)|/R_{F_3}.                    \tag{2}
$$

For $d=6$, take $\zeta=\zeta_6$ and $r(t)=\zeta t$. The reflection $rs$ fixes $(1+\zeta)t$, since $(1+\zeta)/(1+\bar\zeta)=\zeta$. Its field
$$
       F=\mathbf Q((1+\zeta)t),\qquad ((1+\zeta)t)^6=-27 A
$$
is totally imaginary of degree six. Its unique quadratic subfield is $k_2=\mathbf Q(\sqrt{-3A})$ and its unique cubic subfield $k_3$ is isomorphic to $\mathbf Q(\sqrt[3]{A})$; the actual embedded cubic subfield is generated by $((1+\zeta)t)^2$. To check uniqueness, the subgroups of $\langle r,s\rangle$ containing $rs$ are generated by that reflection and a subgroup of the cyclic rotation group. The only proper intermediate orders besides the endpoints correspond to indices two and three. In particular $F=k_2 k_3$, its unit rank is two, and those of $k_2,k_3$ are zero and one. The permutation characters give
$$
       \frac{\zeta_F(s)\zeta_{\mathbf Q}(s)}
            {\zeta_{k_2}(s)\zeta_{k_3}(s)}
          =L_K(s,\xi),\qquad
        \frac{|\Delta_F|}{|\Delta_{k_2}\Delta_{k_3}|}=\operatorname{cond}(\rho_6).
                                                                                 \tag{3}
$$
Indeed on the six reflection cosets the permutation representation contains the trivial character, the quadratic character of $k_2$, and the two-dimensional order-three and order-six types, each once. The order-three type and the trivial character account for $\zeta_{k_3}$.

The relative norm-one units for $F/k_3$ have rank one. A nontorsion such unit $u$ generates $F$: it cannot belong to $k_2$, and if it belonged to $k_3$ its norm would be $u^2=1$. Thus $h(u)\gg\log p$ whenever $p$ occurs in the faithful conductor, since $|\Delta_F|\ge p^2$ by (3) and $\log|\operatorname{disc}(u)|\ll 1+h(u)$ in degree six. The relative log line is orthogonal to the embedded $k_3$ unit line with the appropriate fixed archimedean weights. To see this directly, a relative norm-one unit has absolute value one at the complex place over the real place of $k_3$ and opposite logarithms at the two complex places above the complex place of $k_3$. Embedded units have equal logarithms at the latter two places. The product of the old and relative unit lattices has bounded index, because the square of any unit is the product of its norm and its ratio over the nontrivial automorphism of $F/k_3$. Hence
$$
                             R_F/R_{k_3}\gg\log p.                               \tag{4}
$$

There is a bounded kernel for the class-group map
$$
             \operatorname{Cl}(k_2)\oplus\operatorname{Cl}(k_3)
                                \longrightarrow\operatorname{Cl}(F).            \tag{5}
$$
The intersection of the two images is zero. Indeed the norm of an extended ideal of $k_2$ down to $k_3$ is principal, since it extends its rational ideal norm; the analogous statement holds with $k_2,k_3$ interchanged. This follows by multiplying the restrictions of the embeddings in the common normal closure, because $k_2,k_3$ are linearly disjoint. Norm followed by extension on the individual images therefore shows that an element in their intersection is killed by both two and three. Each individual capitulation kernel is bounded: extension to the normal closure $N$ bounds it by $H^1(\operatorname{Gal}(N/k_j),\mathcal O_N^\times)$, via the generator cocycle. Its order is bounded in these fixed degrees. For example on the torsion-free unit quotient cohomology is killed by the group order and is a quotient of invariant classes modulo that integer via the multiplication sequence; the ranks and the number of roots of unity are bounded. This proves the claim even for the nonnormal cubic extension $F/k_2$.

Taking residues in (3) and using (4)–(5) gives the actual integer bound
$$
  \#\operatorname{coker}(5)\ll \frac{P\,|L_K(1,\xi)|}{\log p}                    \tag{6}
$$
when $p$ occurs. It matters that (6) concerns the cokernel: a quotient of raw class numbers alone could have a denominator.

## Uniformity over the marked supports

By the fixed-base $n=1$ zero-density estimate of [Thorner–Zaman, Theorem 1.2](https://arxiv.org/pdf/1906.07717), for $X/2<p\le X$, outside $O(\sqrt X)$ rational primes one has $|L_K(1,\xi)|\ll(\log\log X)^2$ simultaneously for the primitive characters above involving $p$. This is exactly the smoothed logarithm argument in R2602, now over the fixed Eisenstein field. Their conductor norms are $O(P^2)<X^3$. Each exceptional character identifies its unique large rational study prime in its conductor. If a lower-order constituent does not involve $p$, its bounded-degree discriminant is at most a fixed power of $\log p$, so its class number is $o(p)$ by Minkowski and ideal counting. Where it involves $p$, (2) kills the full $p$-class group of each cubic reflection field. The quadratic field $k_2$ has discriminant $O(P)$ and class number $O(\sqrt P\log(2P))<p$. Now (6) is $o(p)$ for $P\ll p(\log p)^{1-\varepsilon}$, and it kills the whole $\operatorname{Cl}(F)[p^\infty]$. The same argument handles both the old factors and the new prime even if its exponent is two, three, four or five rather than one.

After a faithful unramified scalar extension at $p$, the two primitive character components of $\operatorname{Cl}(N)[p^\infty]$ of order three or six are interchanged by the reflection of the corresponding $p$-free field. A nonzero element of either gives a nonzero invariant in their sum by adding its reflection. This contradicts prime-to-$p$ norm and extension descent from $F_3$ or $F$. The quadratic Kummer components descend to biquadratic fields over $\mathbf Q$, all of whose quadratic class numbers are $<p$. The trivial character comes from $K$ of class number one. Applying the integral idempotents in the full multi-radical extension proves the full $p$-class assertion, and norm on ideals gives it for any subfield. Every one of these fields consequently has trivial everywhere-unramified pro-$p$ tower. For the displayed $M_p$ the bound on the product of the auxiliaries is the ordinary prime number theorem.

For maximality, complex conjugation on $\mu_6$ is inversion, so the Kummer radical class for any anti-invariant character is conjugation-invariant in $K^\times/K^{\times6}$. If $\bar a/a=b^6$, positivity gives $N(b)=1$, and Hilbert 90 makes $a$ rational after multiplying by a sixth power. Outside the marked rational primes valuations are multiples of six; the finitely ramified primes of $K/\mathbf Q$ are included. Rational signs can be absorbed because $(\sqrt{-3})^6=-27$ and $3$ is marked. Thus all these fields are contained in the displayed radical compositum, and the converse follows from its Galois action and ramification.

There are also explicit large **everywhere-unramified genus extensions** inside the result. Restrict $p\equiv1\bmod6^4$ and take the marked primes $q_i$ consisting of $p$ and all $q\le c\log\log p$ congruent to $1\bmod6^4$. Put $M=K(\sqrt[6]{q_i}:i)$ and $B=K(\sqrt[6]{\prod_i q_i})$. All the marks are sixth powers in $\mathbf Q_2$ and $\mathbf Q_3$ by Hensel applied at $1$. At each marked prime the inertia axis maps isomorphically to the cyclic sextic sum quotient, while at other places there is no ramification. Thus $M/B$ is everywhere unramified with group $(\mathbf Z/6)^{n-1}$, where $n$ is the number of marks and $[B:\mathbf Q]=12$. On a relative-density-one subset of the displayed progression both $M$ and $B$ have zero whole $p$-class group. This exhibits simultaneously a growing prime-to-$p$ class group quotient at the bottom and absence of every $p$-class at the top.

## The actual two-axis order-six quotient of the Eisenstein CM curve

Now $p$ is ordinary for $E:y^2=x^3+225$, hence $p\equiv1\bmod6$ for the large primes in question. Denote the two original Teichmüller CM characters over $K$ by $\lambda,\bar\lambda$, put $h=(p-1)/6$, and let $J$ be the compositum of the fields of $\lambda^h$ and $\bar\lambda^h$. The independent ordinary inertia axes give precisely $(\mathbf Z/6)^2$ over $K$: on one study inertia the first character has order six and the second is trivial, and the roles reverse on the other. Take $H=K H_p$ where the auxiliary $H_p$ is the multiquadratic field of R2618 with cutoff $c'\log\log p$, $c'<1/2$, optionally multiplied by a fixed multiquadratic field. Its conductor is prime to large $p$. It is disjoint from $J$ over $K$ by the inertia axes. Write $D=\operatorname{Gal}(H/K)$, and label the characters of $JH/K$ by
$$
                 (a,b;\sigma)=\lambda^{ah}\bar\lambda^{bh}\sigma,
                 \qquad a,b\in\mathbf Z/6,\quad \sigma\in\widehat D .
$$
The character $\sigma$ extends to a quadratic Dirichlet character of conductor $f\le(\log p)^{c'+o(1)}$ because the auxiliary extension over $\mathbf Q$ is multiquadratic.

We verify the following conclusions simultaneously outside a relative-density-zero set of split primes.

1. If $(a,b)=(0,0)$, the character comes from a biquadratic field over $\mathbf Q$ of small discriminants and has zero $p$-class component. If exactly one coordinate is zero, the actual marked cyclic field has degree $d'=2,3$ or $6$ over $K$, and faithful conductor norm $\ll_E pf^2$. The study inertia order is at least two. The primitive regulator lower bound of R2606 is uniformly $\gg (\log p)^{\varphi(d')}$, by applying its height argument at the ramified study place. The strong ambiguous integer is therefore $<p^{\varphi(d')/2}$, since each of its faithful $L(1)$ values is $\ll_E(\log\log p)^2$ simultaneously and $f(\log\log p)^2/\log p=o(1)$. This also handles the case of a pure cubic study mark becoming order six after the quadratic twist. These totients are one or two, giving full vanishing on all ten nontrivial axial entries.
2. For $(a,a)$, the product $\lambda\bar\lambda$ is the residual cyclotomic character in Teichmüller form. These characters factor over $K$ through the actual compositum with $C_{p,6}$, and vanish by the growing-field theorem of R2618 (including $K$ in its fixed auxiliary field).
3. For $(a,-a)$ the character is anticyclotomic since complex conjugation exchanges the slots and fixes $\sigma=\sigma^{-1}$. Its inertia outside the study prime and the small marks is supported only at the fixed bad primes of $E$. The maximality of the sixth-root radical extension just proved puts its field inside the $p$-class-free range, without selecting a particular local-generator normalization for sixth reciprocity. This proves zero on the anti-diagonal. Among nontrivial entries the diagonal and anti-diagonal meet only at $(3,3)$, thus their union has nine entries. Together with the ten axial entries this is nineteen distinct ones. All order-two positions and all order-three positions of the unmarked $(\mathbf Z/6)^2$ are among them: the two nonzero cubic coordinate values $2,4$ are negatives of each other.
4. The other sixteen positions have order six, and every such character and its inverse have conductor norm $\ll_E p^2f^2$. Both study inertias are nontrivial. Repeating R2606 with fixed degree six and primitive rank two, the same true height lower bound, now with this two-sided conductor, makes the primitive strong ambiguous integer at most
$$
                    C_E\,p^2 f^2(\log\log p)^4/(\log p)^2<p^2 .
$$
Thus each inverse pair has total $p$-class length at most one. Swapping the two coordinates preserves $\sigma$ and matches the class components by complex conjugation. On the sixteen mixed positions swapping agrees with neither the identity nor inversion, by exclusion of the diagonal and anti-diagonal. Their orbits under swapping and inversion therefore have four positions each. Any nonzero orbit consists of exactly two conjugate components, both of order $p$. Combining the integral tame decomposition gives the claimed exponent and even-rank bound, also separately for each auxiliary character.

In particular at least $19+8=27$ of the thirty-five nontrivial unmarked positions vanish in the entire bottom $p$-class group. On the higher fields $JH K(E[p^m])$, all the two-sided-ramified characters above inherit their integral vanishings, and any of their surviving characters has at most one wild generator. In fact a residual equivariant unramified quotient descends by tame global inflation–restriction. Nontrivial local study decomposition action kills its local homomorphism at both places (the target of unramified local restriction has trivial conjugation action). Away from $p$ all inertia is prime to $p$. Restriction downstairs to the field of the character embeds the quotient space into its unramified $p$-class characters. This is the local descent of R2606 and R2618 applied to the actual sextic fields.

## A fixed ray condition for the opposite study place

For the additional assertion omit the auxiliary character, i.e. take $\sigma=1$. Put $\omega=\zeta_3$ and write $p=\pi\bar\pi$ with Eisenstein generator $\pi=a+b\omega$. Impose the fixed ray progressions
$$
                        \pi\equiv4+15\omega\bmod36\mathcal O_K.
$$
The residue is coprime to the modulus since its norm is $181$. The ray class prime theorem supplies a positive-density set of degree-one prime ideals, and hence of underlying rational primes (one may allow the conjugate ray also). It gives $p\equiv1\bmod36$, $b$ odd, and $T=2a-b\equiv5\bmod12$. In particular $6\mid h$, so the factor in $\mu_6$ by which the CM Frobenius generator can differ from a chosen generator disappears upon raising it to $h$. At the opposite study place the value of the unramified CM slot raised to $h$ is the sextic symbol $(\bar\pi/\pi)_6$ (or its inverse), by the local unit-root Frobenius value.

Its quadratic and cubic parts are
$$
                 (\bar\pi/\pi)_2=-1,\qquad(\bar\pi/\pi)_3=1.                     \tag{7}
$$
For the first, $\bar\pi\equiv T\bmod\pi$, and $p\equiv1\bmod4$, so $(T/p)=(p/|T|)$, including a negative $T$. Since $4p=T^2+3b^2$, $T$ is odd, prime to $3b$, and $p$ is prime, the latter symbol is $(3/|T|)=(3/T)=-1$ by the quadratic character modulo $12$. For the cubic part $\pi,\bar\pi$ have compatible primary representatives modulo $3$; replacing by negatives if using the other primary convention makes no change to the cubic symbol. Eisenstein cubic reciprocity gives $(\bar\pi/\pi)_3=(\pi/\bar\pi)_3$, while conjugation inverts this cube root of unity. It must be one. Thus the sextic value is $-1$.

The three odd powers $a=1,3,5$ on **each** pure axis are consequently nontrivial also on the opposite study decomposition group, so all six have zero entire $p$-class component on every wild layer. For $a=2,4$ the opposite Frobenius is trivial. The downstairs $p$-class component is zero and the single locally trivial study place can supply at most one wild generator, since $H^1(\mathbf Q_p,\mathbf F_p)/H^1_{\rm ur}$ is one-dimensional. The previously counted two-sided entries contribute at least $9+8=17$ further integral vanishings. We obtain at least $23$ vanishing nontrivial tame components throughout the original wild tower, with at most one generator in each remaining nontrivial component. Intersecting the ray progression with the density-one exceptions discarded above preserves its positive density.

The unshifted isogeny character of this fixed rank-two curve has order $p-1$. These estimates address finite character quotients of the genuine tower and do not yet bound its original usual Tate–Shafarevich group at infinitely many study primes.
