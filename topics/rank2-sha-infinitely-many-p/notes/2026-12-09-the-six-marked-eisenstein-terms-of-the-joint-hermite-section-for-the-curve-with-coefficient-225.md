# The six marked Eisenstein terms of the joint Hermite section for the curve with coefficient 225

Let $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $\omega_3=(-1+\delta)/2$ in the fixed complex embedding, and $y_0=\operatorname{Im}\omega_3>0$. On $E_{225}:y^2=x^3+225$ and $E_1:y^2=x^3+1$ use the differentials $dx/(2y)$. Choose period generators $\Omega_E,\Omega_1=b\Omega_E$ with $b=225^{1/6}>0$. The finite data on $E_{225}$ are the actual 648 points $\mathcal A$ in the orbit of $\Omega_E/90$ under the kernel of the finite character of its arithmetic Hecke character $\psi$. Put $d_*=6b^2$.

On $E_t:Y^2=X^3+tX+1$ write $A,tB$ for the two [period solutions in the joint Hermite formula](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md), normalized by $A(0)=B(0)=1$, and put $Z=tB/A$. The solution $A$ and the series $B$ have powers of $t^3$. That formula fixes $F_2(t)=t^6+\cdots$ by both order-$n$ Hermite angles of the actual spherical section $S=\sigma^{90}P_{225}(x^3)$, with $u_n=S^{(n)}(0)$ in the $E_1$ variable. We identify all of $F_2$ from the 648 old points and one specified cyclic three-isogeny.

For integer $n\ge0$ use the [primitive horizontal coefficients](2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md)
$$
 B_n^{E}=\frac{90}{\Omega_E}\,g^n
              L^{(90)}(\bar\psi^{\,2n+1},n+1),\qquad
 g=\frac{\bar\Omega_E}{\Omega_E A_{\Lambda_E}}
   =\frac{\pi}{\Omega_E^2 y_0},\qquad
 A_{\Lambda_E}=|\Omega_E|^2 y_0/\pi .
$$
Here the superscript distinguishes these numbers from the period solution $B$. For $6\mid n$ the finite character and conductor are unchanged and the primitive local factors at all good primes, including the research prime, are present. We prove the exact identities
$$
 \begin{aligned}
 A(t)F_2(t)&=\sum_{6\mid n}\frac{B_n^E}{B_6^E}\,d_*^{6-n} Z^n,\\
 u_n^2&=35^2\,6!\left(\frac{90}{225^{1/3}}\right)^{n-6}
                 n!\frac{B_n^E}{B_6^E}\qquad (6\mid n).
 \end{aligned}                                                        \tag{1}
$$
The initial coefficient satisfies $B_6^E\ne0$. The old-mark description below also computes it by a derivative of a finite algebraic trace.

## Recovering the geometric scale and the sign

