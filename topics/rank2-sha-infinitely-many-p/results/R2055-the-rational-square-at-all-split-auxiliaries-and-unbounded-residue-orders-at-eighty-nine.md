# R2055 — The rational square at all split auxiliaries and unbounded residue orders at eighty-nine

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-rational-square-at-all-split-auxiliaries-and-unbounded-residue-orders-at-eighty-nine.md)。以下保留全部证明正文。

# The rational square at all split auxiliaries and unbounded residue orders at eighty-nine

Write $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, and $A,B,C$ for the curves with coefficients $225,2025,25$. Use the primary marking $\mathfrak s=(\pi)$, $\delta,\alpha_D$, the integer $d_0$, $Z_s,Z_s^*$ and the directed product $Q_s$ of [the integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) and [the directed norm](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). Thus $s$ ranges through split primes prime to $30$, which may always be taken sufficiently large. The three residues here are $Z_s,Z_s^*,Q_s\bmod\mathfrak s$.

There is a positive rational number $\kappa$ independent of both primes in the following square identity. For $p\ge7$, $p^h\mid s-1$, take the order-$p^h$ quotient $G=\langle\sigma\rangle$ of the ring class group, $T=\sigma-1$, with $\ell_s$ the corresponding Artin logarithm. Let $\mathcal L_s\in\mathbf C[G]$ have character values
$$
       \chi(\mathcal L_s)=L^{(s)}(\psi_A\chi,1)/\Omega_A ,
$$
where both factors over $s$ are deleted and $\Omega_A$ is the real period in [Jaswal, *Tame theta elements and the Tate–Shafarevich group of congruent number curves of rank two*, (9.1)](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf). We prove
$$
        \boxed{\displaystyle
         \ell_s(Z_s)^2=-12d_0^2\kappa\ \#C(\mathbf F_s)
                              [T^2]\mathcal L_s\pmod {p^h}.}       \tag{1}
$$
At denominators the assertion uses a fixed clearing integer. For $p=89$ the scalar $12d_0^2\kappa$ itself is integral at $89$, and (1) holds directly.

In particular there is a nonnegative integer $e$ such that, for every sufficiently large $h$, a positive-density set of $s$ has
$$
   v_{89}(s-1)=h,\qquad
   v_{89}(\operatorname{ord}Z_s)
     =v_{89}(\operatorname{ord}Z_s^*)
     =v_{89}(\operatorname{ord}(Q_s\bmod\mathfrak s))=h-e.         \tag{2}
$$
The set can simultaneously avoid **any prescribed finite list of algebraic numbers**, including roots of unity, as values of any of the three residues, with either CM marking and any reduction place. This uses the established $89$-primary calculation. The variable-prime theorems stated with fixed finite exclusions will not be applied at $89$.

## 1. Absolute split normalization

Use the physical values $f_D(x)$ of [the split theta calculation, Sections 1–2](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md) with no further character. Write
$$
       \mathcal M_D=\sum_{x\ne0} f_D(x)[x]_s,\qquad D=A,C,
$$
using the image of the axis $(x,1)$ in $G$. Write $\iota$ for group inversion and $\dagger$ for this involution combined with complex conjugation on coefficients. The identity before coefficient extraction is
$$
             \mathcal M_A\mathcal M_A^\dagger
                               =\kappa s\,\mathcal L_s.           \tag{3}
$$
An opposite Artin convention gives inversion on the right, which has the same second coefficient here.

We include the absolute local factor, which canceled in the quotient of the split theta calculation. In the split polarization, for a spherical vacuum $\mathbf1_{\mathbf Z_s}$ and units of torus mass one, let $u$ be the unramified unitary parameter. The local toric matrix integral is
$$
    \sum_{j\in\mathbf Z}s^{-|j|/2}u^j
       =\frac{1-s^{-1}}{(1-u/\sqrt s)(1-u^{-1}/\sqrt s)} .
