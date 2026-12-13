# R3301 — One integer at each split prime reads all usual primary lengths to the full first invariant factor of the reduction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md)。以下保留全部证明正文。

# One integer at each split prime reads all usual primary lengths to the full first invariant factor of the reduction

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and take independent rational points $P,Q$. Discard a fixed finite set of study primes containing the small, bad, period, point-index and comparison exceptions below. Take a good split rational prime $q$ and write the finite reduction group as
$$
           E(\mathbf F_q)\simeq C_{m_0}\times C_{m_1},\qquad m_0\mid m_1 .
$$
Write $m$ for the part of $m_0$ supported at retained primes. Let $F(x)$ be the even modular symbol of $E$ at the path from $x$ to infinity with a fixed nonzero integral normalization, periodic of period one. Such a normalization exists by the rational modular symbol theorem and finite generation of the relative symbol module. For any generator $g$ of $\mathbf F_q^\times$ form the single rational integer
$$
  H_q=\sum_{j=0}^{q-2}\binom j2\,F\left(\frac{g^j\bmod q}{q}\right).
$$
Set
$$
  D_q=m/\gcd(m,H_q),\qquad
  B_q=[E(\mathbf F_q):mE(\mathbf F_q)+\langle\bar P,\bar Q\rangle] .
$$
Let $t_p$ denote $\ell_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$ if finite and $+\infty$ otherwise. Then
$$
          v_p D_q=(v_p m-t_p-2v_p B_q)_+
                     \qquad\text{for every retained }p.                 \tag{1}
$$
In particular $D_q$ is independent of $g$. Every prime divisor of $D_q$ certifies finiteness of the original entire usual primary, **including** cases with nonzero finite group and cases where the two points fail to span modulo $p$. Conversely every retained prime of finite primary occurs to arbitrarily high exponent in $D_q$ on positive-density sets for each prescribed exponent. The first invariant factor and $H_q$ alone suffice to calculate $D_q$.

At a single prime this refines the [residual transfer at identity Frobenius](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md) in a different direction from the [quadratic moments on the regular pencil](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). In the regular pencil the two local Euler factors are units. In (1) both places have Frobenius **identity** to the full study depth, and both singular factors must be divided out. The [two distinct inert places](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) have two independent inertia variables. Here the same variable is used twice and the answer is a single classical modular symbol integer at a rational prime conductor.

## Passing to one cyclic ray

Fix $p^a\mid m$, $a\ge1$, and take $n=p^a$. As $E[n]\subset E(\mathbf F_q)$ one has $q\equiv1\bmod n$ by the Weil pairing, and both scalars of Frobenius on the CM Tate lines at $\mathfrak q,\bar{\mathfrak q}$ are $1\bmod n$. Use the integer ring $O$ of a sufficiently large finite unramified coefficient extension at $p$ and one CM line $T$, as in the [compact comparison](../notes/2026-12-12-the-exact-change-of-the-original-compact-torsion-length-at-a-complementary-pair-of-cm-places.md). Put
$$
   R=O[C_n],\quad \sigma\text{ a generator},\quad X=\sigma-1,\quad
   \nu=\sum_{i=0}^{n-1}\sigma^i,\qquad A=R/(\nu).
$$
Use any cyclic quotient of the ray class group at $q\mathcal O_K$ which is surjective on **each** inertia group. The base change of the order-$n$ Dirichlet quotient is an example. Write $\Theta$ for the actual CM element, with both Euler factors omitted, whose nontrivial character values give the primitive $L(1,\psi\eta)/\Omega$ in the common CM marking. We use the [integral partial value normalization](../notes/2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md) and the [full tame cofactor identity](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md) with the usual study row. These give the determinant ideal of the global Selmer complex unrestricted at both places over $q$. Group inversion and changes of a fixed marking by integral units are harmless. Equivalently one can work throughout in $A$, where every characteristic-zero character is ramified at both places. No condition on splitting of the study places in the tame extension is used.

At either place choose a tame inertia generator acting on the variable by $\sigma$ (up to inversion), and a lift of arithmetic Frobenius with trivial projection to $C_n$. Such a lift exists by the inertia surjection. Changing it by inertia changes the chosen transverse complement but leaves the unramified evaluation of old classes unchanged. In the tame resolution over $A$ the local complex is
$$
       A\xrightarrow{(x,c)^t} A^2\xrightarrow{(-c,x)} A,
                     \quad x=\sigma^{\pm1}-1,\quad c=t_v-1,            \tag{2}
$$
where $t_v$ is the old Frobenius scalar. Indeed the Frobenius power on inertia is $q$, and its geometric sum becomes $1+((q-1)/n)\nu=1$ in $A$; the inverse convention gives the same identity, using an inverse exponent modulo $n$. This is the local calculation of the two-inert-place theorem with residue size $q$ here. The variable $x$ is regular in $A$, since all the nontrivial characters see a nonzero value and the ring is $O$-free. Also $n\in(x)$ and $n/x$ vanishes at augmentation modulo $n$, by the binomial expansion of $\nu$ in $x$ and oddness of $n$. Thus $c/x$ belongs to $A$ and has zero augmentation modulo $n$.

