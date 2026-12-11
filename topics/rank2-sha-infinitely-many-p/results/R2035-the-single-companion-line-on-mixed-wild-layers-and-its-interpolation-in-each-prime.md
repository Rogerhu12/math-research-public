# R2035 — The single companion line on mixed wild layers and its interpolation in each prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md)。以下保留全部证明正文。

# The single companion line on mixed wild layers and its interpolation in each prime

Let $A,B,C$ denote the curves of coefficients $225,2025,25$, $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$. Keep the actual two systems of [the wild companion quotient](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md), using the old normalizers throughout. Let $I$ be a nonempty finite set of distinct sufficiently large inert primes $q$. Take an odd integer $n_q\ge1$ for each. Put
$$
       L=\prod_{q\in I} L_{q,n_q},\qquad G={\rm Gal}(L/K),
                \qquad M=|G|=\prod_q q^{n_q},
$$
where the product of fields means compositum of the degree $q^{n_q}$ anticyclotomic layers. Use a character $\eta$ of exact order $M$. Write $D(L)_\eta$ for the arithmetic $\eta$-eigenspace on $D(L)\otimes_{\mathcal O_K}K(\mu_M)$. The tensor uses the geometric CM action on the points and the chosen embedding of $K$.

Take the compatible cyclic path of length $n_q+1$ at each $q$, commuting the isogenies of different prime degrees. Take the full old sum divided by six and sum over **every** local tame subgroup, of order $q+1$ at $q$. This gives actual $B$ points $U_I,U'_I$ up to fixed denominators and torsion, from sources $C,A$ respectively. Use $Y[\eta]=\sum_{g\in G}\eta(g)^{-1}gY$. The ring class group is the old torus times the product of all auxiliary tori modulo the diagonal six units. Projecting each factor to its own wild quotient gives exactly $G$. In particular one must specify the separate factors, since another prime in $I$ could divide a tame order.

We prove
$$
 U'_I[\eta]\ne0\quad\Longrightarrow\quad
         \dim_{K(\mu_M)} B(L)_\eta=1,\qquad C(L)_{\eta^{-1}}=0.    \tag{1}
$$
In this case write $U_I[\eta]=\theta(\eta)U'_I[\eta]$. Then $\theta(\eta)\in K(\mu_M)$ and
$$
                  |\theta(\eta)|^2
                    =D_0\,\frac{L(\psi_A\eta,1)}{L(\psi_C\eta,1)},
                \qquad L(\psi_C\eta,1)L'(\bar\psi_B\eta,1)\ne0.    \tag{2}
$$
The constant is the same as in the wild quotient. For a new sufficiently large inert prime $p\notin I$, the values at $\eta\chi$ obtained by adding an odd $p$-layer interpolate by a quotient of bounded series regular at augmentation, with value $\theta(\eta)$ there. A precise version including continuation through exceptional specializations is given in Section 4.

## 1. An auxiliary residual field independent of the layers

For the proof of (1) choose a new prime $\ell\equiv-1\bmod{6M}$ as large as needed for these **fixed** fields and points. This is possible by Dirichlet. Fix a residue embedding of the integer ring of $K(\mu_M)$ into $k=\mathbf F_{\ell^2}$ modulo a prime over $\ell$. More precisely the residue map has image $k$, since the Frobenius on the indicated roots of unity is inversion and $\ell$ is inert in $K$. Conjugation on these coefficients becomes $a\mapsto\bar a=a^\ell$. The CM modules $D[\ell]$, $D=B,C$, are $k$-lines. Projections to the indicated character spaces are integral at $\ell$. A fixed finite independent list of point classes stays independent in the Kummer space modulo $\ell$ after finitely many exclusions: use a free basis up to fixed index in the finitely generated point group over $\mathcal O_K$, clear denominators and retain a nonzero minor. In particular $U'_I[\eta]$ remains nonzero.

Complex conjugation $c$ acts semilinearly on the cohomology and preserves each of the two character spaces, because it inverts $G$ and inverts the character values. For any nonzero class $x$ in one of them, at least one of $(x+cx)/2,\ \lambda(x-cx)/2$ is nonzero and invariant. A nonzero localization of this invariant class detects $x$ at a place fixed by $c$.

