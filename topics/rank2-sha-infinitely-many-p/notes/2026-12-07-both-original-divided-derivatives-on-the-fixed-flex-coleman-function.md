# Both divided fibre derivatives read one coefficient of the fixed flex Coleman function

Use the two genuine order-$74$ markings and the complete source of [the relative flex calculation](2026-12-07-a-finite-binomial-square-and-dilogarithm-for-the-true-flex-source.md). Write $F=D^{p-1}(u^2g)$, $g=1/x$, $q=p^2$, $K=-C^{-1}$ and $\widehat L_\kappa=(D^p-\kappa V)/p$, where $V=\partial_u$, $\kappa=6H_*'(0)$ is the original integral Hasse lift, and $p=6l-1>7$ is sufficiently large. Let $X$ be the actual order-$74$ marks with $c_X=e_{X+(0,1)}$. For each $j=1,3$ and compatible prime of the field of marks take the fixed Teichmüller lifts of $c_X^p$, here their complex conjugates. Set
$$
 B_p(Y)=\sum_X c_X^p\,\Omega_p(P(Y)+X),\qquad
 \Omega_p(P)=(H([-p]P)+p^3H(P))/p^2,
$$
where $H=(E^{\rm col}_{2,1}(P-(0,1))-E^{\rm col}_{2,1}(P+(0,1)))/2$ is the fixed normalized Coleman function. Its [entire integral affinoid comparison](2026-12-07-the-second-finite-flex-integral-from-one-fixed-coleman-function.md) gives $\iota F=-2K^2\overline{\Omega_p}$. The original sufficient quantity is exactly
$$
                         h_{3,j}=4[Y^{2q}]\overline{B_p(Y)}.           \tag{1}
$$
The parameter $Y$ is the original strict parameter with $[-p]Y=Y^q-pY$ and Néron-linear coefficient one. Formula (1) includes both divided derivatives, the base deformation, the original constant of $H$ and the signed complete marking.

## Recovering the divided derivatives, including gauge changes

For any integral fixed-fibre function $f$ of vertical degree at most two, regular at the marked point, set $A_X(Y)=(\iota\bar f)(P(Y)+X)$. Let $Z=(CR-Y)^{1/p}/C$, $R=D^{p-2}x$, and $Z_X$ its translate by $(X,a_X)$. Additivity of $R-u^p$ and $R(X)=a_X^p$ give $R(P(Y)+X)=Z_X(Y)^p+Y/C$. Consequently
$$
 A_X=f_{\rm can}^p+(Y/C)(Vf_{\rm can})^p+
                   (Y^2/(2C^2))(V^2f_{\rm can})^p,                  \tag{2}
$$
where all three evaluations are on the same regularized arc $u=Z_X(Y)$ after reduction. Here $f$ may depend on $p$ as long as its stated properties hold.

