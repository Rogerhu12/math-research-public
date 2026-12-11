# R2063 — The fixed linear symbol at eighty-nine and its full distribution on the central Galois group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-fixed-linear-symbol-at-eighty-nine-and-its-full-distribution-on-the-central-galois-group.md)。以下保留全部证明正文。

# The fixed linear symbol at eighty-nine and its full distribution on the central Galois group

Keep the notation of [the rational square](../notes/2026-12-11-the-rational-square-at-all-split-auxiliaries-and-unbounded-residue-orders-at-eighty-nine.md) and [the integral square at eighty-nine](../notes/2026-12-11-an-integral-square-at-eighty-nine-and-unbounded-orders-modulo-every-fixed-finitely-generated-group.md). Thus $p=89,\ m=p^h$, and $s$ is a good split auxiliary with $m\mid s-1,\ p\nmid\#A(\mathbf F_s)$. The points used for $H_s$ are a fixed true rational basis modulo torsion. Put
$$
           J_s=\sum_{x\ne0}\ell_s(x) f_A(x),
                \qquad \alpha_s=\psi_A(\mathfrak s).
$$
There is a **single** $c_{89}\in\mathbf Z_{89}^{\times}$ such that, with the indicated CM marking and the same unit-axis Artin index on both sides,
$$
 \boxed{\begin{split}
    J_s&=\lambda c_{89}(\alpha_s-1)H_s\pmod m,\\
    \ell_s(Z_s)&=6d_0 c_{89}\big(a_s(B)-\delta_s-\bar\delta_s\big)H_s
                                                 \pmod m .
 \end{split}}                                                      \tag{1}
$$
Here $\lambda=\sqrt{-3}$ is in the specified complex embedding, and $\delta_s$ is the original cubic multiplier. The proof removes the ambiguity in signs between different auxiliaries, including where $H_s$ is divisible by $89$. It does not invoke the previous sufficiently-large-prime restrictions at this particular study prime.

## 1. An absolute normalization unit

