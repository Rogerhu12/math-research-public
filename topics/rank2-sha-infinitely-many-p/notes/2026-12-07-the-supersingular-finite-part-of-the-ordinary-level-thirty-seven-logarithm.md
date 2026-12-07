# The ordinary Frobenius logarithm has an explicit finite part on the genuine supersingular CM lines

Keep the precise [level-37 Eisenstein target lift](2026-12-07-a-level-thirty-seven-bracket-for-the-native-divided-hasse-jet.md). Write $N=37$, $p\equiv5\bmod222$, $A=E_{p-1}$ on the source, $B$ for its value on the normalized cyclic target, $\Gamma=(B-A)/p$, and $\gamma_E=(B-H_s)/p$ with the original source multinomial $H_s$. Let
$$
 U(q)=\Delta(q^N)/\Delta(q),\quad U_H=U(E_0,H),\quad
 q_p(N)=(N^{p-1}-1)/p.
$$
Here $U$ denotes the weight-zero function defined by this expansion on $X_0(N)$, and $\sigma$ denotes the unramified arithmetic Frobenius on the CM marking. At the original centre, for every genuine cyclic $37$-line, one has
$$
 \boxed{\quad
 \mathscr S\Gamma(E_0,H)=
 \kappa\left(q_p(N)+\frac{p\log_p U_H-\log_p U_{\sigma H}}{12p}\right)
                   \quad\bmod p .\quad}                              \tag{1}
$$
Thus the full $p$-adic logarithms in (1) enter through their indicated divided first residue. The value and second derivative of $\gamma_E$ were calculated in the preceding bracket. The first derivative of $\gamma_E$ is (1) plus the genuine source-only term $(\mathscr SA-\kappa)/p$.

## The ordinary comparison and its precision

Put $T(q)=\sum_{n\ge1}\sigma_{p-2}(n)q^n$ and $c_p=-2(p-1)/(pB_{p-1})$, so that $A=1+p c_p T$ and $c_p=-2\bmod p$. Before reduction the exact expansion at the multiplicative cusp is
$$
 \frac{\Gamma}{A}=q_p(N)+
      N^{p-1}c_p\,\frac{T(q^N)-T(q)}{1+p c_p T(q)}.
$$
On the $p$-adic completion of the ordinary modular locus let $F_{\rm can}$ denote quotient by the canonical subgroup, carrying the given prime-to-$p$ level along. Its reduction is relative Frobenius and at the Tate cusp it gives $q\mapsto q^p$. Consequently $U^p/F_{\rm can}^*U$ is a principal unit there. The two functions have the following equality **modulo $p$** on the ordinary locus:
$$
 \frac{\Gamma}{A}=q_p(N)+
                   \frac1{12p}\log\big(U^p/F_{\rm can}^*U\big).
                                                                        \tag{2}
$$
Indeed $\sigma_{p-2}(n)\equiv\sum_{d\mid n,\ p\nmid d}1/d$. Expand the Tate product for $\Delta$: in $p^{-1}\log(U(q)^p/U(q^p))$ the multiples of $p$ cancel, the leading powers of $q$ cancel, and the remaining series is $-24(T(q^N)-T(q))$ modulo $p$. Both sides of (2) reduce to regular functions on the smooth ordinary open away from the cusps; at the selected cusp the displayed series is regular. Equality follows from injectivity into the Laurent expansion at that cusp on the geometrically connected modular curve, or after a connected auxiliary fine-level pullback. Existence and functoriality of the ordinary canonical subgroup over $p$-adically complete rings and its Tate specialization are in [Katz, §3.4](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf). Beyond the first residue the exact expression above retains the factors $d^{p-1}$ on each prime-to-$p$ divisor, so (2) is not asserted at arbitrary precision.

## The constant Laurent coefficient at the supersingular centre