We describe the simultaneous prime selection. At a new rational prime $r$ choose Frobenius equal to $c$ on
$$
                      H=L H_{90}\big(B[\ell],C[\ell],\mu_{120\ell}\big).
$$
This extension is abelian of order prime to $\ell$ over $K$ for the chosen large $\ell$, by CM and the order of the finite factors. We can prescribe the resulting place so that it is fixed by $c$ on $L$, $r$ is inert in $K$, $r\equiv-1\bmod120\ell$, and $u=\sqrt[3]3$ reduces into $\mathbf F_r$ there. The prime of $K$ splits completely in $L$. At the chosen place of $L$, the finite coordinate is evaluation at the square of the selected lift of rational Frobenius. It can be prescribed arbitrarily in the positive $c$-line for each of a list of independent $c$-fixed classes of the same curve. This can be done simultaneously for both curves.

Here is the justification of that freedom. Restriction of the classes to $G_H$ is injective by the prime-to-$\ell$ assertion, and the restrictions are homomorphisms into the respective torsion modules. Their joint image is stable under $G_L$. Its action contains all common nonzero $k$-scalars by choosing generators of principal ideals congruent to one at the fixed CM and ring class conductors and arbitrary nonzero residues at $\ell$. The ideal Artin actions on both torsion modules then have these same residues, using the common CM type. The two characters of $G_L$ are distinct, since their ratio is the nontrivial cubic twist of $K(\sqrt[3]3)/K$ and $3\nmid [L:K]$. The joint image is therefore a $k$-subspace split into its two types, by applying the linear projectors of an element separating the two scalar values. It is full in each type since a proper subspace would give a linear relation on the restrictions. Thus varying the lift of $c$ by $G_H$ varies the square evaluations by the full $1+c$ image, as follows by composing with $c$ and using invariance of the classes. This gives precisely the indicated positive lines. Chebotarev in the finite Galois closure of the class fields cut out by these homomorphisms supplies new primes with the specified lifts, away from the ramification of the classes. This argument also applies to classes with allowed singularities at earlier auxiliaries.

## 2. Two actual derivatives suffice

Use the exchanged system from [the second source, Section 3](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md). Start with $U'_I$ on $B$. With an additional $r$-line take the exchanged target $C$ and apply $D_r=\sum_{a=0}^r a\sigma_r^a$. With further distinct $s$ of the same kind take target $B$ and $D_rD_s$. Write $x_r\in H^1(L,C[\ell])$ and $y_{rs}\in H^1(L,B[\ell])$ for their descents. The old and tame sums are unchanged. The descent holds because the new norms vanish, $\ell\mid r+1,s+1$, and the old, tame and new local groups generate the kernel over $L$. The generalized dihedral argument of [the alternating packet](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md) excludes $\ell$-torsion over all these ring class fields. At places of $L$ over the fixed support $I$ and the old bad primes the local $H^1$ is zero for sufficiently large $\ell$ by the fixed local groups, duality and the local Euler characteristic. The usual finite conditions away from this support and the new letters follow by the same unramified point argument as in the alternating packet. At $\ell$ one can also use that the ideal $(\ell)$ is principal in each order, so the entire ring class field splits there over $K$.