For the family in the flat Hodge variable $s$ used in the primitive horizontal formula, set
$$
 U(s)=\frac{1}{91-91^2}\sum_{A'\in\mathcal A'}
        (d\log\Psi_{91}/\omega_s)(A'),\qquad
 \omega_s=e_0+s e_1 .
$$
Here $\Psi_{91}$ is the division polynomial for multiplication by 91 and $\mathcal A'$ is the transported full orbit. The periods of $\omega_s$ at a cycle with initial period $v$ are $v-s\bar v/A_{\Lambda_E}$. The cited formula proves $U(s)=\sum B_n^E s^n$, including its phase and regularization, by the logarithmic differential of this smoothing. It also identifies $B_6^E=\mathcal R^6 U(0)/6!$ with its explicit algebraic derivation $\mathcal R$ on the marked Weierstrass family. Define the sixth-root projection
$$
 T(w)=\tfrac16\sum_{\epsilon^6=1}U(\epsilon w/g)
          =\sum_{6\mid n} B_n^E(w/g)^n .
$$
Let $\mathcal Q(w)$ be the two-angle Mehler series of the joint Hermite formula (3a), so
$$
 u_n^2=C^2(-2h)^n n!\,[w^n]\mathcal Q(w),\qquad
             h=\frac{90\pi}{2y_0\Omega_1^2}.
$$
Its coefficients vanish outside $6\mid n$. The [absolute primitive comparison](2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), (1), gives constants $c,d\ne0$ independent of the whole six-divisible index such that $u_n^2=c\,d^n n!B_n^E$. Indeed $H_{225}(n)=6n!B_n^E$ for the conductor generator 90 in these periods. A change of conductor generator multiplies this by a fixed constant times a fixed $n$-th power. The comparison there uses the fixed pullback and scalar of $S(2z)$, which likewise contribute only a fixed constant and a fixed $n$-th power. Therefore, for some constants $a,k\ne0$ one has $\mathcal Q(w)=a T(kw)$ as series.

Both nonzero series in this equality have radius one. Here is the modular argument with the finite levels specified by the constructions. Write $\tau(w)=(\omega_3-\bar\omega_3 w)/(1-w)$. The periods of the flat Hodge vector at $s=w/g$ are $\Omega_E(1-w)$ and $\Omega_E(\omega_3-\bar\omega_3w)$. Hence $U(w/g)$ is a fixed nonzero scalar times $(1-w)^{-1}f_{91}(\tau(w))$, where $f_{91}$ is a weight-one form with full 90-marking. To check regularity at cusps, in the uniformization with periods $1,\tau$ each summand is a constant times the reduced zeta value at $(i\tau+j)/90$. Formula (8) of the primitive horizontal calculation removes its quasiperiod. In the logarithmic derivative of the Jacobi sine product the linear quasiperiod term cancels, leaving the cotangent, bounded Fourier terms and a constant depending on $i/90$. Take $0\le i<90$. For $i=0$ the cotangent is finite because the point has exact order 90. For $0<i<90$ both series from the positive and negative exponents converge with positive powers of $|e^{2\pi i\tau}|$ at the cusp. Changing the cusp only permutes the level coordinates and changes the differential by the weight-one factor.

Every rotation $w\mapsto\epsilon w$ in $T$ is given on the half-plane by a rational fractional-linear transformation fixing $\omega_3$. In fact the matrices for multiplication by a unit of $\mathcal O_K$ on the lattice give the three rotations in $\mu_3$. Multiplication by $\delta$ supplies the factor $-1$. For a representative with lower row $(c_0,d_0)$ one has
$$
 c_0\tau(w)+d_0=(c_0\omega_3+d_0)\frac{1-\epsilon w}{1-w}.
$$
Thus $(1-w)T(w)$ is a finite sum of weight-one slash translates on the intersection of finitely many congruence subgroups. Rational matrices of bounded denominators conjugate principal congruence subgroups to groups containing a principal congruence subgroup of sufficiently divisible level. This proves the needed finite-level statement, including the determinant-three translates. The Mehler construction gives the same description $(1-w)\mathcal Q(w)=\mathrm{const}\cdot f_2(\tau(w))$ for its holomorphic weight-one form. Both are analytic on the open disk. At a rational cusp corresponding to $w_0\ne1$, the Fourier expansion of any nonzero such form has either a nonzero constant or a first strictly positive exponent. In the first case the weight-one factor has a pole as $\tau$ tends vertically to the cusp. In the second case the germ tends to zero faster than every positive power along that approach. A nonzero holomorphic germ across $w_0$ has neither behavior. These facts establish radius exactly one for each nonzero series and so $|k|=1$.

Two specific coefficients determine its sixth power. From the factorization of $P_{225}$ in [the fixed section](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md), its top terms are $35X^{14}-1105X^{13}$. In detail the quintic division factor in that factorization has top terms $5X^4+380X^3$; multiplying the head terms in the other six factors gives the displayed coefficients. The equation $x'=2y$, $y^2=x^3+1$ gives $x=z^{-2}-z^4/7+\cdots$, and $\zeta'=-x$ gives $\sigma(z)^{90}=z^{90}(1+3z^6/7+\cdots)$. Consequently
$$
 S(z)=35z^6-1300z^{12}+\cdots,\qquad
 u_6=35\cdot6!,\quad u_{12}=-1300\cdot12!.
$$
The absolute comparison shows that both corresponding primitive central values are nonzero. Their signs are positive. Indeed the unitary inductions from $\bar\psi^{13}$ and $\bar\psi^{25}$ are cuspidal, since their archimedean characters differ from their conjugates. The unitary character for the elliptic curve restricts on rational ideles to the quadratic character of $K$, as follows from the trivial central character of its weight-two newform. This remains its restriction for either odd power. The induced central characters are therefore trivial. These representations are symplectic on $\mathrm{GL}_2$, and their central values are nonnegative by [Lapid and Rallis, Theorem 1 and p. 892](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf). The archimedean factors at the critical points are positive. Hence the coefficient ratio $[w^{12}]T/[w^6]T=L^{(90)}(\bar\psi^{25},13)/L^{(90)}(\bar\psi^{13},7)$ is positive. The ratio for $\mathcal Q$ is positive as well: $u_{12},u_6$ are nonzero real numbers and $h^6>0$ because a sixth root of unity times $\Omega_E$ is purely imaginary. It follows that $k^6>0$, and $|k|=1$ now gives $k^6=1$. Thus $\mathcal Q(w)=aT(w)$ identically.

In the Mehler coordinate $w=c_1 Z$ one has $c_1=\pi/(6y_0\Omega_1^2)$, and hence $c_1/g=1/d_*$. The normalization $[Z^6]AF_2=1$ fixes the remaining scalar, giving the first identity of (1). The second follows from the Mehler formula since $(-540)^{n-6}=540^{n-6}$ on these indices. In particular
$$
 [Z^{12}]AF_2=\frac{1859}{3500\cdot3^{15}},\qquad
 \frac{B_{12}^{E}}{B_6^{E}}=\frac{148720}{1701}.
$$
The first cubic coefficients of $A$ and $B$ are $-7/648$ and $-55/1296$. The zero coefficient at $Z^9$ therefore gives $F_2(t)=t^6-(29/162)t^9+O(t^{12})$. These rational numbers use the same differential on the same curve in the two weights.

## The explicit isogeny in the six terms

On $Y^2=X^3+b^4tX+225$ with standard differential let
$$
 R(t)=\sum_{A'\in\mathcal A(t)}
       (d\log\Psi_{91}/\omega_t^E)(A').
$$
The 648 sections are the unique étale lifts of the indicated original points in the local family. Equivalently, every summand is $(2Y\partial_X\Psi_{91}+(3X^2+b^4t)\partial_Y\Psi_{91})/\Psi_{91}$ at its marked point. The function is algebraic on a fixed finite cover of the $t$-line. Its terms are regular along this family at $t=0$ since the marked points and the 91-division divisor have relatively prime orders. The isomorphism $(X,Y)\mapsto(b^2X,b^3Y)$ from $E_t$ pulls $\omega_t^E$ back to $b^{-1}\omega_t$. The periods of $\omega_t^E$ are precisely $A(t)$ times the periods of $e_0+(Z/d_*)e_1$ on the coefficient-225 family. Since scaling the differential in $d\log\Psi/\omega$ scales its value inversely, one gets
$$
               (91-91^2)U(Z/d_*)=A(t)R(t).                            \tag{2}
$$
For $\zeta^3=1$ the substitutions $t\mapsto\zeta t$ satisfy $A(\zeta t)=A(t)$ and $Z(\zeta t)=\zeta Z(t)$. The remaining substitution is algebraic as well. Let $\alpha(0)=0$ be the root of
$$
 3\alpha^4+6t\alpha^2+12\alpha-t^2=0,\qquad
 \ell^6=-27-70\alpha^3-42t\alpha,\quad \ell(0)=\delta,\qquad
 t_-=\frac{-9t-30\alpha^2}{\ell^4}.                                  \tag{3}
$$
The first equation is the 3-division polynomial for $E_t$. The derivative 12 at $(0,0)$ specifies the unramified branch lifting the subgroup $E_1[\delta]$. Its two nonzero elements have $X$-coordinate $\alpha$. The normalized quotient has coefficients $-9t-30\alpha^2$ and $-27-70\alpha^3-42t\alpha$: substituting this pair of points in [Vélu, formulas for the quotient with fixed differential](https://aghitza.github.io/publications/translation-velu.pdf#page=4) subtracts $10(3\alpha^2+t)$ from $t$ and $14(5\alpha^3+3t\alpha+2)$ from 1. Rescaling the quotient coordinates by $\ell^{-2},\ell^{-3}$ gives an isogeny $I_t:E_t\to E_{t_-}$ with $I_t^*\omega_{t_-}=\ell\omega_t$. At zero its differential is $\delta$, so its action there is multiplication by $\delta$.

On a simply connected disk transport cycles and the isogeny. For any initial period $v\in\Lambda_1$ the period identity is
$$
 \ell\left(v A(t)-\frac{\bar v}{6A_{\Lambda_1}}tB(t)\right)
       =\delta v A(t_-)
          -\frac{\bar\delta\bar v}{6A_{\Lambda_1}}t_-B(t_-).
$$
Comparing the two independent periods gives
$$
       A(t_-)=\frac{\ell}{\delta} A(t),\qquad Z(t_-)=-Z(t).           \tag{4}
$$
The marking of $R(t_-)$ is defined by the specified original point at the target. To obtain it by an isogeny from the source, choose on the special fibre a point $A_1$ with $[\delta]A_1=A'$ and transport $A_1$ first. The point belongs to $E[270]$ since $[90\delta]A_1=0$; two such lifts differ by a member of the kernel of $I_t$ after transport. Applying the isogeny to either therefore gives the same prescribed old section. This construction retains the old 3-primary component. On the three rotated families, transporting the target point with its prescribed value at zero similarly fixes its label. All six functions lie in a common finite extension obtained from (3) and the indicated level structures.

Combining (1), (2) and (4) gives
$$
 F_2(t)=\frac{d_*^6}{6(91-91^2)B_6^E}
   \left\{\sum_{\zeta^3=1}R(\zeta t)
             +\frac{\ell}{\delta}\sum_{\zeta^3=1}R(\zeta t_-)\right\}.
                                                                        \tag{5}
$$
The braces can also be divided by their own nonzero $t^6$ coefficient to fix the scalar in (5). Thus the complete algebraic function in the joint Hermite calculation can be built from division polynomials and one cyclic isogeny, without a table of theta coordinates. The two separate Hermite orders are retained through their exact square in (1).

For example modulo a sufficiently large inert prime, let $H_p(t)=[X^{p-1}](X^3+tX+1)^{(p-1)/2}$. On the isogeny branch the Cartier identity gives $H_p(t_-)=\ell^{1-p}H_p(t)$: apply Cartier to $I^*\omega_{t_-}=\ell\omega_t$ on each geometric fibre and use $C\omega=H_p^{1/p}\omega$. At the marked supersingular point $H_p$ vanishes simply and $\ell(0)^{1-p}=-1$. The [modulo-$p^2$ residue for the original joint digit](2026-12-09-four-hasse-coefficients-and-one-frobenius-correction-for-the-first-joint-hermite-digit.md), (4), now uses the explicit algebraic function (5), including its order-six vanishing. The coefficient at $p+1$ of $A R$ alone agrees with that of its sixth-root projection in the $Z$ coordinate up to the given scalar. Replacing that projection inside a truncated mod-$p^2$ period formula requires the higher terms appropriate to the vanishing order of the unprojected $R$. Formula (5) keeps the cancellation before truncation. None of these equalities determines the nonvanishing of the divided digit for infinitely many primes.