Take an unramified complete coefficient ring large enough for every mark, residue field $k$, and write $E_z:y^2=x^3+zx+1$. Each $H$ lifts uniquely over the $z$-disc. The function $U_H(z)$ is a unit there: both curves are smooth, and the normalized degree-$N$ isogeny identifies the invariant differential frames up to a unit. Now pass to the $p$-adic completion of the localization of this disc by $z$. Its residue field is $k((z))$, on which the Hasse invariant is a unit. The canonical quotient therefore exists in this ring. Its reduction, including the differential frame used just to specify a short-coordinate chart, is the marked Frobenius twist with curve $E_{z^p}$. One may lift the chosen special-fibre short frame, then rescale to constant coefficient $1$ using the unique sixth root congruent to $1$ of the required factor. This specifies the short parameter $z_{\rm can}$, independent of the extra $37$-line, with
$$
                   z_{\rm can}=z^p+p h(z)\pmod{p^2},
                \qquad h\in k((z)).
$$
Two initial lifts of the special frame differ by a factor congruent to one; the renormalization gives the same short chart. Prime-to-$p$ étaleness identifies the transported cyclic level with the sheet indexed by $\sigma H$. Evaluating power series at $z_{\rm can}$ modulo $p^2$ here means Taylor substitution at $z^p$ followed by its first derivative times $p h$ in the Laurent ring. It is well defined since $z^p$ has positive $z$-order and $h$ has finite polar order. There is no chosen degree-$p$ subgroup on the characteristic-zero supersingular central fibre.

Functoriality under the cubic automorphism of the source short models gives $h(\omega z)=\omega^p h(z)$. Indeed an isomorphism scaling $z$ by $\omega$ scales the short parameter on the Frobenius-twisted special fibre by $\omega^p$; the normalized lift of its coordinate multiplier is the same cubic root of unity. Thus $h$ has zero constant Laurent coefficient.

Define a regular series on the whole original disc by
$$
       L_H(z)=p^{-1}\log\big(U_H(z)^p/U_{\sigma H}(z^p)\big).
