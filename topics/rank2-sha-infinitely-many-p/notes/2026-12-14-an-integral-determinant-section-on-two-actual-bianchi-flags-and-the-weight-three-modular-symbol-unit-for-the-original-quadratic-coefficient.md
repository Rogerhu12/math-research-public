# An integral determinant section on two actual Bianchi flags and the weight-three modular-symbol unit for the original quadratic coefficient

Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, the fixed correction $\xi$ and the fixed nonzero toric period from the [corrected Eisenstein pullback](2026-12-14-a-fixed-toric-correction-with-new-inert-conductor-and-a-bianchi-pullback-for-all-odd-order-dirichlet-twists-of-the-original-curve.md). Let $h=\theta(\Psi^2\xi)$ be the primitive CM newform of weight three, with nebentype $\varepsilon_h$. At the center the unfolded denominator is the critical value $L(h\otimes\delta,2)$. The following two integral identifications use the same character $\delta$.

## A universal finite local section

Let $q$ split in $K$, outside all fixed data. Let $\Delta$ be any quotient of $\mathbf F_q^\times$ of odd prime-power order. On $\mathrm{GL}_2(\mathbf Z_q)^2$ write $v_i$ for the bottom row of $g_i$, and $D=\det\left(\begin{smallmatrix}v_2\\v_1\end{smallmatrix}\right)$. Denote by $[x]$ the image of a unit in the group basis of $\mathbf Z[\Delta]$, with reduction at $q$ understood. Then the open-orbit sections at all characters of $\Delta$ are given by the single function
$$
 \mathscr F_q(g_1,g_2)=
 \begin{cases}
 [\det g_1\det g_2]^{1/2}[D]^{-1},&D\in\mathbf Z_q^\times,\\
 0,&D\in q\mathbf Z_q .
 \end{cases}                                                            \tag{1}
$$
The half power is taken in $\Delta$. We use the local character convention where evaluation of the universal character on a $q$-unit is $\delta$; if a global Dirichlet character is instead labeled by its ideal values away from $q$, its local component on $q$-units is the inverse. This replaces (1) by its group-ring involution for those labels and leaves a quadratic augmentation reading unchanged when the constant and linear parts vanish.

In the ordinary open representatives $\eta=(1,w)$ with $w=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, set $h_q=\left(\begin{smallmatrix}v_2\\v_1\end{smallmatrix}\right)$. If $D$ is a unit, both $g_i=b_i\eta_i h_q$ with $b_i$ integral upper triangular, bottom-right entry one, and top-left entry $\det(g_i)/D$. The fixed old characters are unramified on units. The moving part of the inducing character on the two top-left entries is the half-power of the product, proving (1). If $D$ is not a unit, the pair of reduced directions is outside the compact orbit $T_q\mathrm{GL}_2(\mathbf Z_q)$ used for the test and the section is zero. An integral open representative with transverse reductions changes the normalization by the inverse of its own group-basis value. In particular this is a unit. With both $\mathrm{GL}_2(\mathbf Z_q)$ and the maximal compact in the split torus assigned volume one, the quotient compact orbit has volume one. Thus no averaging denominator at this moving prime is needed in (1).

## The exact integral ratio including the trivial character

Take $q$ of prime conductor. In the following formulas the label $\delta$ is the classical Dirichlet character transforming the Dirichlet coefficients of a form $g$ into $a_m(g)\delta(m)$. All nontrivial characters of $\Delta$ are primitive of conductor $q$. Let $M_q$ denote the period-normalized weight-two modular-symbol element obtained from the integrals from $u/q$ to $i\infty$. Choose group-basis exponents so evaluation at $\delta$ uses the coefficients $\overline{\delta(u)}$. For the denominator $D_q$ use the weight-three integrals over the same paths with polynomial $qz-u$. Use the appropriate complex-conjugation signs for even $\delta$, and fixed periods in both cases. Such elements lie in the indicated coefficient integer ring after excluding fixed period lattice denominators: the first is a modular symbol with constant coefficients and the second with the integral degree-one polynomial $qX-uY$. Evaluation on cusp-to-cusp paths uses the fixed relative modular-symbol lattice at the original level. For $E$ one may choose its original rational normalization, keeping any fixed scalar explicitly.

Write $C_E,C_h$ for the nonzero constants from the chosen periods, path orientations and gamma factors. Termwise Mellin transformation gives, for $\delta\ne1$,
$$
 \delta(M_q)=C_E\,\tau(\bar\delta)L(E\otimes\delta,1),\qquad
 \delta(D_q)=q C_h\,\tau(\bar\delta)L(h\otimes\delta,2).                \tag{2}