$$
Indeed dilation by the uniformizer to power $j$ gives the indicated overlap including its half-density, by (3) of the split theta calculation. The two denominator factors give the local central $L$-value upon inversion. At a nontrivial $\chi$ the split vector is
$\sum_{x\ne0}\chi([x]_s)\mathbf1_{\mathbf Z_s}(\,\cdot+x/s)$.
The corresponding matrix integral is $s-1$. Distinct valuation shells are disjoint and the unit character cancels the torus twist, with squared norm $s-1$. Both ramified Euler factors equal one. The local factor after removal of the central $L$-value has therefore increased by
$$
                           (s-1)/(1-s^{-1})=s.
$$
This uses the matrix coefficient in [Yang, (2.17), Theorems 2.6 and 2.15, Corollaries 2.10 and 2.12–2.14](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf). Equivalently project the unit-normalized ramified coset of Corollary 2.13 to its unit character. Its integral is $1/(s-1)$. To move the coset to valuation $-1$ apply the unitary dilation, after which the raw sum used here has $s-1$ times the projected norm. This gives the same integral $s-1$.

All other local normalizations and the conversion of the torus integral to evaluation at one are those of Section 1 of the split theta calculation. In particular all nonsplit finite factors of the extra unramified anticyclotomic character are trivial, including at three by odd order. The unramified split factors at the other primes are retained in the $L$-value, with the same normalization $1-l^{-1}$ after removal of the two Euler factors at each such $l$. The old nonzero test norm and period conversion leave a fixed positive real scalar, denoted by $\kappa$ in the real period above. The resulting character identity is (3) at every nontrivial character. At the trivial character it follows from the zero mass of $f_A$ and $L(A,1)=0$. In particular we do not divide by a possibly vanishing companion reading.

We record the field and integrality details. For $\mathcal L_s$ use exactly the finite sum (9.1) of Jaswal with $N=(N_{K/\mathbf Q}\mathfrak f_A)s$, where $\mathfrak f_A$ is the CM conductor, mapping the symbols to $G$. That sum works for the full $p$-power quotient. The proof by grouping ideals by their generators modulo $N$ only uses the map of these generators to $G$, hence applies verbatim by character evaluation. The integrality proof there concerns each torsion value separately, so is independent of the size of the quotient. Thus the array is integral over $p$. Its entries are in the ring class subfield for $G$: in the Galois transformation of the sum the CM multiplier of an ideal prime to $N$ changes the argument and the finite old character as in Lemma 2.2 and Section 9.2 there, translating by its image in $G$. In particular these entries are in the ray field of modulus $s\mathcal O_K$.

The values $f_D$ are equivariant over $K$ on $E_1[\pi]$ and invariant under sixth roots of unity, by the integer table and [the opposite-ray proof, (3)–(5)](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md). Thus they lie in the ray field of modulus $\mathfrak s$. Indeed on this torsion the generator of a principal ideal prime to the conductor gives its CM action up to a sixth root, and generators one modulo $\mathfrak s$ fix the values. Their conjugates are in the opposite ray. These assertions use only the algebraic division formulas at the auxiliary $s$.

For integrality at any $p\ge7$, $p\ne s$, the reduced value $e^{-|z|^2/(2H)}\sigma(z)$ at a nonzero point of order $s$ is a unit over $p$. Here $H$ is the area constant in the split theta calculation. Indeed choose a positive odd $n>1$ one modulo $s$ and prime to $p$. The division function of $[n]$ is a unit there, since the point and its multiple reduce away from zero and the leading scalar $n$ is a unit on the good model. The $(n^2-1)$-st power of the reduced value is its inverse up to sign. For the $A$ row use the integral [degree-fourteen polynomial](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) at twice that point, with the scalar of the split theta calculation. The coordinates of the nonzero point are integral. For the $C$ row use [the five-adic old vector, (1)](../notes/2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) at the multiple $2\lambda$. All four sigma arguments are nonzero points of order $s$ and the scalar $1/(2\lambda)$ is a unit. These observations give the required integrality including at $89$.

## 2. An exact square

Put $\mathcal W=\sum_{j\ne0}w_s(j)[j]_s$, the integral array of the fixed table. Its convolution identity is
$$
       \mathcal W=\frac{d_0\lambda}{\alpha_B}
             (\mathcal M_A^\iota\mathcal M_C-
                                   \mathcal M_A\mathcal M_C^\iota).