For the selected inertia lifts in the relative extension and the finite arithmetic Frobenius evaluations, the actual local comparison gives
$$
 \partial_r x_r[\eta^{-1}]=J_r a_r\big(U'_I[\eta]\big),\qquad
 \partial_s y_{rs}[\eta]=J_s^{-1} a_s\big(x_r[\eta^{-1}]\big),
                                                               \tag{3}
$$
and the second formula with $r,s$ exchanged. On the reductions $J_r=\tau_{\bar u^{-2}}{\rm Fr}_r$ and $J_r^{-1}=\tau_{\bar u^2}{\rm Fr}_r$, with $\tau_d(x,y)=(d^2x,d^3y)$. They are invertible and anti-CM on torsion, with $\bar u$ here denoting the reduction. Indeed the transported old and extra marks all reduce through Frobenius at the new inert quotient, and the conjugate fixed normalizers of the exchanged maps cancel under the transport. The two normalizing factors reading the singular and finite values are the identical $-[(r+1)/\ell]$ at $r$ and similarly at $s$. This is the calculation of the second source at each translate. Lifts of the wild components may be taken trivial on the old group and the new groups. Antilinearity gives the two inverse character labels in (3).

In a global pairing between two classes of the **same** character at a new letter all local summands over that letter are equal. Indeed transport by an element of $G$ multiplies both by the same character value or both by its inverse. Its CM norm is one and the Weil pairing has the CM adjoint. Thus the global contribution is $M$ times the selected one, a unit multiplier. Given a nonzero singular coordinate and a nonzero finite coordinate, one of the pairings of the former against the latter and its $\lambda$-multiple is nonzero, since these two finite coordinates span the full $\mathbf F_\ell$-plane.

Suppose first that a nonzero point in $C(L)_{\eta^{-1}}$ existed. Retain its nonzero reduction and a nonzero invariant projection as in Section 1. Choose $r$ giving nonzero finite values of this projection and of $U'_I[\eta]$. For the latter it suffices to prescribe a nonzero invariant projection. The first class in (3) then contradicts reciprocity against the selected $C$ class or its $\lambda$-multiple. This proves the second assertion of (1).

Suppose next that the dimension on $B$ were at least two. In the residual $\eta$-space choose a nonzero invariant projection of $U'_I[\eta]$, and another invariant point class $z$ independent of it over $k$. Such a class exists since the invariant pieces used in Section 1 span the space over $k$. Choose $r$ giving nonzero value on the first projection and zero on $z$. By (3), $x_r[\eta^{-1}]\ne0$. Choose fresh $s$ detecting this class and $z$ simultaneously by the two distinct types. Now $y_{rs}[\eta]$ has nonzero singular value at $s$. Its global pairing with $z$ or $[\lambda]z$ is nonzero there, and the other possible term above $r$ is zero by strictness of $z$. This is impossible. It proves (1).

## 3. Heights and the fixed conjugation phase

The complementary CM projection for the original source $C$ vanishes by the old component calculation of the alternating packet, since the total new degree is $1\bmod3$. For the source $A$, the complementary projection is carried by the exchanged cubic isomorphism to the other CM component of the corresponding character point on $C$, precisely as in [the split quotient, Section 2](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Conjugating the coefficient embedding converts that component to $C(L)_{\eta^{-1}}$, zero by (1). The two full periods therefore give the two point norms with exactly the normalizers of equation (5) of the wild quotient. The same Yuan–Zhang–Zhang calculation now has for each $q$ the common raw factor $q^{-(n_q+1)}$ computed there. The characters of the other inert towers are trivial on this local torus, being unramified and trivial on rational scalars. Each conductor exponent is even, so the individual root numbers are preserved. The old places and infinity are unchanged. This proves (2), including the nonvanishing from the denominator height.

There is a fixed $b\in K^\times$ with $b\bar b=1$ such that
$$
                     \overline{\theta(\eta)}=b\,\theta(\eta)      \tag{4}
$$
for all these characters and supports. Indeed the old $B$ map of the original system satisfies $Z_2^c(zJ)=b Z_2(z)$ up to fixed denominators, with $J=\operatorname{diag}(-1,1)$ on the basis $(-\lambda,1)$, as in [the first split coefficient, Section 1](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md). The same proof applies to the normalized exchanged $B$ map. Its conjugate after this basis change has the same torus character on differentials: conjugation inverts the weight, and the basis change inverts the torus modulo the center. At each old place the compact torus character line has multiplicity one. The resulting proportionality is by a CM scalar by composing the nonzero Jacobian quotient on one component with a right inverse up to isogeny. The cusp normalization removes the constants on the full old curve. Its scalar is one, since at the old CM point this normalized sum is $Q$ in the rational point space and $Q$ is rational of infinite order.

In fact $b=\bar m=-\xi/\bar\xi$ in the notation of [the original scalar, Section 4](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md). Pull the old maps from the first system back to their common target $C$ by writing $\widetilde Z_i=t_i^{-1}Z_i$ with the two real cubic isomorphisms $t_i$. In (4) of the alternating packet their summands are the same rational maps to $C$ multiplied by inverse cubic coefficients for $i=1,2$. The maps before these coefficients are rational on the full old curve: on sufficiently deep ordered level the changes of basis and finite subgroup quotients are defined by integral combinations of the marked sections, and the original map to $C$ is rational. All determinant components are retained. Thus $\widetilde Z_2=\widetilde Z_1^c$, and the right action of $J$ is rational too. Conjugating $\widetilde Z_1^c(zJ)=m\widetilde Z_1(z)$ gives $\widetilde Z_2^c(zJ)=\bar m\widetilde Z_2(z)$. Transport back and use $\bar\xi=-m\xi$. This determines the phase even if every first derivative under consideration vanishes.

At every new prime choose the compatible path of cyclic subgroups generated by the rational basis direction in the reference lattice, so it is preserved by complex conjugation. Then the two point sums satisfy $c U_I=b U_I,\ c U'_I=U'_I$ in the rational space. Another path gives the same class-group translate on both and leaves the quotient unchanged. The semilinear operation on the character point inverts both the character values and the group elements, keeping its $\eta$-space fixed. Applying this operation to $U_I[\eta]=\theta(\eta)U'_I[\eta]$ proves (4).

## 4. Varying one new wild prime with the old character retained

Suppose $U'_I[\eta]\ne0$, and let $p$ be as above. For every odd $n$ take the two systems with the extra $p^{n+1}$-path and the $p$-tame sum, retaining $[\eta]$ on the old factors. They are over $L L_{p,n}$ with coefficients extended at $p$ by $\mu_M$. The layers are disjoint from $L$ over $K$. The proof of the wild quotient, Sections 1–2, works over this fixed $L$. The full $p$-CM residual action contains a scalar different from one on the tower kernel by the same principal ideal argument, now also imposing one at the fixed conductor of $L$. All coefficients may be put in a fixed finite $p$-adic integer ring $\mathcal R$ containing the CM field and the character values, after clearing fixed denominators if needed. Write $\mathcal U,\mathcal U'$ for the resulting classes with coefficients $T_p B\otimes_{\mathcal O}\mathcal R[[T]]$ over $L$. The initial values are $-(p+1)U_I[\eta]$ and $-(p+1)U'_I[\eta]$ in Kummer classes. The second is nonzero in characteristic zero.

Take
$$
                         J_0=G_{L L_{p,\infty}(B[p^\infty])}.
$$
For each $\tau\in J_0$, evaluation on $\tau$ in a CM basis yields bounded scalar series $a_\tau,a'_\tau$ from the two classes, since this subgroup acts trivially on all the coefficients. These evaluations detect every nonzero specialization in characteristic zero. Indeed the quotient over $L$ is abelian by CM, and the representation at a finite character $\chi$ of the $p$-tower is $V_p B$ on the chosen CM line twisted by $\chi^{-1}$. There is an element of the quotient acting by a scalar unequal to one: one can take a nonidentity residual scalar since $\chi$ reduces to one. Thus first cohomology on the abelian quotient vanishes by the scalar argument and restriction is injective. The same applies at augmentation.

Choose $\tau$ with $a'_\tau(0)\ne0$. Every odd-layer character $\chi$ except finitely many satisfies $a'_\tau(\chi)\ne0$ by Weierstrass preparation. At each such character the actual projected point is nonzero by the common nonzero cyclotomic specialization factor of the wild quotient. Applying (1) at the enlarged support gives
$$
              \theta(\eta\chi)=a_\tau(\chi)/a'_\tau(\chi),
           \qquad \theta(\eta)=a_\tau(0)/a'_\tau(0).              \tag{5}
$$
The second equality uses the fixed old point relation. For every $\tau'\in J_0$ the identity
$a_{\tau'}a'_\tau=a'_{\tau'}a_\tau$ follows at the infinitely many indicated characters and hence as bounded series, again by Weierstrass preparation.

In particular if bounded series $D,E$ satisfy
$$
                        D(\chi)\theta(\eta\chi)=E(\chi)
$$
at infinitely many of the regular characters in (5), then $D a_{\tau'}=E a'_{\tau'}$ for **every** $\tau'$, by the same point relation and boundedness. The equality therefore holds also at augmentation and at every odd-layer character with nonzero actual denominator point, even if the original scalar readout vanishes there. This last observation uses injectivity on $J_0$ to select another evaluation when needed. The proof does not impose any assumption on the $p$-part of a Tate–Shafarevich group over the other tower or the index of its point.