$$
Here $\tau(\bar\delta)=\sum_{u\ne0}\bar\delta(u)\exp(2\pi iu/q)$. The path integral formula follows first in a right half-plane with the Mellin variable and then by analytic continuation of the finite sums of cusp-form Mellin transforms. In the augmentation, the finite exponential sum is $q\mathbf1_{q\mid m}-1$. Using $a_{q^j}$ and its degree-two Euler recurrence now gives
$$
 M_q(1)=0,\qquad
 D_q(1)=C_h L(h,2)\,(a_q(h)-\varepsilon_h(q)-q).                        \tag{3}
$$
In particular the weight-three augmentation uses the Ramanujan sum, including its contribution at all multiples of $q$; it is not obtained by using the primitive Gauss formula at the trivial character. The factor $C_hL(h,2)$ is a fixed nonzero algebraic number. Algebraicity is the critical modular-symbol period relation; nonvanishing is the classical nonvanishing on $\Re(s)=1$ for the nontrivial unitary Hecke character $w^2\xi$.

Let $n=p^a$ divide $q-1$, and assume $\Delta$ has order $n$, $q$ splits completely in $K(E[p^a])$, and $\xi(\mathfrak q)\ne1$ at a prime above $q$. For all sufficiently large $p$, including all embeddings of the fixed coefficient field, both $q$-Satake roots of the weight-three form reduce modulo $p^a$ to $\xi(\mathfrak q),\xi(\mathfrak q)^{-1}$, and $\varepsilon_h(q)=1$. Thus (3) is congruent to the fixed algebraic nonzero scalar times $\xi(\mathfrak q)+\xi(\mathfrak q)^{-1}-2$. This is a unit, since nontrivial values of a fixed character have bounded order and we omit the fixed exceptional primes. The entire element $D_q$ is therefore a unit in the $p$-adic integral group ring. The conditions on $q$ can coexist with prescribed attainable translations of the two rational points modulo any fixed $p^b$: choose the new inert place of ramification of $\xi$ away from bad reduction. The elliptic torsion and point-division fields for $p$ away from that place are unramified there, hence the inertia in the fixed character still permits a nontrivial value over any such prescribed coset. Chebotarev then supplies a positive-density family at each fixed depth.

For the fixed set $S_0$ of finite exceptional rational places of the corrected pullback, put $U_{E,S_0}(\delta)$ and $U_{h,S_0}(\delta)$ equal to the products of the respective inverse good or bad Euler factors at $s=1,2$. These are elements of the same group ring after inverting fixed primes: insert the group-basis value of each rational prime's residue modulo $q$ for the Dirichlet twist. Their augmentations are nonzero fixed algebraic numbers. This follows from the good weight bounds (and the smaller or absent factors at bad places). Thus both are units in the integral group ring for all sufficiently large $p$. The imprimitive pullback specializes, after its explicit common normalization, to the element
$$
 A_q=U_{E,S_0}U_{h,S_0}^{-1}\,M_q D_q^{-1}.                            \tag{4}
$$
More precisely the analytic central integral of the corrected pullback equals $C\,q C_h/C_E$ times $\delta(A_q)$, in its common Haar and period choices. Equation (2) proves this for nontrivial characters. For the trivial character the analytic integral is zero because $L(E,1)=0$ and the denominator is nonzero, while (3) gives $\delta(A_q)=0$. Semisimplicity in characteristic zero gives the whole identity, including its norm direction. Formula (4) puts the normalized table in the integral group ring without analytic denominators depending on the character.

Let $I$ be the augmentation ideal. The original $M_q$ has zero constant and zero class in $I/I^2$ at the retained odd study primes: the modular-symbol involution with root number $+1$ fixes its group-ring inverse up to one translation, so after zero augmentation the linear class is its negative. Equivalently one may use the linear vanishing in the [prime-conductor comparison](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md). Therefore, in $I^2/I^3$,
$$
 [A_q]_2=
 \frac{U_{E,S_0}(1)}{U_{h,S_0}(1)D_q(1)}[M_q]_2 .                     \tag{5}
$$
This is an integral unit calibration. It applies equally if the chosen definition of the quadratic integer includes the fixed factor $2$ from the ordinary second moment instead of the binomial coefficient. The fixed period correction has produced a genuine diagonal Eisenstein reading whose second coefficient measures the same original scalar. To bound that scalar across study primes still requires an independent evaluation of this cochain. In particular the group-basis value (1) uses two directions over the **auxiliary residue field**, while the squared Weil determinant uses the two original elliptic Kummer translations over the **study coefficient ring**. Equality of their formulas after the prescribed global evaluation is not an identification of the individual vectors.