First the rational constant $\kappa$ in the rational square is a unit at $89$. Integrality there was proved in Section 3 of that result. To rule out a positive valuation take the single split prime $s_0=19$ and its order-three ring class quotient. The analytic argument for (3) there holds for this quotient: at the old places the auxiliary character is unramified and trivial since it has odd order, and the split shell calculation applies since $19$ is prime to $2\cdot3\cdot5$. No finite Brandt residue claim at small $s_0$ is needed. Formula (9.1) of [Jaswal](https://manvirjaswal.github.io/papers/congruent-rank-two/jaswal-rank-two-congruent.pdf) gives integrality of the $L$-array above $89$ also on this quotient. Indeed the same sum over generators applies, with modulus prime to $89$, regardless of the order of the quotient.

The $18$ nonzero labels give three orbits under $\mu_6$, and the weight is constant on each. Each $f_A(x)$ is an $89$-unit. By [the six-sigma factorization](../notes/2026-12-08-actions-certificate-for-the-degree-ninety-sigma-section-and-three-physical-first-digits.md), up to the fixed scalar with primes only over $2,3$ this is a product of the reduced sigma factors at the multiples
$$
          3\lambda,\quad 2\lambda,\quad 2\lambda,\quad
               5,\quad 2+3\omega,\quad 2+3\bar\omega
$$
of twice the original point, $\omega=(-1+\lambda)/2$. Their norms are prime to $19$, so each argument has order $19$. Each reduced sigma is a unit by the integer-division argument in Section 1 of the rational square. This use of the product includes the Gaussian exponent, since the sum of the six norms is $90$.

Fix any coefficient place over $89$. Each of the three compressed entries is a unit and the mass is zero. Fourier inversion with denominator three gives a nontrivial character $\chi$ with $M=\chi(\mathcal M_A)$ a unit at this place. Its complex conjugate is also a unit **at the same place**. Indeed the split Fourier identity of [the integer table, Section 2](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md), summed against $\chi^{-1}$, gives
$$
                      \alpha_{s_0}\overline M
                             =\tau(\chi^{-1})M
$$
for the common nontrivial additive character there. The Gauss sum is a unit since its product with the opposite sum is $19$ up to a root of unity. Therefore the absolute character identity
$M\overline M=\kappa\,19\,\chi(\mathcal L_{s_0})$
forces the asserted unit. This argument shows also that the numerator of the reduced rational $\kappa$ has no prime above $7$ other than possibly $19$, using only integrality of the finite sum at the prime being tested.

## 2. The mixed coefficient without squaring the choice of sign

Let $s,t$ be distinct auxiliaries as above at the same precision $m$. With $T_s,T_t$ the two generators minus one, take the two-letter arrays $\mathcal M_{A,st}$ and $\mathcal L_{s,t}$. In the former use simultaneous split displacements in the two local polarizations as in [the two-letter construction, Section 1](../notes/2026-12-11-a-single-linear-elliptic-ray-test-with-no-auxiliary-exclusion-at-either-cm-type.md). The lifts can be chosen divisible by the other auxiliary and with the same fixed old conditions, so their alternating cross phase is one. The resulting reduced theta values are integral at $89$ by the proof in Section 1 of the rational square, now at points of order $st$. At a nonzero label in each factor the two torsion components have coprime orders and cannot cancel.

We have the full character identity
$$
              \mathcal M_{A,st}\mathcal M_{A,st}^\dagger
                                =\kappa st\,\mathcal L_{s,t}.      \tag{2}
$$
At characters ramified at both factors the two shell computations multiply. When the $t$-character is trivial and the $s$-character is $\chi$, summing the $t$-labels gives the multiplier $\alpha_t\rho-1$ with $\rho=\chi({\rm Fr}_{\mathfrak t})$, as in (3) of the two-letter construction. The squared magnitude of this multiplier is
$$
         t(1-\alpha_t\rho/t)(1-\bar\alpha_t\rho^{-1}/t).
$$
This is $t$ times the two Euler factors needed for the projection of $\mathcal L_{s,t}$. The check is identical with $s,t$ reversed. Both sides have zero augmentation. These projections use the same Artin convention in both variables; simultaneous inversion leaves the degree-two comparison unchanged.

The linear part of $\mathcal M_{A,st}$ is
$$
                     (\alpha_t-1)J_s T_s+(\alpha_s-1)J_t T_t .
$$
On a single axis the Fourier identity gives
$$
                              \alpha_s\bar J_s=J_s\bmod m .
$$
Indeed multiply the identity $\sum_x\mathbf e(xy)f_A(x)=\alpha_s\bar f_A(y)$ by $\ell_s(y)$ and sum over $y\ne0$. Substitute $z=xy$, and use the zero mass and $\sum_{z\ne0}\mathbf e(z)=-1$. The coefficient after complex conjugation of the linear part above is consequently minus the original coefficient divided by $\alpha_s\alpha_t$, since $s,t\equiv1\bmod m$. The inversion in $\dagger$ supplies one more sign.

The same determinant calculation as in Sections 2–3 of the integral square gives the **entire** quadratic form
$$
 \mathcal L_{s,t}^{[2]}
      =u_{89}\frac{\#A(\mathbf F_s)\#A(\mathbf F_t)}{st}
                                (H_sT_s+H_tT_t)^2 \pmod m          \tag{3}
$$
whenever $H_t$ is a unit. Indeed the two first matrices there are $H_s B_*,H_t B_*$ for the very same $B_*$. Their linear combination has determinant $\det B_* (H_s T_s+H_t T_t)^2$. The pure $t$ coefficient, computed by (2) of that result and the projection at $s$, fixes the common scalar in (3). This justifies the mixed term without assigning any sign to a separate characterwise square root.

Modulo $m$, $\#A(\mathbf F_s)=-(\alpha_s-1)^2/\alpha_s$, and $\alpha_s-1$ is a unit. Put $R_s=J_s/(\alpha_s-1)$, likewise for $t$. Equations (2) and (3) give
$$
                 (R_s T_s+R_t T_t)^2=
                    \kappa u_{89}(H_s T_s+H_t T_t)^2\pmod m.      \tag{4}
$$
Choose $t$ with unit $H_t$ as in Section 3 of the integral square. Then $R_t/H_t$ is a unit by Section 1 above, and comparison of the mixed terms in (4) gives
$$
                             R_s=(R_t/H_t)H_s .
$$
On comparing two such $t$'s the common unit is independent of the choice, including the coefficient field of the initial array. In fact the unit belongs to $O_h$: each $J_t$ is at the chosen embedding in the local integers, and conjugating any division value by an automorphism over $K$ rescales the labels on the $\mathfrak t$-ray, leaving the first coefficient fixed modulo $m$ by zero mass. Moreover $R_t/H_t$ has square in $\mathbf Z/m$ given by the fixed unit $\kappa u_{89}$. To justify the descent without taking invariants modulo $m$, the array is unramified at $89$, so the two roots of this unit lift in the unramified quadratic completion by Hensel's lemma, and every solution is one of these reductions. Under arithmetic Frobenius over $\mathbf Q_{89}$ the global action on its field equals complex conjugation followed by an automorphism over $K$. The latter rescales labels and does not affect the reading. Complex conjugation sends $J_t$ to $J_t/\alpha_t$ and $\alpha_t-1$ to $-(\alpha_t-1)/\alpha_t$ modulo $m$. Hence the unit is anti-invariant and is $\lambda c_{89,h}$ for some $c_{89,h}\in(\mathbf Z/m)^\times$. Comparison with the same $t$ at any lower precision gives a single $c_{89}\in\mathbf Z_{89}^\times$, with
$$
                            -3 c_{89}^2=\kappa u_{89}.
$$
Finally substitute in (6) of the integer table. Since
$(\alpha_{C,s}-1)(\alpha_s-1)/\alpha_{B,s}=a_s(B)-\delta_s-\bar\delta_s\bmod m$, this proves (1).

## 3. The relative Lie group

Write
$$
            F_\infty=K(\sqrt[3]{3}, A[p^\infty]).
$$
Take $X=dP_2,\ Y=\lambda P_1$ and $D=\widetilde X_Y\in G_Y(K)$ as in Section 4 of the integral square, with $p\nmid d$. Over $F_\infty$ adjoin all $p$-power divisions of $X,Y,D$ and all torsion of $G_Y$ of $p$-power order, obtaining $H_\infty$. These extensions are Galois over $K$. Its relative group is exactly
$$
 \mathscr H=T_p A\times T_p A\times\mathbf Z_p(1),\qquad
      (x,y,z)(x',y',z')=(x+x',y+y',z+z'+e(x',y)),                 \tag{5}
$$
where $e$ is the inverse-limit Weil pairing in additive notation. In particular it has dimension five, and the last factor $Z$ is the center and the commutator subgroup.

Indeed compatible divisions of $Y,D$ give the splittings and coordinates of Section 3 of [the directed norm calculation](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md) at every depth, with projected divisions of $X$. The action on $G_Y[p^h]$ depends over $F_\infty$ only on the division of $Y$, with cross term the Weil pairing. This proves (5) for the image, and the coordinates detect the whole field. The two elliptic coordinates on $G_{F_\infty}$ surject onto $(T_p A)^2$. In fact at level one the points are independent over $\mathcal O_K/p$ on the true Mordell–Weil basis. The CM image is full, and restriction from $K(A[p])$ to $F_\infty$ preserves the full residual joint image since $F_\infty/K$ is abelian whereas $-1$ acts negatively on every nonzero residual quotient. The inverse-limit image is a closed additive subgroup of the two Tate modules and surjects modulo $p$, giving the assertion. Commutators now supply the whole center by the perfect Weil pairing.

Let $M_\infty/K$ be any Galois extension such that
$$
                         H_\infty\not\subset M_\infty F_\infty . \tag{6}
$$
In particular (6) holds if $M_\infty F_\infty/F_\infty$ has compact $p$-adic Lie group of dimension less than five, or is abelian. Indeed a surjection onto (5) would contradict dimension monotonicity for quotients of compact $p$-adic Lie groups, or noncommutativity. The next argument only needs (6).

The image $N$ of $G_{M_\infty F_\infty}$ in $\mathscr H$ is a closed nontrivial normal subgroup. If it contains a noncentral element, its commutator with a suitable element of $\mathscr H$ is nontrivial and central, by (5). Thus in every case
$$
                            N\cap Z=p^a Z                         \tag{7}
$$
for some finite $a\ge0$. The index depends only on the auxiliary extension, not on the depth of the logarithm. For the abelian case $a=0$.

## 4. The exact distribution on a fixed Frobenius fiber

Here is a finite-level formulation of (7) for the actual residues. Fix compatible Frobenius data over $K$ on
* a finite Galois subextension of $M_\infty/K$;
* a finite Galois subextension of $F_\infty/K$ containing $K(\sqrt[3]{3},A[m])$;
* the divisions of $X,Y$ to level $m$.

Take $h>a$. Require that the torsion action has determinant one modulo $m$, has $\alpha_s-1$ a unit, and has $a_s(B)-\delta_s-\bar\delta_s$ a unit. For example one can prescribe the action $-1$ on $A[m]$, trivial cubic action and $v_p(s-1)=h$, by including $\mu_{p^{h+1}}$ and using the torsion choices of the rational square. Any other conditions in the list must be compatible with the prescribed element. At a fixed prolongation, the symbol to be distributed can be indexed canonically into $\mu_m$ by
$$
              \mathscr Z_{s,h}
                =\operatorname{red}^{-1}
                                  \big(Z_s^{(s-1)/m}\big).         \tag{8}
$$
Here $\operatorname{red}$ is the reduction bijection on $m$-th roots of unity for that prolongation. Put $b=v_p(6d_0)$. We can take $b=0$ if $d_0$ is chosen minimally for the tables realized by the split directions. Indeed $s$ is never $89$, and the entries are integral there by (4) of the integer table and Section 1 of the rational square.

As Frobenius varies over the lifts of the prescribed element to the full compositum including the $m$-division of $D$ and $G_Y[m]$, (8) is uniformly distributed on a coset of a subgroup of $\mu_m$ containing $(\mu_m)^{p^{a+b}}$. In particular if $h>a+b$, each possible value has relative proportion at most $p^{a+b-h}$. The assertion concerns element counts, equivalently the Chebotarev distribution for primes with a uniformly chosen prolongation. An assertion for the unmarked primes alone uses a conjugacy-stable condition, for example a bound for the order of the residue.

To prove this, action on $W_Y=G_Y[m]$ is fixed by the data because the torsion of $A$ and a division of $Y$ are fixed as Galois data. The torus maps isomorphically to $W_Y/(\phi-1)W_Y$ for a lift $\phi$, since $\phi-1$ on $V=A[m]$ is invertible and $\phi$ fixes $\mu_m$. Evaluate the cocycle for division of $D$ in this quotient. This is the Kummer value of the compact torus coordinate of $\widetilde X_Y$, as in Section 4 of the integral square. More explicitly, multiply the reduced class by $\#A(\mathbf F_s)$, which is invertible modulo $m$, to move to the torus. For an element $z$ of the residue torus the Frobenius value on its $m$-th root is $z^{(s-1)/m}$. This formula and inversion of the elliptic multiplier show that the coordinate read in (8) is exactly the central Kummer value raised to
$$
                   6d_0 c_{89}\big(a_s(B)-\delta_s-\bar\delta_s\big)/d
                                                        \pmod m
$$
by (1). In passing from $\ell_s$ to the root-of-unity coordinate the same isomorphism of the cyclic quotient is used on both sides. This removes any choice of index. The displayed exponent has valuation $b$ for $h>b$ and depends only on the prescribed torsion and cubic data.

The group of elements fixing the three sets of data acts trivially on $W_Y$ and on the elliptic divisions. Its Kummer coordinate on $D$ therefore maps it homomorphically into $\mu_m$, with image containing $(\mu_m)^{p^a}$ by (7). Left multiplication on $\phi$ adds exactly this coordinate in the same Frobenius quotient. All fibers of the resulting map on lifts have the same cardinality. Raising to the specified exponent gives the claimed coset and uniformity. For Chebotarev, apply the theorem to the finite Galois group over $K$. Weighting a prime by uniform choice of a prolongation distributes its mass equally among all elements of its Frobenius conjugacy class. Thus a conditional count of elements is the asserted marked density. Prime ideals of degree greater than one have density zero, so one obtains rational split primes with a marked choice as stated.

In particular the response is not determined by arbitrarily deep finite data from any one extension satisfying (6), even with the elliptic Kummer coordinates adjoined. The estimate applies to a prediction based on any such finite data **at that depth**: at most $p^{a+b-h}$ of the marked primes with the unit conditions can give the predicted value. If the permitted data form an infinite tower one must still take each conditioning event at finite level, since a specified infinite-level Frobenius need not occur at any prime.

This addresses compact Lie groups governing Galois data for the symbols. A compact open subgroup of $K_p^\times$ considered instead as a source of algebraic constants would impose no such restriction: the $K$-points of every neighborhood of $1$ reduce onto $\mathbf F_s^\times$ by approximation at the distinct places. Likewise the distribution here concerns a single prime-power projection of the order. It does not rule out a finite prime support containing $89$.