$$
The quotient reduces to one coefficientwise before any logarithm. Taylor substitution in (2) now gives in $k((z))$
$$
 \frac{\Gamma}{A}=q_p(N)+\frac{L_H(z)}{12}
              -\frac{h(z)}{12}
                 \left(\frac{U_H'(z)}{U_H(z)}\right)^p .              \tag{3}
$$
The fraction on the left has at most a simple pole since $A$ has a simple zero. The logarithmic derivative $U_H'(0)/U_H(0)$ equals $-D_H/6$ for $D_H=12c_H/N$: on a weight-zero function $\mathscr S\log U=-D$, and $\mathscr S z=6$ on this CM fibre. At least one of the genuine lines has $c_H\ne0\bmod p$. In fact $c_{\delta H}=-c_H-2m_H^2/9$ by the ordered-mark relation, and $m_H$ is a unit at these primes. For that line (3) shows that the common $h$ has at most a simple pole. This bound therefore holds in (3) for every line. More explicitly comparison with $\Gamma(0)=-D_H^p/(12\kappa)$ gives $[z^{-1}]h=-36/\kappa^2$.

All positive degrees in $(U_H'/U_H)^p$ are at least $p$ and the constant term of $h$ vanishes. The last term of (3) accordingly contributes zero to the finite part. On the source $A(z)=(\mathscr S A)(0)z/6+O(z^4)$ by the cubic symmetry. Also $(\mathscr S\Gamma)(0)=6\Gamma'(0)$ in this differential frame, since the Serre variation of the constant Weierstrass coefficient vanishes at $z=0$. Hence the finite part on the left is $\mathscr S\Gamma/\kappa$ after reduction. The central constant on the right is exactly (1).

## The modular unit on the actual 37-isogenies

Set $d^6=37$ with positive real $d$ for the chosen real line, and keep $M,\tau$ from the [exact ordered division calculation](2026-12-07-exact-radical-coordinates-for-the-original-ordered-real-thirty-seven-isogeny.md). At $t=\lambda^{-1}$ the same normalized target short equation used for the [Picard–Fuchs calculation](2026-12-07-a-fixed-picard-fuchs-equation-for-the-native-divided-hasse-jet.md) has discriminant ratio $(1+t^3)^6(1-t^3)^2$ to its $t=0$ fibre, by direct substitution. Reversing the scaling of the target coordinates and retaining the Tate factor gives
$$
 U_H=\left(\frac{M}{3N}\right)^{12}(1+t^3)^6(1-t^3)^2,\qquad
 U_H U_{\delta H}=\left(\frac{V}{(3N)^3}\right)^8,\qquad
 V=M^3(1-\tau^{-1}).
$$
The $\omega$-rotations fix $t^3$ and $M$; the $\delta$-partner negates $t$. Arithmetic in $\mathbf Q[d]/(d^6-37)$ using the exact radical input gives
$$
 V=639-1215d-36d^2+153d^4,\qquad
 \prod_{i=0}^2 V(\omega^i d)=3^9(1555849-255780\sqrt{37})
                            =3^9(6+\sqrt{37})^{-6}.
$$
For a direct check of the first equation multiply its right side by $\tau$ and compare to $M^3(\tau-1)$ using the published sextic coordinates. The second is the cubic norm over $\mathbf Q(\sqrt{37})$. The other three conjugates give the sign-reversed square root. The true primitive quadratic 37-character is positive on the marked real base line in the following unnormalized character convention and alternates on the six Kummer conjugates. All $36$ original lines, with the three equal $\omega$ copies and the $\delta$-pairing, therefore give
$$
                 \prod_{H} U_H^{\chi_3(H)}
                    =(6+\sqrt{37})^{-288}.                           \tag{4}
$$
Changing the common old phase multiplies a Fourier reading by that phase. The positive real quadratic unit in (4) has norm $-1$ and has infinite order. Arithmetic Frobenius negates $\sqrt{37}$ on this inert progression. Consequently the unnormalized $\chi_3$ projection of the **actual** $\mathscr S\Gamma$ in (1) is
$$
        -24\kappa(p+1)\log_p(6+\sqrt{37})/p\pmod p.                  \tag{5}
$$
Its full logarithm is nonzero. Formula (5) need not have nonzero first residue.

For completeness the six paired normalized values $W_i=V(\zeta_6^i d)/27$ have only their norm relation $\prod W_i=1$. They are units at the primes under consideration. To check rank, write $\varepsilon=6+\sqrt{37}$ and $a_i=\log |W_i|$ at the chosen complex embedding. Then $a_{-i}=a_i$; the even and odd products equal $\varepsilon^{-6}$ and $\varepsilon^6$ respectively. In particular $W_0,W_3>0$. The order-two Fourier coefficient is nonzero. At the conjugate order-three frequencies twice the Fourier coefficient is $\log((W_0W_3)^3)$; here $W_0W_3=1-900d^2+270d^4\ne1$. At the order-six frequencies twice the Fourier coefficient is $\log(\varepsilon^{12}(W_0/W_3)^3)$. In increasing radical coordinates $\varepsilon^4W_0-W_3$ has entries $(252192,-112274,-14208,41464,-18456,-2336)$, so this is also nonzero. Taking all six cyclic Galois translates of any multiplicative relation and applying the complex Fourier transform forces its exponents to be constant. At a good $p$ where these are local units the same rational statement holds for logarithms, and $p$-adic Baker–Brumer gives independence on the five-dimensional augmentation space over $\overline{\mathbf Q}$.

## Where the term occurs in the complete native reader

Retain $D_a,J_a$ **after** the full column compensation for the target Eisenstein lift from the bracket note. Put $C=12c_H/N$ and
$$
 l_H=q_p(N)+\frac{(p-\sigma)\log_p U_H}{12p}
                      +\frac{(\mathscr SA)(0)-\kappa}{p\kappa}.
$$
Expansion of the complete differentiated expression of the [Bell identity](2026-12-07-the-actual-bell-correction-and-all-three-integral-isogeny-columns.md), using (1) and the two bracket values, gives at each central branch
$$
 W_p=\frac43\Phi(M)\left[
 \mathscr S^2 J_a-\frac{\Phi(C)}{6\kappa}\mathscr S^2 D_a
 +4\kappa l_H\,\mathscr S D_a-\frac{\kappa C}{3}D_a
                  +2\kappa^2 l_H^2+\frac{C\Phi(C)}{36}\right]\bmod p .
$$
Use the same six-point projections and genuine 37-mark summation as before; any target-lift term individually depending on a choice of branch is combined before this summation. This formula keeps the first-derivative cross term and the quadratic term in the very same $l_H$. The twice-divided $J_a$ and single-divided $D_a$ have not been evaluated by the modular-unit logarithm.