Put $\beta=[z^p]\zeta$, $\kappa_0=p!\beta$. In the chosen frame $\hat L_{\kappa_0}f$ is integral and $\kappa_0-\kappa\in p\mathcal O$ by the [original Hasse/period comparison](2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md). Temporarily use the characteristic-zero arc given by the formal horizontal point with logarithm $\ell(Y)$ and the vertical translation $-\beta Y^p$. At the translated mark write $f_{\rm reg}$ for the resulting series. Through degree $2p$ its coefficients are integral. The only nonintegral term in the finite relevant range of the horizontal $\zeta$ is $\beta Y^p$, and the strict log first differs from $Y$ at degree $q$. See the [canonical arc and its actual additive equation](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Invariant Taylor expansion gives
$$
 \widehat L_{\kappa_0}f=(p-1)![Y^p]f_{\rm reg},\qquad
 \overline{\widehat L_{\kappa_0}^2 f}=2[Y^{2p}]\bar f_{\rm reg}.     \tag{3}
$$
Indeed $(2p)![Y^{2p}]f_{\rm reg}/p^2$ differs from $\widehat L_{\kappa_0}^2f$ only by terms with numerators divisible by $\binom{2p}{p}-2\in p^3\mathcal O$, while the common denominator is $p^2$. Also $(2p)!/p^2\equiv2\bmod p$. Thus no cross term from applying the divided derivative twice has been dropped.

Write $\lambda_0=[Y^p](Z-\bar u_{\rm reg})$ at $O$, after cancelling the identical poles. Through degree $2p$ this difference equals $\lambda_0Y^p$. Both series have derivative $-x-C^{-1}Y^{p-1}$ after reduction; their difference has only powers divisible by $p$ and is odd. The same difference holds after every marked translation. Put $\epsilon=\lambda_0+\overline{(\kappa_0-\kappa)/p}$. Equations (2) and (3), together with $[\widehat L_{\kappa_0},V]=0$, give the full local formula
$$
 \overline{(\widehat L_\kappa^2 f)(X,a_X)}^{\,p}
   =2[Y^{2q}]A_X-2\epsilon C[Y^{q+1}]A_X+2\epsilon^2C^2[Y^2]A_X.  \tag{4}
$$
For example $[Y^{q+1}]A_X$ equals $([Y^p]Vf_{\rm can})^p/C$. The gauge and scalar corrections lie in $\mathbf F_p$ since the curve, differential, chosen strict coordinate and $\beta$ are defined over $\mathbf Q_p$: use [Lubin–Tate's unique strict intertwiner](2026-12-07-the-entire-first-finite-flex-integral-from-the-fixed-logarithm-at-every-mark.md), fixed under the unramified Frobenius by its uniqueness.

## The native lower entries and the final constant

For this particular $F$,
$$
 V^2F= -2 g^p,\qquad
 V\widehat L_{\kappa_0}F=2\widehat L_{\kappa_0}D^{p-1}(ug)
$$
after reduction as applicable. Both complete marked sums with weights $c_X$ vanish in the residue field. For the first, the $F_1(\mathscr E_0)=0\bmod p$ lower relation (8) of the original Hasse comparison is the value of $D^{p-1}E_1$ up to a fixed unit. Use $E_1=2\sum c_Xg_X$ and $D^{p-1}g=-g^p$. Equivalently $2\sum c_X^p g(X)$ is the original zero central value with the original residue weights. For the second, the true lower condition is
$$
  0=\operatorname{red}[z^{2p-1}]\sum_Xc_X
       \big((ug)(P(z)+X)-\beta z^p g(P(z)+X)\big).
$$
It is exactly the previous $h_2$ relation with the [two complete flex columns](2026-12-07-three-exact-kronecker-functions-on-the-original-order-seventy-four-marks.md). Multiplying by $(2p-1)!/p$ gives the asserted sum, since $\binom{2p-1}{p}\equiv1\bmod p^3$. These two actual lower relations, and the first part of (3), kill both the coefficients at $2$ and at $q+1$ in the sum of (4).

Finally (4) of the three-column formula yields
$$
 h_{3,j}^{1/p}
   =2C^2\,\overline{p^2/(3p-1)!}\sum_X c_X
                    \overline{(\widehat L_{\kappa_0}^2 F)(X,a_X)}
   =-C^2\sum_X c_X\overline{(\widehat L_\kappa^2F)(X,a_X)}.
$$
Indeed $\binom{3p-1}{p}\equiv2$, $\binom{2p-1}{p}\equiv1\bmod p^3$ match the three coefficients after the two whole divisions, and $(3p-1)!/p^2\equiv-2\bmod p$. Replacing $\kappa_0$ by $\kappa$ is permitted by precisely the two lower sums just proved. Take the $p$th power, insert (4) and $\iota F=-2K^2\overline{\Omega_p}$, and use $C^2K^2=1$. This proves (1).

The argument turns the two genuine divided operations into a coefficient of one fixed Coleman function with its actual Frobenius translate. It still requires a coefficient of degree $2p^2$. Nonzero values of $H(X)$ at the individual tame points do not determine this coefficient.

## The other full native coefficient on the same marked Coleman function

Restrict now to the inert ray $p\equiv-1\bmod 222$, so that $\Phi=[-p]$ fixes each conductor point in characteristic zero. Set $M=q-1$ and $n=(p+2)M+2=p(q+2p-1)$. For the same $B_p$ and original $j=1,3$ one has
$$
                     h_{p+2,j}=2[Y^n]\overline{B_p(Y)}.             \tag{5}
$$
Here is a second-integration proof that keeps the strict coordinate through the full degree $n$. Let $A(Y)=\sum_X c_X^p H(X+P(Y))$ and $G(Y)=\sum_Xc_X^p g(X+P(Y))$. Then $D^2 A=G$ and $B_p(Y)=(A(Y^q-pY)+p^3 A(Y))/p^2$. The function $2G$ has precisely the original residues $e_T^p=-w_j(T)$ for the native differential at $T=X\pm R_3$: $g\eta$ has residues $\pm1/2$ at $\pm R_3$ and $c_{-X}=c_X$. The remaining difference from the native $G_j$ is constant. In particular $2\bar G_{kM}=h_{k,j}$ for $k>0$, writing subscripts for power series coefficients.

Write $\ell'(Y)=1+bY^M+\cdots$ with $b=-p/(1-p^{q-1})$. Every further coefficient contributing through degree $n$ has valuation at least $q-p-5$. Indeed $\ell$ contains only degrees $1+iM$ by the strict unit action. In $\ell(Y^q-pY)=-p\ell(Y)$, for $2\le i\le p+2$, any earlier term of degree $1+rM$, $r\ge1$, contains a factor $(-p)^{1+rM-i+r}$ with exponent at least $q-i+1$. The term $r=0$ cannot contribute. Dividing by $(-p)^{1+iM}+p$ costs one power of $p$, and the coefficient $\ell_q$ has valuation $-1$. This also proves by induction the asserted uniform bound. Integrating twice can cost at most six powers of $p$ in degrees up to $n<2p^3$. The initial derivative value is a sum of integral logarithms divided by six; the marked constants are integral by the whole-affinoid comparison. Thus $v_p(A_i)\ge-6$ in this range.

In the coefficient of $Y^n$ in $A(Y^q-pY)$, an index $i$ must satisfy $i=n-kM$, $0\le k\le i$. The smallest possible index is $q+1$, since $i=2$ would require $k=p+2$. Each surviving summand has a factor $p^{i-k}$ and disappears even after division by $p^2$. Therefore $[Y^n]\bar B_p=\overline{p A_n}$. The two ordinary integrations $A'= \ell'(\mathrm{const}+\int G\ell' dY)$ now give, up to a term in $p\mathcal O$,
$$
 pA_n=
 \frac p{n(n-1)}G_{(p+2)M}
 +\frac {pb}{n}\left(\frac1{n-1}+\frac1{n-1-M}\right)G_{(p+1)M}
 +\frac {pb^2}{n(n-1-M)}G_{pM}.
$$
The constant term of the first primitive contributes zero because $n\equiv2\bmod M$. Here $n/p\equiv(n-1-M)/p\equiv b/p\equiv-1\bmod p$, and $n-1\equiv-1\bmod p$. It follows that $[Y^n]\bar B_p=\bar G_{(p+2)M}-\bar G_{(p+1)M}$. The [second actual lower relation](2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) gives $h_{p+1,j}=0$. This proves (5). Both (1) and (5) are genuine sufficient tests for the whole usual primary group. Their degrees differ by $p(q-1)$ and both are divisible by $p$. The reduction of the ordinary first derivative of $B_p$ therefore does not by itself compare them.