$$
Indeed the first product before taking the quotient sums $f_A(x)f_C(jx)$ and the second switches the direction with its inverse. Take $T$-coefficients in the canonical expansion from the representatives $0,\ldots,p^h-1$. Through degree two they are intrinsic modulo $p^h$, since the first two positive binomial coefficients of $(1+T)^{p^h}$ vanish there. The masses of the two rows are $0,\alpha_C-1$. Putting $J=[T]\mathcal M_A$ gives
$$
       \ell_s(Z_s)=[T]\mathcal W
                   =-2d_0\lambda(\alpha_C-1)J/\alpha_B \pmod {p^h}.
$$
Multiply by the coefficientwise complex conjugate congruence. Both are integral at every place over $p$. The left side is the square of the same integer, and
$$
           \ell_s(Z_s)^2=
                  \frac{12d_0^2\#C(\mathbf F_s)}s\,J\bar J
                                                      \pmod {p^h}.
$$
In (3) the second coefficient on the left is $-J\bar J$ modulo $p^h$, with no contribution from constant terms. This proves (1) after clearing any denominator of $\kappa$. To see that inversion makes no difference, $\mathcal L_s$ has constant zero, and its first coefficient after multiplication by $\kappa$ vanishes modulo $p^h$ by (3). Equivalently choose the convention in (3) directly for (1). We next justify the asserted rationality and the precise use of (1) at $89$.

## 3. The prime $89$

Set $l=89$. Use the actual calculation [of the conductor-ninety traces, (1)](../notes/2026-12-09-two-original-conductor-ninety-traces-at-eighty-nine-and-the-vanishing-usual-primary-group.md):
$$
                          \Sha(A/\mathbf Q)[89^\infty]=0.
$$
The curve has rational rank two, $l$ is inert and good, and $A$ has CM by the full ring of integers of $K$. Take a true basis modulo torsion in applying [Jaswal, Theorems 1.6 and 4.2, Sections 9.2–9.4](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf). In particular we need no further saturation condition on any specific pair of points. For $s$ split with $l\mid s-1$, $\alpha_A\equiv-1\bmod l$, the prime is admissible because $\#A(\mathbf F_s)\equiv4\bmod l$. The quadratic coefficient of $\mathcal L_s$ on the order-$l$ quotient is a unit whenever the tame pairing $j_s$ for this basis is nonzero. The result is unchanged by inversion or a unit rescaling of the generator. For the order-$l^h$ quotient, when $l^h\mid s-1$, projection gives the same order-$l$ array including the zero augmentation. Since $(1+T)^l-1$ starts in degree $l$ modulo $l$, the second coefficient on the larger group is still a unit.

We can impose
$$
    v_l(s-1)=h,\qquad \alpha_A\equiv-1\bmod l,\qquad
                          \delta=1,\qquad j_s\ne0                 \tag{4}
$$
simultaneously. We give the field argument since $h$ is arbitrary here. Let $F_0=K(A[l])$, and $F_1,F_2$ be the fields of the two elliptic divisions and the roots of the two ratios in the proof of Jaswal's Theorem 4.2, with the points of Section 9.2 there. Over $K$ the restriction to $F_0$ can be chosen to be $-1$ and that to $K(\sqrt[3]{3})$ trivial. For instance CM reciprocity at $l$ has full image on $A[l]$ by the old conductor and Chinese remainder theorem, and the cubic field is unramified there. On $\mu_l$ the chosen action is trivial by determinant. The compositum $F_0 K(\sqrt[3]{3})$ has degree prime to $l$ over $K$, so its intersection with $K(\mu_{l^{h+1}})$ is $K(\mu_l)$. Prescribe exponent $1+l^h$ on the latter roots of unity and lift to the compositum with $F_2$.

By the commutator calculation after (4.3) of Jaswal, the lifts of two translations on the elliptic divisions have a commutator $\gamma$ for which the quotient $\Phi$ of the two Kummer readings on the good Frobenius elements satisfies
$$
              \Phi(\gamma^a\tau)=\zeta_l^{\,2a}\Phi(\tau)
$$
for a primitive $l$-th root $\zeta_l$. Both lifts for the commutator fix $F_0$. Lifting these same two elements to the compositum over $K$ before taking their commutator leaves the other prescriptions unchanged, since the cyclotomic and cubic extensions are abelian over $K$. Thus some choice has $\Phi\ne1$, which is precisely $j_s\ne0$. Chebotarev gives (4) in positive density, and the same conditions at the other marking follow by conjugation. In fact among the specified Frobenius elements with the first three properties the last has relative proportion $1-1/l$ by these commutator orbits.

Now choose two distinct primes satisfying (4). At each of them (3) expresses $\kappa$ as a ratio of nonzero algebraic entries up to $s$, since $\mathcal L_s$ has a unit second coefficient. By Section 1 it belongs to the ray field of modulus $s\mathcal O_K$. The two ray fields intersect in $K$, because the intersection is everywhere unramified and $K$ has class number one. Since $\kappa$ is positive real, it is in $\mathbf Q_{>0}$. Also $\kappa$ is integral at $89$, by the actual coefficient equality (3) and the unit second coefficient of $\mathcal L_s$. At each $s$ satisfying (4), $\#C(\mathbf F_s)\equiv4\bmod l$ and the star exponent is $-4\bmod l$. Hence if $h>v_l(12d_0^2\kappa)$, (1) implies
$$
                  2v_l(\ell_s(Z_s))=v_l(12d_0^2\kappa).
$$
The valuation on the right must be even. Define $e$ as its half. The logarithm identifies the whole $l$-part at $s$ with $\mathbf Z/l^h$; the star and the directed relation $Q_s^2\equiv Z_s^{12}$ do not change its order at $l$. This proves (2).

## 4. Simultaneous avoidance

Fix a finite list of nonzero algebraic numbers and include all their conjugates. Zeros are automatically avoided. Enlarge $h$ so the order in (2) exceeds the $l$-part of the order of every root of unity on the list. This excludes all torsion candidates. At this fixed $h$ let $F/\mathbf Q$ be a finite Galois extension containing the list, the old fields and all fields of the Frobenius construction in Section 3. Fix $\tau\in\operatorname{Gal}(F/K)$ giving (4). A member $z$ of the list with $\tau z\ne z$ cannot have residue in $\mathbf F_s$ at a place with Frobenius $\tau$, outside the fixed support of $\tau z-z$. For the non-torsion members fixed by $\tau$, we impose an additional power-residue condition.

Use an independent sufficiently large prime $p$, in particular prime to $[F:\mathbf Q]$. Over $F(A[p])$ take the Heisenberg field $H_p$ of Section 3 of the directed norm result, and the field $T_p$ obtained by adjoining $p$-th roots of the non-torsion list. They have intersection $F(A[p])$, the individual Kummer coordinates on the list are nonzero, and the CM image on $A[p]$ remains full over $F$. Thus one can lift $\tau$ with action $-1$ on $A[p]$. Choose a lift of order prime to $p$ in the compositum: a power divisible by the $p$-part of the order and one modulo the order of the prescribed projection suffices. The fields are stable over $K$, since the semiabelian group and the point after fixed clearing are defined over $K$, and the list contains all conjugates. This lift fixes $\mu_p$ and each $p$-th root of each member fixed by $\tau$. It gives the zero Kummer class on its cyclic group for the compact semiabelian point, by averaging.

Now multiply the lift by an element of the relative group of $T_p$ nonzero on every fixed non-torsion member, extended to act trivially on $H_p$. Such an element exists by the finite hyperplane argument of the directed norm result; choose $p$ larger than the list size. This preserves (4) and the zero compact Kummer reading. At the resulting degree-one primes of $K$ the full local projection $H_s$ at $p$ is zero modulo $p$, since Frobenius minus one is invertible on $A[p]$. Here $s\equiv1\bmod p,\ \delta=1,\ \alpha_A\equiv-1\bmod p$. Thus (8) of the integer table shows that the three residues are $p$-th powers in $\mathbf F_s^\times$, also at the other marking. Every non-torsion candidate which reduces into $\mathbf F_s$ at the chosen place is a non-$p$-th power there. Using all conjugates gives exclusion at every place, and Chebotarev still gives positive density. This proves the assertion for the entire list.

This proves unbounded residue orders at one explicit study prime, not unbounded prime support. In particular a condition bounding all prime factors of the orders without bounding their exponents is not contradicted by (2).