Take the subcomplex with all of degree zero and degree-one vector $(1,c/x)^t$. The quotient has free differential $x$ in degrees one and two. Imposing this at both places gives a complex $C_{\rm tr}$ with
$$
                       \Theta=U X^2\det C_{\rm tr}\quad\text{in }A,       \tag{3}
$$
for a unit $U$. Indeed the two local quotients are separate summands even though their variable is the same. The fiber is perfect of amplitude one and two: after residual reduction the local quotients have no degree zero and the degree-two localization map onto the two terminal terms is surjective by Poitou–Tate and vanishing of the global dual invariants. The square determinant follows from Euler characteristic zero, and the product of the two quotient determinants gives (3).

There is a homomorphism $A\to (O/n)[X]/X^3$ sending $\sigma$ to $1+X$: the first three coefficients of $\nu$ are $\binom n1,\binom n2,\binom n3$, all zero modulo $n$ since $p>3$. Therefore the constant and linear terms of $\Theta$ vanish modulo $n$, and its quadratic coefficient generates the augmented determinant ideal. This extraction does not cancel $X^2$ in a truncated ring.

## The two rows at one rational reduction

Write $D=O/n$. At $X=0$ in $D$, both local differentials (2) vanish and the chosen degree-one line is the inertia line with zero Frobenius coordinate. Let $N_0$ be the integral square matrix of the compact usual Selmer complex over $O$. As in the block calculation for the two inert places, the specialization of $C_{\rm tr}$ has square matrix, up to unit pairs,
$$
                   \begin{pmatrix}N_0\bmod n&B\\ C&L\end{pmatrix}
$$
with two new rows and columns. To see this, relax both places, adjoining the two singular local quotients with zero differential over $D$. In the cone presentation the two new columns give the connecting map to old degree two. Project next to the local quotients by the transverse subcomplexes; the terminal map is the identity on the two local degree-two terms, which cancel. On the integral kernel the rows of $C$ are the two unramified localizations, while the free projection of $B$ is the transpose of dual localization by local duality. This description is unaffected by adding a multiple of the inertia coordinate to a Frobenius coordinate. The block $L$ is immaterial.

The compact comparison gives nullity $2+\operatorname{corank}_{\mathbf Z_p}\Sha[p^\infty]$. If this exceeds two the determinant vanishes in $D$. Otherwise the free kernels on both sides are based by the projections of $P,Q$ up to an integral change of basis, and the product of the nonzero Smith factors of $N_0$ has valuation $t_p$. Expanding along the two zero columns and two zero rows in Smith bases gives this product times the two localization determinants up to a unit.

Both determinants have the same truncated valuation
$$
      d=\min\big(a,\, v_p[E(\mathbf F_q):nE(\mathbf F_q)
                                         +\langle\bar P,\bar Q\rangle]\big).
$$
Indeed the unramified Kummer map identifies $E(\mathbf F_q)/n$ with the full rank-two rational module $E[n]$ by evaluation on Frobenius, since that Frobenius is identity. The two localizations on the chosen CM line project this vector and its conjugate onto a single coordinate. At split $p$ this simply takes the two coordinates up to units. At inert $p$ the two coordinates are $z$ and $u\bar z$ for a fixed unit $u$; in the basis $1,\omega$ the determinant of this change is $u(\bar\omega-\omega)$, a unit. The same argument applies to the dual and at all depths. The index assertion now follows by Smith form. Thus in *every* such ray direction the quadratic coefficient has valuation truncated at $a$ equal to
$$
                              \min(a,t_p+2d).                          \tag{4}
$$

## The classical integer

Choose the Dirichlet direction and let $\sigma$ correspond to $g$. The group-ring modular symbol $\sum_j F(g^j/q)\sigma^j$ has value at every nontrivial character $\chi$ equal to a fixed period unit times $\tau(\chi)L(E,\chi^{-1},1)/\Omega$, with conventions possibly inverting all characters. This follows by summing the Fourier expansion along the vertical paths (first with a positive imaginary cutoff, then taking the cusp limit); the characters are even, so passage to the even symbol does not change the sum. The fixed ratio of the real and CM periods, including the rational normalization of $F$, is an algebraic unit at the retained places: the CM period lattice is homothetic to $\mathcal O_K$ and the rational real period is a fixed lattice multiple up to a rational scalar. The Gauss element $\sum_j\zeta_q^{g^j}\sigma^j$ is a unit over $O$ because its augmentation is $-1$. These character identities therefore identify the two elements up to a unit and possibly inversion in the torsion-free norm quotient $A$. They preserve the ideal of the quadratic term modulo $n$ since the lower terms vanish there. That term for the modular symbol is precisely $H_q$ modulo $n$. Taking $a=v_p m$ in (4) proves (1), since the $p$-primary index at this depth is the $p$-part of $B_q$.

Finally, for $t_p<\infty$ choose any $a>t_p$ and impose identity on $E[p^a]$ and a basis of the two Kummer translations of $P,Q$ modulo $p$. These conditions have positive density by the [full point translation argument](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md), unchanged over the higher division field by the central scalar $-1$ and restriction. Then $p^{a-t_p}\mid D_q$. Arbitrarily large prescribed exponents follow by increasing $a$. The formula still requires proving that the integers $D_q$ acquire infinitely many different prime factors.
